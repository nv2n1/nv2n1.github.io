---
title: "DBIx::OO::Tree(3)"
name: "dbix-oo-tree"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-oo-tree/"
description: "DBIx::OO::Tree – manipulate hierarchical data using the \"nested sets\" model"
---

<p>DBIx::OO::Tree -- manipulate hierarchical data using the &quot;nested sets&quot; model</p> <h2>SYNOPSYS</h2>
<pre>    CREATE TABLE Categories (
        id INTEGER UNSIGNED AUTO_INCREMENT PRIMARY KEY,
        label VARCHAR(255),
        -- these columns are required by DBIx::OO::Tree
        parent INTEGER UNSIGNED,
        lft INTEGER UNSIGNED NOT NULL,
        rgt INTEGER UNSIGNED NOT NULL,
        mvg TINYINT DEFAULT 0,
        INDEX(lft),
        INDEX(rgt),
        INDEX(mvg),
        INDEX(parent)
    );
                               *  *  *
    package Category;
    use base 'DBIx::OO';
    use DBIx::OO::Tree;
    __PACKAGE__-&gt;table('Categories');
    __PACKAGE__-&gt;columns(P =&gt; [ 'id' ],
                         E =&gt; [ 'label', 'parent' ]);
    # note it's not necessary to declare lft, rgt, mvg or parent.  We
    # declare parent simply because it might be useful, but
    # DBIx::OO:Tree works with low-level SQL therefore it doesn't
    # require that the DBIx::OO object has these fields.
    # the code below creates the structure presented in [1]
    my $electronics = Category-&gt;tree_append({ label =&gt; 'electronics' });
    my $tvs = $electronics-&gt;tree_append({ label =&gt; 'televisions' });
    my $tube = $tvs-&gt;tree_append({ label =&gt; 'tube' });
    my $plasma = $tvs-&gt;tree_append({ label =&gt; 'plasma' });
    my $lcd = $plasma-&gt;tree_insert_before({ label =&gt; 'lcd' });
    my $portable = $tvs-&gt;tree_insert_after({ label =&gt; 'portable electronics' });
    my $mp3 = $portable-&gt;tree_append({ label =&gt; 'mp3 players' });
    my $flash = $mp3-&gt;tree_append({ label =&gt; 'flash' });
    my $cds = $portable-&gt;tree_append({ label =&gt; 'cd players' });
    my $radios = Category-&gt;tree_append($portable-&gt;id,
                                       { label =&gt; '2 way radios' });
    # fetch and display a subtree
    my $data = $electronics-&gt;tree_get_subtree({
        fields =&gt; [qw( label lft rgt parent )]
    });
    my $levels = Category-&gt;tree_compute_levels($data);
    foreach my $i (@$data) {
        print '  ' x $levels-&gt;{$i-&gt;{id}}, $i-&gt;{label}, &quot;\n&quot;;
    }
    ## or, create DBIx::OO objects from returned data:
    my $array = Category-&gt;init_from_data($data);
    print join(&quot;\n&quot;, (map { '  ' x $levels-&gt;{$_-&gt;id} . $_-&gt;label } @$array));
    # display path info
    my $data = $flash-&gt;tree_get_path;
    print join(&quot;\n&quot;, (map { $_-&gt;{label} } @$data));
    # move nodes around
    $mp3-&gt;tree_reparent($lcd-&gt;id);
    $tvs-&gt;tree_reparent($portable-&gt;id);
    $cds-&gt;tree_reparent(undef);
    $plasma-&gt;tree_move_before($tube-&gt;id);
    $portable-&gt;tree_move_before($electronics-&gt;id);
    # delete nodes
    $lcd-&gt;tree_delete;
</pre> <h2>OVERVIEW</h2>
<p>This module is a complement to DBIx::OO to facilitate storing trees in database using the &quot;nested sets model&quot;, presented in [1]. Its main ambition is to be extremely fast at retrieving data (sacrificing for this the performance of UPDATE-s, INSERT-s or DELETE-s). Currently this module <b>requires</b> you to have these columns in the table:</p>

<pre> - id: primary key (integer)
 - parent: integer, references the parent node (NULL for root nodes)
 - lft, rgt: store the node position
 - mvg: used only when moving nodes
</pre>
<p>&quot;parent&quot; and &quot;mvg&quot; are not esentially required by the nested sets model as presented in [1], but they are necessary for this module to work. In particular, &quot;mvg&quot; is only required by functions that move nodes, such as <b>tree_reparent()</b>. If you don't want to move nodes around you can omit &quot;mvg&quot;.</p>
<p>Retrieval functions should be very fast (one SQL executed). To further promote speed, they don't return DBIx::OO blessed objects, but an array of hashes instead. It's easy to create DBIx::OO objects from these, if required, by calling DBIx::OO-&gt;<b>init_from_data()</b> (see DBIx::OO for more information).</p>
<p>Insert/delete/move functions, however, need to ensure the tree integrity. Here's what happens currently:</p>

<pre> - tree_append, tree_insert_before, tree_insert_after -- these execute
   one SELECT and two UPDATE-s (that potentially could affect a lot of
   rows).
 - tree_delete: execute one SELECT, one DELETE and two UPDATE-s.
 - tree_reparent -- executes 2 SELECT-s and 7 UPDATE-s.  I know, this
   sounds horrible--if you have better ideas I'd love to hear them.
</pre>
<p><b>Note:</b> this module could well work with Class::DBI, although it is untested. You just need to provide the <b>get_dbh()</b> method to your packages, comply to this module's table requirements (i.e. provide the right columns) and it should work just fine. Any success/failure stories are welcome.</p> <h2>DATABASE INTEGRITY</h2>
<p>Since the functions that update the database need to run multiple queries in order to maintain integrity, they should normally do this inside a transaction. However, it looks like MySQL does not support nested transactions, therefore if I call transaction_start / transaction_commit inside these functions they will mess with an eventual transaction that might have been started by the calling code.</p>
<p>In short: you should make sure the updates happen in a transaction, but we can't enforce this in our module.</p> <h2>API</h2> <h3>tree_append($parent_id, \%values)</h3>
<p>Appends a new node in the subtree of the specified parent. If $parent_id is undef, it will add a root node. When you want to add a root node you can as well omit specifying the $parent_id (our code will realize that the first argument is a reference).</p>
<p>$values is a hash as required by <b>DBIx::OO::create()</b>.</p>
<p>Examples:</p>

<pre>    $node = Category-&gt;tree_append({ label =&gt; 'electronics' });
    $node = Category-&gt;tree_append(undef, { label =&gt; 'electronics' });
    $lcd = Category-&gt;tree_append($tvs-&gt;id, { label =&gt; 'lcd' });
    $lcd-&gt;tree_append({ label =&gt; 'monitors' });
</pre>
<p>As you can see, you can call it both as a package method or as an object method. When you call it as a package method, it will look at the type of the first argument. If it's a reference, it will guess that you want to add a root node. Otherwise it will add the new node under the specified parent.</p>
<p>Beware of mistakes! Do NOT call it like this:</p>

<pre>    $tvs = Category-&gt;search({ label =&gt; 'televisions' })-&gt;[0];
    Category-&gt;tree_append($tvs, { label =&gt; 'lcd' });
</pre>
<p>If you specify a parent, it MUST be its ID, not an object!</p> <h3>tree_insert_before, tree_insert_after ($anchor, \%values)</h3>
<p>Similar in function to tree_append, but these functions allow you to insert a node before or after a specified node ($anchor).</p>
<p>Examples:</p>

<pre>    $lcd-&gt;tree_insert_after({ label =&gt; 'plasma' });
    $lcd-&gt;tree_insert_before({ label =&gt; 'tube' });
    # Or, as a package method:
    Category-&gt;tree_insert_after($lcd-&gt;id, { label =&gt; 'plasma' });
    Category-&gt;tree_insert_before($lcd-&gt;id, { label =&gt; 'tube' });
</pre>
<p>Note that specifying the parent is not required, because it's clearly that the new node should have the same parent as the anchor node.</p> <h3>tree_reparent($source_id, $dest_id)</h3>
<p>This function will remove the $source node from its current parent and append it to the $dest node. As with the other functions, you can call it both as a package method or as an object method. When you call it as an object method, it's not necessary to specify $source.</p>
<p>You can specify <i>undef</i> for $dest_id, in which case $source will become a root node (as if it would be appended with tree_append(undef)).</p>
<p>No nodes are DELETE-ed nor INSERT-ed by this function. It simply moves <i>existing</i> nodes, which means that any node ID-s that you happen to have should remain valid and point to the same nodes. However, the tree structure is changed, so if you maintain the tree in memory you have to update it after calling this funciton. Same applies to <b>tree_move_before()</b> and <b>tree_move_after()</b>.</p>
<p>Examples:</p>

<pre>    # the following are equivalent
    Category-&gt;tree_reparent($lcd-&gt;id, $plasma-&gt;id);
    $lcd-&gt;tree_reparent($plasma-&gt;id);
</pre>
<p>This function does a lot of work in order to maintain the tree integrity, therefore it might be slow.</p>
<p>NOTE: it doesn't do any safety checks to make sure moving the node is allowed. For instance, you can't move a node to one of its child nodes.</p> <h3>tree_move_before, tree_move_after ($source_id, $anchor_id)</h3>
<p>These functions are similar to a reparent operation, but they allow one to specify <i>where</i> to put the $source node, in the subtree of $anchor's parent. See <b>tree_reparent()</b>.</p>
<p>Examples:</p>

<pre>    $portable-&gt;tree_move_before($electronics-&gt;id);
    Category-&gt;tree_move_after($lcd-&gt;id, $flash-&gt;id);
</pre> <h3>tree_delete($node_id)</h3>
<p>Removes a node (and its full subtree) from the database.</p>
<p>Equivalent examples:</p>

<pre>    Category-&gt;tree_delete($lcd-&gt;id);
    $lcd-&gt;tree_delete;
</pre> <h3>tree_get_subtree(\%args)</h3>
<p>Retrieves the full subtree of a specified node. $args is a hashref that can contain:</p>

<pre> - parent : the ID of the node whose subtree we want to get
 - where  : an WHERE clause in SQL::Abstract format
 - limit  : allows you to limit the results (using SQL LIMIT)
 - offset : SQL OFFSET
 - fields : (arrayref) allows you to specify a list of fields you're
            interested in
</pre>
<p>This can be called as a package method, or as an object method.</p>
<p>Examples first:</p>

<pre>    $all_nodes = Category-&gt;tree_get_subtree;
    $nodes = Category-&gt;tree_get_subtree({ parent =&gt; $portable-&gt;id });
    ## OR
    $nodes = $portable-&gt;tree_get_subtree;
    # Filtering:
    $nodes = Category-&gt;tree_get_subtree({ where =&gt; { label =&gt; { -like =&gt; '%a%' }}});
    # Specify fields:
    $nodes = Category-&gt;tree_get_subtree({ fields =&gt; [ 'label' ] });
</pre>
<p>This function returns an array of hashes that contain the fields you required. If you specify no fields, 'id' and 'parent' will be SELECT-ed by default. Even if you do specify an array of field names, 'id' and 'parent' would still be included in the SELECT (so you don't want to specify them).</p>
<p>Using this array you can easily create DBIx::OO objects (or in our sample, Category objects):</p>

<pre>    $arrayref = Category-&gt;init_from_data($nodes);
</pre>
<p>OK, let's get to a more real-world example. Suppose we have a forum and we need to list all messages in a thread ($thread_id). Here's what we're going to do:</p>

<pre>    $data = ForumMessage-&gt;tree_get_subtree({
        parent =&gt; $thread_id,
        fields =&gt; [qw( subject body author date )],
    });
    # the above runs one SQL query
    $objects = ForumMessage-&gt;init_from_data($data);
    # the above simply initializes ForumMessage objects from the
    # returned data, B&lt;without&gt; calling the database (since we have
    # the primary key automatically selected by tree_get_subtree, and
    # also have cared to select the fields we're going to use).
    # compute the level of each message, to indent them easily
    $levels = ForumMessage-&gt;tree_compute_levels($data);
    # and now display them
    foreach my $msg (@$objects) {
        my $class = 'level' . $levels{$msg-&gt;id};
        print &quot;&lt;div class='$class'&gt;&quot;, $msg-&gt;subject, &quot;&lt;br&gt;&lt;br&gt;&quot;,
              $msg-&gt;body, &quot;&lt;br&gt;&lt;br&gt;By: &quot;, $msg-&gt;author, &quot;&lt;/div&gt;&quot;;
    }
    # and indentation is now a matter of CSS. ;-) (define level0,
    # level1, level2, etc.)
</pre>
<p>All this can be done with a single SQL query. Of course, note that we didn't even need to initialize the $objects array--that's mainly useful when you want to update the database.</p> <h3>tree_get_path(\%args)</h3>
<p>Retrieves the path of a given node. $args is an hashref that can contain:</p>

<pre> - id     : the ID of the node whose path you're interested in
 - fields : array of field names to be SELECT-ed (same like
   tree_get_subtree)
</pre>
<p>This returns data in the same format as <b>tree_get_subtree()</b>.</p> <h3>tree_get_next_sibling, tree_get_prev_sibling</h3>
<p>XXX: this info may be inaccurate</p>
<p>Return the next/previous item in the tree view. $args has the same significance as in &quot;tree_get_path&quot;. $args-&gt;{id} defines the reference node; if missing, it's assumed to be $self.</p> <h3>tree_get_next, tree_get_prev</h3>
<p>XXX: this info may be inaccurate</p>
<p>Similar to &quot;tree_get_next_sibling&quot; / &quot;tree_get_prev_sibling&quot; but allow $args-&gt;{where} to contain a WHERE clause (in SQL::Abstract format) and returns the next/prev item that matches the criteria.</p> <h3>tree_compute_levels($data)</h3>
<p>This is an utility function that computes the level of each node in $data (where $data is an array reference as returned by tree_get_subtree or tree_get_path).</p>
<p>This is generic, and it's simply for convenience--in particular cases you might find it faster to compute the levels yourself.</p>
<p>It returns an hashref that maps node ID to its level.</p>
<p>In [1] we can see there is a method to compute the subtree depth directly in SQL, I will paste the relevant code here:</p>

<pre>  SELECT node.name, (COUNT(parent.name) - (sub_tree.depth + 1)) AS depth
  FROM nested_category AS node,
        nested_category AS parent,
        nested_category AS sub_parent,
        (
                SELECT node.name, (COUNT(parent.name) - 1) AS depth
                FROM nested_category AS node,
                nested_category AS parent
                WHERE node.lft BETWEEN parent.lft AND parent.rgt
                AND node.name = 'PORTABLE ELECTRONICS'
                GROUP BY node.name
                ORDER BY node.lft
        )AS sub_tree
  WHERE node.lft BETWEEN parent.lft AND parent.rgt
        AND node.lft BETWEEN sub_parent.lft AND sub_parent.rgt
        AND sub_parent.name = sub_tree.name
  GROUP BY node.name
  ORDER BY node.lft;
</pre>
<p>I find it horrible.</p> <h2>TODO</h2>
<pre> - Allow custom names for the required fields (lft, rgt, mvg, id,
   parent).
 - Allow custom types for the primary key (currently they MUST be
   integers).
</pre> <h2>REFERENCES</h2>
<pre> [1] MySQL AB: Managing Hierarchical Data in MySQL, by Mike Hillyer
     http://dev.mysql.com/tech-resources/articles/hierarchical-data.html
</pre> <h2>SEE ALSO</h2>
<p>DBIx::OO</p> <h2>AUTHOR</h2>
<p>Mihai Bazon, &lt;mihai.bazon@gmail.com&gt; <br/> http://www.dynarch.com/ <br/> http://www.bazon.net/mishoo/</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Mihai Bazon 2006. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
