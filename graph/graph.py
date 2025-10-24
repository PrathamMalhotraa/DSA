class Graph:
    def __init__(self):
        self.adj_list ={}
    
    def add_vertex(self,vertex):
        if vertex not in self.adj_list.keys():

            self.adj_list[vertex]=[]
    
    def print_graph(self):
        
        for i in self.adj_list.keys():
            print(i,': ',self.adj_list[i])
    
    def add_edge(self,vertex1,vertex2):
        if vertex1 not in self.adj_list.keys() or vertex2 not in self.adj_list.keys():
            return False
        if vertex2 not in self.adj_list[vertex1]:
            self.adj_list[vertex1].append(vertex2)

        if vertex1 not in self.adj_list[vertex2]:
            self.adj_list[vertex2].append(vertex1) 

    def remove_edge(self,vertex1,vertex2):
        #edge case vertex does not exist
        if vertex1  in self.adj_list.keys() and vertex2  in self.adj_list.keys():
            if vertex1 in self.adj_list[vertex2] and vertex2 in self.adj_list[vertex1]:
                self.adj_list[vertex1].remove(vertex2)
                self.adj_list[vertex2].remove(vertex1)
        return True
    
    def remove_vertex(self,vertex):
        if  vertex  in self.adj_list.keys():
            for item in self.adj_list[vertex]:
                self.adj_list[item].remove(vertex)
            del self.adj_list[vertex]
            return True
        return False

my_graph= Graph()
my_graph.add_vertex(1)
my_graph.add_vertex(2)
my_graph.add_vertex(3)
# my_graph.print_graph()
my_graph.add_edge(1,2)
my_graph.add_edge(2,3)
my_graph.add_edge(1,3)
my_graph.print_graph()
my_graph.remove_edge(1,2)
my_graph.remove_vertex(3)
my_graph.print_graph()

