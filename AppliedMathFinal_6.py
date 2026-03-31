import math
import time
import matplotlib.pyplot as plt
import networkx as nx


def get_subnetwork_below_weight(G, weight_threshold):
    """
    Returns a subgraph of G containing only edges with weight below a given threshold.
    """
    subgraph_edges = [(u, v, d) for u, v, d in G.edges(data=True) if d['weight'] < weight_threshold]
    subgraph = G.edge_subgraph(subgraph_edges)
    return subgraph

# outputs a list
def get_neighbors_below_threshold(graph, node, threshold):
    output = []
    remaining_weight = 0
    for neighbor in graph.neighbors(node):
        remaining_weight = threshold - graph.edges[(node, neighbor)]['weight']
        #if graph.edges[(node, neighbor)]['weight'] < threshold:
        if remaining_weight >= 0:
            output.append((neighbor, remaining_weight))
    return output

#def dfs_from_nodes_to_specific_weight(node_list, G, weight):
#    all_omitted_nodes = []
#    print(f"node_list = {node_list}  weight={weight}")
#
#    for this_node in node_list:
#        neighbors = get_neighbors_below_threshold(G, this_node, weight)
#        print(f"For node({this_node}) and weight({weight})   Neighbors = {neighbors}")
#        all_omitted_nodes.extend(neighbors)
#
#    return all_omitted_nodes
#
#    #for this_node in node_list:
#    #    nodes = list(nx.dfs_preorder_nodes(G, source=this_node, depth_limit=0))
#    #    # (0,1)     10, 13, 12, 10, 11, 14
#    #    # (2)       32, 43, 35, 41, 46, 32
#    #    # (3)       34, 53, 57, 47, 63, 49
#    #    print(f"node={this_node} len={len(nodes)}\tnodes={nodes[1:]}")
#    #    first_node = nodes[0]
#    #    for second_node in nodes[1:]:
#    #        this_weight = G[first_node][second_node]['weight']
#    #        #print(f"2nd({second_node}) = {this_weight}   {weight}")
#    #        if weight >= this_weight:
#    #            print(f"2nd({second_node}) = {this_weight}   {weight}   Include this one!")
#    #            all_omitted_nodes.append(second_node)
#    #    print(f"all_omitted_nodes={all_omitted_nodes}\n")
#    #return all_omitted_nodes

def calc_path_weight(node_list, G):
    num_nodes = len(node_list)
    first_idx = 0
    second_idx = 1
    total_weight = 0
    for n in range(num_nodes-1):
        second_idx = n + 1
        first_node = node_list[first_idx]
        second_node = node_list[second_idx]
        weight = G[first_node][second_node]['weight']
        total_weight += weight
        #print(f"{n}: ({first_node}->{second_node}) = {weight} total={total_weight}")
        first_idx = second_idx
    return total_weight


def is_increasing_by_one(lst):
  """Checks if a list is a set of numbers increasing by 1."""

  if len(lst) < 2:
    return True  # A list with 0 or 1 elements is considered increasing by 1

  for i in range(1, len(lst)):
    if lst[i] - lst[i - 1] != 1:
      return False

  return True

def find_mouse_path(compartment_graph, cat_locations, threshold_distance):
    G = nx.Graph()
    node_set = set()

    print("\n=================================================================")
    for i, row in enumerate(compartment_graph):
        for j, edge in enumerate(row):
            node_set.add(edge[0])
    node_list = list(node_set)
    node_list.sort()
    #print(f"node_list={node_list}\n")
    if is_increasing_by_one(node_list):
        print("Increases by ++++++++++++++++++++\n")
    else:
        print("Does NOT increases by 1!=====================================\n")
        exit()

    G.add_nodes_from(node_list)
    for i, source_node in enumerate(compartment_graph):
        #print(f"{i}) {source_node}")
        for node  in source_node:
            #print(f"{node} - {i}, {node[0]}, {node[1]}")
            G.add_edge(i, node[0], weight=node[1])
        #G.add_edges_from(source_node)

    #print(f"node_list={node_list}")
    num_nodes = G.number_of_nodes()
    num_edges = G.number_of_edges()
    print(f"(n,e) = ({num_nodes}, {num_edges})")
    print(f"cat_locations = {cat_locations}")
    print(f"threshold_distance = {threshold_distance}")

    start_node = node_list[0]
    end_node = node_list[-1]
    print("---------------------------------------------")
    print(f"From {start_node} to {end_node}")
    shortest_path = nx.dijkstra_path(G, start_node, end_node)
    print(f"shortest_path = {shortest_path}")
    total_weight =  calc_path_weight(shortest_path, G)
    print(f"total weight = {total_weight}")
    print("---------------------------------------------")

    all_tuples_to_be_removed = []
    nodes_to_be_removed = cat_locations
    set_to_be_removed = set(nodes_to_be_removed)
    print(f"cat_locations = {cat_locations}")
    for cat_node in cat_locations:
        tuples_to_be_removed = get_neighbors_below_threshold(G, cat_node, threshold_distance)
        all_tuples_to_be_removed.extend(tuples_to_be_removed)
        #print(f"cat_node = {cat_node}")
        #print(f"tuples_to_be_removed = {tuples_to_be_removed}")
        #print(f"all_tuples_to_be_removed = {all_tuples_to_be_removed}\n")

    #time.sleep(1)
    list_length = len(all_tuples_to_be_removed)
    while  list_length > 0:
        #print(f"list_length={list_length}")
        this_tuple = all_tuples_to_be_removed.pop()
        this_node = this_tuple[0]
        remaining_weight = this_tuple[1]

        set_to_be_removed.add(this_node)

        tuples_to_be_removed = get_neighbors_below_threshold(G, this_node, remaining_weight)
        # Check if a 'tuple_to_be_removed' is already in
        #       the 'all_tuples_to_be_removed list'.
        #       If not, add it.
        #       If so, check if its remaining weight is >
        #           than the current remaining weight.
        #           If so, use the new weight. Otherwise do nothing.
        for my_tuple in tuples_to_be_removed:
            match_found = False
            for idx in range(len(all_tuples_to_be_removed)):
                if my_tuple[0] == all_tuples_to_be_removed[idx][0]:
                    if my_tuple[1] > all_tuples_to_be_removed[idx][1]:
                        #all_tuples_to_be_removed[idx][1] = my_tuple[1]
                        del all_tuples_to_be_removed[idx]
                        all_tuples_to_be_removed.append(my_tuple)
                    match_found = True
                    break
            if match_found==False:
                all_tuples_to_be_removed.append(my_tuple)

        #all_tuples_to_be_removed.extend(tuples_to_be_removed)

        list_length = len(all_tuples_to_be_removed)
        ###print(f"\nset_to_be_removed ({list_length}) = {set_to_be_removed}")



    #set_of_nodes_to_be_removed = set(nodes_to_be_removed)
    nodes_to_be_removed = list(set_to_be_removed)
    #print(f"Remove nodes {nodes_to_be_removed}")
    for location in nodes_to_be_removed:
        #print(f"location = {location}")
        G.remove_node(location)

    print("---------------------------------------------")
    print(f"From {start_node} to {end_node}")
    try:
        shortest_path = nx.dijkstra_path(G, start_node, end_node)
        print(f"shortest_path = {shortest_path}")
        total_weight =  calc_path_weight(shortest_path, G)
        print(f"total weight = {total_weight}")
        print("---------------------------------------------")
    except nx.NodeNotFound:
        print("Node Not Found Exception!!!")
        total_weight = float('inf')
        shortest_path = None
    except nx.NetworkXNoPath:
        print("NetworkX No Path Founi Exception!!!")
        total_weight = float('inf')
        shortest_path = None

    #nx.draw_networkx(G)
    #plt.show()
    #exit()
    result = (total_weight, shortest_path)
    return result





if __name__ == "__main__":
    print ("Problem #6")

    success_count = 0
    trial_count = 0


    index = 1
    #index = 2
    while True:
        try:
            with open(f"final_exam_problem_6_labyrinth_data_{index}.txt") as infile:
                compartment_graph = []
                for line in infile:
                    compartment_graph.append(eval(line))
        except:
            break

        with open(f"final_exam_problem_6_cat_locations_data_{index}.txt") as infile:
             cat_locations = eval(infile.readline())


        thresholds_and_results = []
        with open(f"final_exam_problem_6_distance_thresholds_and_results_{index}.txt") as infile:
            for line in infile:
                threshold, result = [(int(elem) if 'inf' not in elem else math.inf) for elem in line.       strip().split(", ")]

                thresholds_and_results.append((threshold, result))

        path_checks = []
        with open(f"final_exam_problem_6_cat_distances_path_check_data_{index}.txt") as infile:
            for line in infile:
                path_checks.append(eval(line.strip()))


        for (threshold, true_result), cat_distances in zip(thresholds_and_results, path_checks):
            trial_count += 1

            user_result, user_path = find_mouse_path(compartment_graph, cat_locations, threshold)

            if user_result == true_result:

                if true_result == math.inf:
                    if user_path is None:
                        success_count += 1
                        print(f"Success! Correctly computed the minimum distance for example {index}'s  labyrinth and associated cat locations with a threshold of {threshold}.")
                        time.sleep(1)
                        continue
                    else:
                       print("Failure... Correctly computed that the minimum distance for example {index}'s labyrinth was infinity, but gave a path other than None.")

                good_path = True
                for location in user_path:
                    if cat_distances[location] <= threshold:
                        good_path = False
                        break

                if good_path:
                    success_count += 1
                    print(f"Success! Correctly computed the minimum distance for example {index}'s labyrinth and associated cat locations with a threshold of {threshold}.")
                    time.sleep(1)
                else:
                    print(f"Failure...Correctly computed the minimum distance for example {index}'s labyrinth, but computed a path that ventured too close to the cats.")

                    time.sleep(1)
            else:
                print(f"Failure... For example {index}'s labyrinth and associated cat locations with a      threshold of {threshold}, obtained a minimum distance of {user_result}, but should have obtained        {true_result}.")
                time.sleep(1)

        index += 1
        print()

        if trial_count == success_count:
            print("Congratulations! All trials passed successfully.")
        else:
            print("Warning! At least one trial failed...")
