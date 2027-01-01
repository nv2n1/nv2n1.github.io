---
title: "Graph::Traversal(3)"
name: "graph-traversal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-traversal/"
description: "Graph::Traversal – traverse graphs"
---

<p>Graph::Traversal – traverse graphs</p> <h2>SYNOPSIS</h2>
<p>Don't use Graph::Traversal directly, use Graph::Traversal::DFS or Graph::Traversal::BFS instead.</p><pre><code>    use Graph;
    my $g = Graph-&gt;new;
    $g-&gt;add_edge(...);
    use Graph::Traversal::...;
    my $t = Graph::Traversal::...-&gt;new($g, %opt);
    $t-&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>You can control how the graph is traversed by the various callback parameters in the %opt. In the parameters descriptions below the $u and $v are vertices, and the $self is the traversal object itself.</p> <h3>Callback parameters</h3>
<p>The following callback parameters are available:</p>
<dl> 
<dt>tree_edge</dt> 
<dd>Called when traversing an edge that belongs to the traversal tree. Called with arguments ($u, $v, $self).</dd> 
<dt>non_tree_edge</dt> 
<dd>Called when an edge is met which either leads back to the traversal tree (either a &quot;back_edge&quot;, a &quot;down_edge&quot;, or a &quot;cross_edge&quot;). Called with arguments ($u, $v, $self).</dd> 
<dt>pre_edge</dt> 
<dd>Called for edges in preorder. Called with arguments ($u, $v, $self).</dd> 
<dt>post_edge</dt> 
<dd>Called for edges in postorder. Called with arguments ($u, $v, $self).</dd> 
<dt>back_edge</dt> 
<dd>Called for back edges. Called with arguments ($u, $v, $self).</dd> 
<dt>down_edge</dt> 
<dd>Called for down edges. Called with arguments ($u, $v, $self).</dd> 
<dt>cross_edge</dt> 
<dd>Called for cross edges. Called with arguments ($u, $v, $self).</dd> 
<dt>pre</dt> 
 
<dt>pre_vertex</dt> 
<dd>Called for vertices in preorder. Called with arguments ($v, $self).</dd> 
<dt>post</dt> 
 
<dt>post_vertex</dt> 
<dd>Called for vertices in postorder. Called with arguments ($v, $self).</dd> 
<dt>first_root</dt> 
<dd>Called when choosing the first root (start) vertex for traversal. Called with arguments ($self, $unseen) where $unseen is a hash reference with the unseen vertices as keys. If not supplied, defaults to the same as &quot;next_root&quot;.</dd> 
<dt>next_root</dt> 
<dd>Called when choosing the next root (after the first one) vertex for traversal (useful when the graph is not connected). Called with arguments ($self, $unseen) where $unseen is a hash reference with the unseen vertices as keys. If you want only the first reachable subgraph to be processed, set the next_root to &quot;undef&quot;.</dd> 
<dt>start</dt> 
<dd>Identical to defining &quot;first_root&quot; and undefining &quot;next_root&quot;.</dd> 
<dt>next_alphabetic</dt> 
<dd>Set this to true if you want the vertices to be processed in alphabetic order (and leave first_root/next_root undefined).</dd> 
<dt>next_numeric</dt> 
<dd>Set this to true if you want the vertices to be processed in numeric order (and leave first_root/next_root undefined).</dd> 
<dt>next_successor</dt> 
<dd>Called when choosing the next vertex to visit. Called with arguments ($self, $next) where $next is a hash reference with the possible next vertices as keys. Use this to provide a custom ordering for choosing vertices, as opposed to &quot;next_numeric&quot; or &quot;next_alphabetic&quot;.</dd>
</dl>
<p>The parameters &quot;first_root&quot; and &quot;next_successor&quot; have a 'hierarchy' of how they are determined: if they have been explicitly defined, use that value. If not, use the value of &quot;next_alphabetic&quot;, if that has been defined. If not, use the value of &quot;next_numeric&quot;, if that has been defined. If not, the next vertex to be visited is chosen randomly.</p> <h3>Methods</h3>
<p>The following methods are available:</p>
<dl> 
<dt>unseen</dt> 
<dd>Return the unseen vertices in random order.</dd> 
<dt>seen</dt> 
<dd>Return the seen vertices in random order.</dd> 
<dt>seeing</dt> 
<dd>Return the active fringe vertices in random order.</dd> 
<dt>preorder</dt> 
<dd>Return the vertices in preorder traversal order.</dd> 
<dt>postorder</dt> 
<dd>Return the vertices in postorder traversal order.</dd> 
<dt>vertex_by_preorder</dt> 
<dd> <pre>    $v = $t-&gt;vertex_by_preorder($i)
    </pre> <p>Return the ith (0..$V-1) vertex by preorder.</p> </dd> 
<dt>preorder_by_vertex</dt> 
<dd> <pre>    $i = $t-&gt;preorder_by_vertex($v)
    </pre> <p>Return the preorder index (0..$V-1) by vertex.</p> </dd> 
<dt>vertex_by_postorder</dt> 
<dd> <pre>    $v = $t-&gt;vertex_by_postorder($i)
    </pre> <p>Return the ith (0..$V-1) vertex by postorder.</p> </dd> 
<dt>postorder_by_vertex</dt> 
<dd> <pre>    $i = $t-&gt;postorder_by_vertex($v)
    </pre> <p>Return the postorder index (0..$V-1) by vertex.</p> </dd> 
<dt>preorder_vertices</dt> 
<dd>Return a hash with the vertices as the keys and their preorder indices as the values.</dd> 
<dt>postorder_vertices</dt> 
<dd>Return a hash with the vertices as the keys and their postorder indices as the values.</dd> 
<dt>tree</dt> 
<dd>Return the traversal tree as a graph.</dd> 
<dt>has_state</dt> 
<dd> <pre>    $t-&gt;has_state('s')
    </pre> <p>Test whether the traversal has state 's' attached to it.</p> </dd> 
<dt>get_state</dt> 
<dd> <pre>    $t-&gt;get_state('s')
    </pre> <p>Get the state 's' attached to the traversal (&quot;undef&quot; if none).</p> </dd> 
<dt>set_state</dt> 
<dd> <pre>    $t-&gt;set_state('s', $s)
    </pre> <p>Set the state 's' attached to the traversal.</p> </dd> 
<dt>delete_state</dt> 
<dd> <pre>    $t-&gt;delete_state('s')
    </pre> <p>Delete the state 's' from the traversal.</p> </dd>
</dl> <h3>Special callbacks</h3>
<p>If in a callback you call the special &quot;terminate&quot; method, the traversal is terminated, no more vertices are traversed.</p> <h2>SEE ALSO</h2>
<p>Graph::Traversal::DFS, Graph::Traversal::BFS</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Jarkko Hietaniemi <i>jhi@iki.fi</i></p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p>
