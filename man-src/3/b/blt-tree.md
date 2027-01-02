---
title: "blt::tree(3)"
name: "blt-tree"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-tree/"
description: "tree – Create and manage tree data objects."
---

<p>tree – Create and manage tree data objects.</p> <h2>SYNOPSIS</h2>
<p>tree create ?-fixed? ?-dictset? ?-keyhash N? ?treeName?</p><p>tree destroy treeName...</p><p>tree names ?pattern?</p><p>tree op subcmd ?subsubcmd ...? treeName ?arg arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tree command</b> is used to create, destroy, and provide Tcl access to a <b>tree object</b>. A <b>tree object</b> is an ordered tree of nodes where each node can have data key-values, tags and a label. The <b>treeview</b> widget uses a <b>tree object</b>.</p>
 <h2>INTRODUCTION</h2>
<p>Tree provides Tcl with a rich API for managing complex data structures. Here is a simple example.</p>
 <pre>
 set t [tree create]
 set id [$t insert 0]
 $t set $id X 2
 set n [$t get $id X]
 # Create a node with label
 $t insert 0 -label A
 $t set 0-&gt;A    X 1
 set n [$t get 0-&gt;A X]</pre> 
<p>Labels provide convenient <b>-&gt;</b> indexing relative a starting node.</p>
<p>Nodes may also be created with initial data values.</p>
 <pre>
 $t insert 0 -label A -data {X 1   Y &quot;a 1 b 2&quot;}
 $t incr  0-&gt;A X 3
 $t set   0-&gt;A Y(a) 4</pre> 
<p>Note round braces are used to access sub-values in a <b>dict-array</b>. See the section <small><b>DICT-ARRAYS</b></small> below for details. <br/>
</p>
 <h2>SYNTAX</h2>
<dl> 
<dt><b>tree create</b> ?<b>-fixed</b>? ?<b>-dictset</b>? ?<b>-keyhash</b> <i>N</i>? ?<i>treeName</i>?</dt> 
<dd>Creates a new tree object. The name of the new tree is returned and a Tcl command is created. If no <i>treeName</i> argument is present, then the name of the tree is automatically generated in the form &quot;<b>tree0</b>&quot;, &quot;<b>tree1</b>&quot;, etc relative to the current namespace. A tree name (if given) can not start with a dash. Tree names containing the substring &quot;<b>#auto</b>&quot; will be replaced with a generated identifier. For example, the name <b>data#auto</b> will translate to <b>datatree0</b>. Note that when the Tcl command is deleted the <b>tree object</b> also gets freed. <p>Newly created trees always contain a single root node with id <b>0</b> that can not be deleted.</p> <p>Switches for <b>create</b> are listed below:</p> </dd>
</dl> <dl> 
<dt><b>-fixed</b></dt> 
<dd>Make <b>insert</b> automatically set the <b>-fixed</b> flag. This will disallow later setting of keys not given as <i>-data</i> to the insert. This includes dict-array keys. See the <b>fixed</b> sub-command.</dd> 
<dt><b>-dictset</b></dt> 
<dd>Define that any update of an <b>array</b> field will coerce the array object to a dict object. a dict will preserve order of sub-field keys on update. See the <b>dictset</b> sub-command.</dd> 
<dt><b>-keyhash</b> <i>size</i></dt> 
<dd>Define the size beyond which node key storage starts using a hash (the default is 21 keys). Normally small numbers of keys are stored as a list. But once more than <i>size</i> keys are added to a node, key storage converts to a hash. This affects the order of key iteration (eg. for <b>get</b>/<b>names</b>/<b>values</b>). A list will iterate in the order in which keys were added, whereas the order of a hash is undetermined. For large numbers of ordered keys, specify a really large <i>size</i> (eg. 1000000).</dd>
</dl> 
<dl> 
<dt><b>tree destroy</b> <i>treeName</i>...</dt> 
<dd>Releases one of more trees. The Tcl command associated with <i>treeName</i> is also removed. Trees are reference counted. The internal tree data object isn't destroyed until no one else is using the tree.</dd> 
<dt><b>tree names</b> ?<i>pattern</i>?</dt> 
<dd>Returns the names of all tree objects. if a <i>pattern</i> argument is given, then the only those trees whose name matches pattern will be listed.</dd> 
<dt><b>tree op</b> <i>subcmd</i> ?<i>subsubcmd ...</i>? <i>treeName</i> ?<i>arg arg ...</i>?</dt> 
<dd>Provide direct calls to sub-commands, without going through the object command. Aside from self documentating, it allows wize to provide support checked tree calls.</dd>
</dl> <h2>NODE IDS AND TAGS</h2>
<p>Nodes in a tree object may be referenced by id or by tag. Each node has a unique serial number or id that is assigned to it at creation. The id of an node never changes or is reused unless all nodes in a tree are delete.</p>
<p>A node may also have any number of tags associated with it. A tag is just a string of characters, and it may take any form but can not start with an integer. For example, &quot;<b>x123</b>&quot; is valid, but &quot;<b>123x</b>&quot; is not. The same tag may be associated with one or multiple nodes (ranges or <i>tagnode</i>). Ranges are commonly used to group nodes in various interesting ways.</p>
<p>Commands that take a <i>tagnode</i> can operate on ranges and will accept either a tag or a list of zero or more integer node numbers. A node-list may contain only integers, and can not have leading spaces. Node-lists simplify the use of iterating commands because it avoids excessive use of <b>eval</b>.</p>
<p>There are four built-in or psuedo tags:</p> <dl> 
<dt><b>all</b></dt> 
<dd>Applies to every node in the tree.</dd> 
<dt><b>nonroot</b></dt> 
<dd>Applies to every node in the tree except the root node.</dd> 
<dt><b>rootchildren</b></dt> 
<dd>Applies to every node in the tree whose parent is the root node.</dd> 
<dt><b>root</b></dt> 
<dd>Managed automatically by the tree object, <b>root</b> specifies the node that is currently set as the root node for the tree.</dd>
</dl> <p>When specifying nodes in tree object commands, if the specifier is an integer then it is assumed to refer to the single node with that id. If the specifier is not an integer, then it is assumed to refer to all of the nodes in the tree that have a tag matching the specifier. The symbol <i>node</i> is used below to indicate that an argument specifies either an id or a tag that selects a single node. A <i>tagnode</i> is either a tag that selects a group of nodes, or it's a list of zero or more integer node numbers. Many tree commands only operate on a single node at a time; if <i>node</i> is specified in a way that names multiple items, then an error &quot;refers to more than one node&quot; is generated.</p> <h2>NODE MODIFIERS</h2>
<p>You can also specify node in relation to another node by appending one or more modifiers to the node id or tag after <b>-&gt;</b>. A modifier refers to a node in relation to the specified node. For example, &quot;<b>root-&gt;firstchild</b>&quot; selects the first subtree of the root node.</p>
<p>The following modifiers are available:</p> <dl> 
<dt><b>firstchild</b></dt> 
<dd>Selects the first child of the node.</dd> 
<dt><b>lastchild</b></dt> 
<dd>Selects the last child of the node.</dd> 
<dt><b>nextnode</b></dt> 
<dd>Selects the next node in preorder to the node.</dd> 
<dt><b>nextsibling</b></dt> 
<dd>Selects the next sibling of the node.</dd> 
<dt><b>parentnode</b></dt> 
<dd>Selects the parent of the node.</dd> 
<dt><b>prevnode</b></dt> 
<dd>Selects the previous node in preorder to the node.</dd> 
<dt><b>prevsibling</b></dt> 
<dd>Selects the previous sibling of the node.</dd> 
<dt><b>maxnode</b></dt> 
<dd>The maximum node number.</dd> 
<dt>&quot;<i>label</i>&quot;</dt> 
 
<dt>´<i>label</i>'</dt> 
 
<dt><i>label</i></dt> 
<dd>Selects the child node whose label is <i>label</i>. Enclosing <i>label</i> in quotes (double or single) supports labels with embedded spaces and prevents matching reserved words (eg. a node labeled &quot;parentnode&quot;). If mulitiple child nodes have the same label, the first matching node is used.</dd>
</dl> <p>It's an error if the node can't be found. For example, <b>lastchild</b> and <b>firstchild</b> will generate errors if the node has no children. The exception to this is the <b>index</b> operation which returns -1, allowing you to test if a modifier is valid.</p> <h2>TREE OPERATIONS</h2>
<p>Once you create a tree object, you can use its Tcl command to query or modify it. The general form is</p> <pre><i>treeName</i> <i>operation</i> ?<i>arg</i>?...</pre> <p>Both <i>operation</i> and its arguments determine the exact behavior of the command. The operations available for trees are listed below.</p>
<dl> 
<dt><i>treeName</i> <b>ancestor</b> <i>node1</i> <i>node2</i></dt> 
<dd>Returns the mutual ancestor of the two nodes <i>node1</i> and <i>node2</i>. The ancestor can be one of the two nodes. For example, if <i>node1</i> and <i>node2</i> are the same nodes, their ancestor is <i>node1</i>.</dd> 
<dt><i>treeName</i> <b>append</b> <i>node key</i> <i>string</i> ?<i>string ...</i>?</dt> 
<dd>Append one or more strings to node/key value.</dd> 
<dt><i>treeName</i> <b>appendi</b> <i>tagnode key</i> <i>string</i> ?<i>string ...</i>?</dt> 
<dd>The same as <b>append</b> but accepts a multi-node tag and an undefined key will be initialized to {}. Returns the number of nodes updated.</dd> 
<dt><i>treeName</i> <b>apply</b> <i>node</i> ?<i>switches</i>?</dt> 
<dd>Runs commands for all nodes matching the criteria given by <i>switches</i> for the subtree designated by <i>node</i>. By default all nodes match, but you can set switches to narrow the match. This operation differs from <b>find</b> in two ways: 1) Tcl commands can be invoked both pre- and post-traversal of a node and 2) the tree is always traversed in depth first order. <p>The <b>-exact</b>, <b>-glob</b>, and <b>-regexp</b> switches indicate both what kind of pattern matching to perform and the pattern. By default each pattern will be compared with the node label. You can set more than one of these switches. If any of the patterns match (logical or), the node matches. If the <b>-key</b> switch is used, it designates the data field to be matched.</p> <p>The valid switches are listed below:</p> </dd>
</dl> <dl> 
<dt><b>-depth</b> <i>number</i></dt> 
<dd>Descend at most <i>number</i> (a non-negative integer) levels If <i>number</i> is <b>1</b> this means only apply the tests to the children of <i>node</i>.</dd> 
<dt><b>-exact</b> <i>string</i></dt> 
<dd>Matches each node using <i>string</i>. The node must match <i>string</i> exactly.</dd> 
<dt><b>-glob</b> <i>string</i></dt> 
<dd>Test each node to <i>string</i> using global pattern matching. Matching is done in a fashion similar to that used by <b>string match</b>.</dd> 
<dt><b>-invert</b></dt> 
<dd>Invert the results of the pattern matching of <b>-name</b>.</dd> 
<dt><b>-isleaf</b></dt> 
<dd>Only test nodes with no children.</dd> 
<dt><b>-istree</b></dt> 
<dd>Only test nodes with children.</dd> 
<dt><b>-key</b> <i>key</i></dt> 
 
<dt><b>-keyglob</b> <i>key</i></dt> 
 
<dt><b>-keyregexp</b> <i>key</i></dt> 
 
<dt><b>-keyexact</b> <i>key</i></dt> 
<dd>If pattern matching is selected (using the <b>-exact</b>, <b>-glob</b>, or <b>-regexp</b> switches), compare the values of the data field keyed by <i>key</i> instead of the node's label. If no pattern matching switches are set, then any node with this data key will match. The field names may also be patterns using <b>-keyglob</b>, etc.</dd> 
<dt><b>-nocase</b></dt> 
<dd>Ignore case when matching patterns.</dd> 
<dt><b>-precommand</b> <i>command</i></dt> 
<dd>Invoke <i>command</i> for each matching node. Before <i>command</i> is invoked, the id of the node is appended. You can control processing by the return value of <i>command</i>. If <i>command</i> generates an error, processing stops and the <b>find</b> operation returns an error. But if <i>command</i> returns <b>break</b>, then processing stops, no error is generated. If <i>command</i> returns <b>continue</b>, then processing stops on that subtree and continues on the next.</dd> 
<dt><b>-postcommand</b> <i>command</i></dt> 
<dd>Invoke <i>command</i> for each matching node. Before <i>command</i> is invoked, the id of the node is appended. You can control processing by the return value of <i>command</i>. If <i>command</i> generates an error, processing stops and the <b>find</b> operation returns an error. But if <i>command</i> returns <b>break</b>, then processing stops, no error is generated. If <i>command</i> returns <b>continue</b>, then processing stops on that subtree and continues on the next.</dd> 
<dt><b>-regexp</b> <i>string</i></dt> 
<dd>Test each node using <i>string</i> as a regular expression pattern.</dd> 
<dt><b>-tag</b> <i>string</i></dt> 
<dd>Only test nodes that have the tag <i>string</i>.</dd> 
<dt><b>-usepath</b></dt> 
<dd>Use the node's full path when comparing nodes. The node's full path is a list of labels, starting from the root of each ancestor and the node label. The default is to compare only the node label.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>attach</b> ?<b>-notags</b>? ?<i>treeObject</i>?</dt> 
<dd>Queries or attaches to an existing tree object <i>treeObject</i>. This is primarly used where the tree object was previously created via the C API (eg. via TreeView). The current tree associated with <i>treeName</i> is discarded. In addition, the current set of tags, notifier events, and traces are removed. If <b>-notags</b> is given, tags will not be shared.</dd> 
<dt><i>treeName</i> <b>children</b> ?<b>-labels</b>? <i>node</i> ?<i>first</i>? ?<i>last</i>?</dt> 
<dd>Returns a list of children for <i>node</i>. If <i>node</i> is a leaf, then an empty string is returned. If <i>first</i> and/or <i>last</i> are given they are the integer index of the children to display. If the <b>-labels</b> option is used, labels are returned instead of the nodes.</dd> 
<dt><i>treeName</i> <b>copy</b> <i>srcNode</i> ?<i>destTree</i>? <i>parentNode</i> ?<i>switches</i>?</dt> 
<dd>Copies <i>srcNode</i> into <i>parentNode</i>. Both nodes <i>srcNode</i> and <i>parentNode</i> must already exist. The id of the new node is returned. You can copy from one tree to another. If a <i>destTree</i> argument is present, it indicates the name of the destination tree. By default both the source and destination trees are the same. The valid <i>switches</i> are listed below:</dd>
</dl> <dl> 
<dt><b>-label</b> <i>string</i></dt> 
<dd>Label <i>destNode</i> as <i>string</i>. By default, <i>destNode</i> has the same label as <i>srcNode</i>.</dd> 
<dt><b>-overwrite</b></dt> 
<dd>Overwrite nodes that already exist. Normally nodes are always created, even if there already exists a node by the same name. This switch indicates to add or overwrite the node's data fields.</dd> 
<dt><b>-recurse</b></dt> 
<dd>Recursively copy all the subtrees of <i>srcNode</i> as well. In this case, <i>srcNode</i> can't be an ancestor of <i>destNode</i> as it would result in a cyclic copy.</dd> 
<dt><b>-reverse</b></dt> 
<dd>Reverse the direction of the copy.</dd> 
<dt><b>-tags</b></dt> 
<dd>Copy tag information. Normally the following node is copied: its label and data fields. This indicates to copy tags as well.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>create</b> ?<i>switches</i>?</dt> 
<dd>Cause the creation of zero or more nodes. Exactly one of <b>-num</b>, <b>-nodes</b> or <b>-path</b> is required. This can create all nodes in a given <b>-path</b> or efficiently populate a tree with large numbers of nodes. The return values is the id of the last created node (or <b>-path</b> element). The valid flags for <i>switches</i> are described below.</dd>
</dl> <dl> 
<dt><b>-fixed</b></dt> 
<dd>Set the fixed flag.</dd> 
<dt><b>-data</b> <i>list</i></dt> 
<dd>Data to set in each node.</dd> 
<dt><b>-labelstart</b> <i>number</i></dt> 
<dd>The label generated nodes is to use a sequence number starting from <i>number</i>. The default is to just use the node id.</dd> 
<dt><b>-nodes</b> <i>list</i></dt> 
<dd>List of nodes ids to create. The <b>-offset</b> option can specify a constant to add.</dd> 
<dt><b>-num</b> <i>number</i></dt> 
<dd>The number of nodes to create.</dd> 
<dt><b>-offset</b> <i>number</i></dt> 
<dd>Number to add to each element in <b>-nodes</b>. For example, if loading sqlite rowids you should use 1. The default is 0.</dd> 
<dt><b>-parent</b> <i>node</i></dt> 
<dd>The <i>node</i> to insert children into. The default is the root node.</dd> 
<dt><b>-path</b> <i>pathList</i></dt> 
<dd>Verify that a path exists and create any missing nodes. Uses labels in <i>pathList</i> to lookup nodes, creating them if not found. The id for the last node in the path is returned (created or not).</dd> 
<dt><b>-pos</b> <i>number</i></dt> 
<dd>The position where to insert child nodes. The default is -1, meaning append.</dd> 
<dt><b>-prefix</b> <i>str</i></dt> 
<dd>String prefix to add to each nodes label.</dd> 
<dt><b>-start</b> <i>number</i></dt> 
<dd>Node nuber to start from when using <b>-num</b>. The default is 1.</dd> 
<dt><b>-tags</b> <i>tagList</i></dt> 
<dd>List of tags to add to each newly created node.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>degree</b> <i>node</i></dt> 
<dd>Returns the number of children of <i>node</i>.</dd> 
<dt><i>treeName</i> <b>delete</b> <i>node</i>...</dt> 
<dd>Recursively deletes one or more nodes from the tree. The node and all its descendants are removed. The one exception is the root node. In this case, only its descendants are removed. The root node will remain. Any tags or traces on the nodes are released.</dd> 
<dt><i>treeName</i> <b>depth</b> <i>node</i></dt> 
<dd>Returns the depth of the node. The depth is the number of steps from the node to the root of the tree. The depth of the root node is <b>0</b>.</dd> 
<dt><i>treeName</i> <b>dictset</b> ?<i>bool</i>?</dt> 
<dd>Get or set the dictset flag for the tree which causes any set of an array sub-fields to force the value to type dict. Unlike array types, dicts preserve the order of elements. Setting this to one has the same effect as using the <b>-dictset</b> flag at tree creation time.</dd> 
<dt><i>treeName</i> <b>dump</b> <i>node</i> ?<i>switches</i>?</dt> 
<dd>Save tree data for <i>node</i> and its descendants. With the <b>-file</b> option, output goes to the file <i>fileName</i> (this is unsupported in a safe interp). With the <b>-channel</b> option, data is output to channel <i>chan</i>. If neither option is given, the dump is returned as data. <p>The subtree designated by <i>node</i> is traversed to obtain the following information for each node: 1) the node's path relative to <i>node</i>, 2) a sublist key value pairs representing the node's data fields, and 3) a sublist of tags. and 4) the label This list returned can be used later to copy or restore the tree with the <b>restore</b> operation.</p> <p>The valid <i>switches</i> are listed below.</p> </dd>
</dl> <dl> 
<dt><b>-channel </b><i>chan</i></dt> 
<dd>Obtain data from from the given channel <i>chan</i>. The channel is not closed afterwards.</dd> 
<dt><b>-file </b><i>fileName</i></dt> 
<dd>Obtain data from from the file. <i>fileName</i>. This options is unsupported in a safe interp.</dd> 
<dt><b>-keys </b><i>list</i></dt> 
<dd>A list of patterns of matching keys to be dumped.</dd> 
<dt><b>-skipkeys </b><i>list</i></dt> 
<dd>A list of patterns of matching keys not to be dumped.</dd> 
<dt><b>-tag </b><i>pattern</i></dt> 
<dd>A pattern match for tags to include in a node dump.</dd> 
<dt><b>-skiptag </b><i>pattern</i></dt> 
<dd>A pattern match for tags to not include in a node dump.</dd> 
<dt><b>-notags</b></dt> 
<dd>Do not restore any tags</dd> 
<dt><b>-nopath</b></dt> 
<dd>To save space, do not dump the full path for each node. Instead output periods for all but the last path element. Full paths are used only for partial restores.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>exists</b> <i>node</i> ?<i>key</i>?</dt> 
<dd>Indicates if <i>node</i> exists in the tree. If a <i>key</i> argument is present then the command also indicates if the named data field exists.</dd> 
<dt><i>treeName</i> <b>find</b> ?<i>switches</i>?</dt> 
<dd>Finds for all nodes matching the criteria given by <i>switches</i> for the subtree designated by <i>node</i>. A list of the selected nodes is returned. By default all nodes match, but you can set switches to narrow the match. <p>The <b>-exact</b>, <b>-glob</b>, and <b>-regexp</b> switches indicate what kind of pattern matching to perform for <b>-name</b>. By default the pattern will be compared with the node label. If the <b>-key</b> switch is used, it designates the data field to be matched.</p> <p>The order in which the nodes are traversed is controlled by the <b>-order</b> switch. The possible orderings are <b>preorder</b>, <b>postorder</b>, <b>inorder</b>, and <b>breadthfirst</b>. The default is <b>preorder</b>.</p> <p>The valid switches are listed below:</p> </dd>
</dl> <dl> 
<dt><b>-addtag</b> <i>string</i></dt> 
<dd>Add the tag <i>string</i> to each selected node. The tag will be created even if no nodes are tagged.</dd> 
<dt><b>-column</b> <i>key</i></dt> 
<dd>Use value with field given by <i>key</i>. Like the <b>treeview find -column</b> option, this key may contain an array referrence.</dd> 
<dt><b>-cmdargs</b> <i>columns</i></dt> 
<dd>Specify columns whose values are to be appended to <b>-command</b>.</dd> 
<dt><b>-command</b> <i>command</i></dt> 
<dd>Invoke <i>command</i> for each matching node. Before <i>command</i> is invoked, the id of the node is appended. You can control processing by the return value of <i>command</i>. If <i>command</i> generates an error, processing stops and the <b>find</b> operation returns an error. But if <i>command</i> returns <b>break</b>, then processing stops, no error is generated. If <i>command</i> returns <b>continue</b>, then processing stops on that subtree and continues on the next. If <i>command</i> returns <b>return</b>, then the returned integer is used to indicate 1 for match or 0 for mismatch.</dd> 
<dt><b>-count</b></dt> 
<dd>Just return the number of matches.</dd> 
<dt><b>-depth</b> <i>number</i></dt> 
<dd>Include only nodes with level equal to <i>number</i>.</dd> 
<dt><b>-exact</b></dt> 
<dd>Matches each node exactly.</dd> 
<dt><b>-exec</b> <i>script</i></dt> 
<dd>Specifies a Tcl script to be evaluated for each matching node. If <b>-var</b> was also specified, that variable is set with the value of the node id before each evaluation. Otherwise, percent sustitutions are performed: note this is much less efficient than using either <b>-var</b> or <b>-command</b> <p>The result of each eval gets appended to the return list, unless the script issues a CONTINUE, in which case that node is skipped.</p> <p>The available percent substitutions on <i>string</i> are:</p> </dd>
</dl> <dl> 
<dt><b>%#</b></dt> 
<dd>The id of the node.</dd> 
<dt><b>%W</b></dt> 
<dd>The pathname of the tree.</dd> 
<dt><b>%p</b></dt> 
<dd>The label of the node.</dd> 
<dt><b>%P</b></dt> 
<dd>The full pathname of the node.</dd> 
<dt><b>%R</b></dt> 
<dd>The -&gt; delimited path from root, eg. &quot;root-&gt;able-&gt;baker-&gt;charlie&quot;</dd> 
<dt><b>%r</b></dt> 
<dd>The -&gt; delimited path from 0, eg. &quot;0-&gt;able-&gt;baker-&gt;charlie&quot;</dd> 
<dt><b>%T</b></dt> 
<dd>The dot delimited tag path eg. &quot;.able.baker.charlie&quot;</dd> 
<dt><b>%V</b></dt> 
<dd>The value if using <b>-key</b> or the label otherwise.</dd> 
<dt><b>%D</b></dt> 
<dd>The data for the node, ie. like that returned from <b>get</b>.</dd> 
<dt><b>%%</b></dt> 
<dd>Translates to a single percent.</dd>
</dl> <dl> 
<dt><b>-glob</b></dt> 
<dd>Test each node using global pattern matching. Matching is done in a fashion similar to that used by the <b>string match</b>.</dd> 
<dt><b>-invert</b></dt> 
<dd>Invert the pattern matching of <b>-name</b>.</dd> 
<dt><b>-isarray</b></dt> 
<dd>Only test nodes where the specified <b>-key</b> value is an array. Can not be used with <b>-name</b>. The <b>-invert</b> flag will invert the meaning of the check. Note that this will attempt to convert the key value in each traversed node into an array type.</dd> 
<dt><b>-isempty</b></dt> 
<dd>Only match nodes where the specified <b>-column</b> key value was unset.</dd> 
<dt><b>-isfixed</b></dt> 
<dd>Only test nodes that have used <b>fixed 1</b>.</dd> 
<dt><b>-isleaf</b></dt> 
<dd>Only test nodes with no children.</dd> 
<dt><b>-isnotfixed</b></dt> 
<dd>Only test nodes that have not used <b>fixed 1</b>.</dd> 
<dt><b>-istree</b></dt> 
<dd>Only test nodes with children.</dd> 
<dt><b>-keycount</b> <i>num</i></dt> 
<dd>Only test if number of keys is equal to <i>num</i>.</dd> 
<dt><b>-key</b> <i>key</i></dt> 
 
<dt><b>-keyglob</b> <i>key</i></dt> 
 
<dt><b>-keyregexp</b> <i>key</i></dt> 
 
<dt><b>-keyexact</b> <i>key</i></dt> 
<dd>Compare the values of the data field keyed by <i>key</i> instead of the node's label. If no <b>-name</b> pattern is used then any node with this data key will match. The key names may also be patterns using <b>-keyglob</b>, etc.</dd> 
<dt><b>-limit</b> <i>number</i></dt> 
<dd>Stop processing after <i>number</i> (a positive integer) matches.</dd> 
<dt><b>-maxdepth</b> <i>number</i></dt> 
<dd>Include only nodes at level <i>number</i> or less.</dd> 
<dt><b>-mindepth</b> <i>number</i></dt> 
<dd>Include only nodes at level <i>number</i> or greater.</dd> 
<dt><b>-name</b> <i>string</i></dt> 
<dd>The name to use for pattern matching.</dd> 
<dt><b>-nocase</b></dt> 
<dd>Ignore case when matching patterns.</dd> 
<dt><b>-nodes </b><i>tagnode</i></dt> 
<dd>Search only in <i>tagnode</i>, which is either a tag or a list of nodes ids. This makes possible nested searches. Note this option is incompatible with <b>-top</b> and <b>-notop</b>.</dd> 
<dt><b>-notop</b></dt> 
<dd>Exclude the <b>-top</b> or starting node.</dd> 
<dt><b>-order</b> <i>string</i></dt> 
<dd>Traverse the tree and process nodes according to <i>string</i>. <i>String</i> can be one of the following:</dd>
</dl> <dl> 
<dt><b>breadthfirst</b></dt> 
<dd>Process the node and the subtrees at each sucessive level. Each node on a level is processed before going to the next level.</dd> 
<dt><b>inorder</b></dt> 
<dd>Recursively process the nodes of the first subtree, the node itself, and any the remaining subtrees.</dd> 
<dt><b>postorder</b></dt> 
<dd>Recursively process all subtrees before the node.</dd> 
<dt><b>preorder</b></dt> 
<dd>Recursively process the node first, then any subtrees (default).</dd>
</dl> <dl> 
<dt><b>-usepath</b></dt> 
<dd>Use the node's full path when doing the comparison. The default is to compare only the node label.</dd> 
<dt><b>-regexp</b></dt> 
<dd>Test each node using regular expression pattern matching.</dd> 
<dt><b>-reldepth</b></dt> 
<dd>Change the meaning of <b>-depth</b>, <b>-mindepth</b> and <b>-maxdepth</b> to be relative to the <b>-top</b> node.</dd> 
<dt><b>-return </b><i>key</i></dt> 
<dd>Return the value of the given <i>key</i>, or the empty string if none. If the given <i>key</i> is the empty string, the node label will be returned. If no value was found and the given <i>key</i> starts with a percent returns the sustitution as per <b>-exec</b>. Note that a percent substitution longer than 2 chars will append values as list elements.</dd> 
<dt><b>-strict</b></dt> 
<dd>Generate an error if a given key value is unset when using <b>-return</b>.</dd> 
<dt><b>-top </b><i>node</i></dt> 
<dd>Search is only at <i>node</i> and it's descendants. The default is the root node.</dd> 
<dt><b>-var </b><i>variable</i></dt> 
<dd>A variable to set with the node id before each iteration of the <b>-exec</b> script.</dd> 
<dt><b>-withouttag</b> <i>string</i></dt> 
<dd>Only test nodes that don't have the tag <i>string</i>.</dd> 
<dt><b>-withtag</b> <i>string</i></dt> 
<dd>Only test nodes that have the tag <i>string</i>.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>findchild</b> <i>node</i> <i>label</i></dt> 
<dd>Searches for a child node <i>label</i> in <i>node</i>. The id of the child node is returned if found. Otherwise <b>-1</b> is returned. This is the same as using <b>index </b><i>node-&gt;label</i>.</dd> 
<dt><i>treeName</i> <b>firstchild</b> <i>node</i></dt> 
<dd>Returns the id of the first child in the <i>node</i>'s list of subtrees. If <i>node</i> is a leaf (has no children), then <b>-1</b> is returned.</dd> 
<dt><i>treeName</i> <b>fixed</b> <i>node</i> ?<i>isfixed</i>?</dt> 
<dd>Get or set the fixed key-fields flag for a node. New key-fields can be added to a node only if fixed is 0 (the default) If <i>node</i> is given as an empty string, operates on the tree flag. Note that copied and restored nodes do not preserve the fixed state.</dd> 
<dt><i>treeName</i> <b>foreach</b> <i>var tagnode script</i></dt> 
<dd>Provides a <b>foreach</b> loop for tree. For each node in <i>tagnode</i> the node-id is assigned to <i>var</i> and then <i>script</i> is evaluated. The <i>tagnode</i> is either a tag or a list of nodes as described in the section <small><b>NODE IDS AND TAGS</b></small> above.</dd> 
<dt><i>treeName</i> <b>get</b> <i>node</i> ?<i>key</i>? ?<i>defaultValue</i>?</dt> 
<dd>Returns a list of key-value pairs of data for <i>node</i>. If <i>key</i> is present, then only the value for that particular data field is returned. It's normally an error if <i>node</i> does not contain the data field <i>key</i>. But if you provide a <i>defaultValue</i> argument, this value is returned instead (<i>node</i> will still not contain <i>key</i>). This feature can be used to access a data field of <i>node</i> without first testing if it exists. This operation may trigger <b>read</b> data traces.</dd> 
<dt><i>treeName</i> <b>incr</b> <i>node key</i> ?<i>amount</i>?</dt> 
<dd>Increment value by 1 or given <i>amount</i> and return the value. The incr operation normally tries to use integers, but uses doubles when one of value or <i>amount</i> is a double.</dd> 
<dt><i>treeName</i> <b>incri</b> <i>tagnode key</i> ?<i>amount</i>?</dt> 
<dd>The same as <b>incr</b> but accepts a multi-node tag and an undefined key will be initialized to 0. Returns the number of nodes updated.</dd> 
<dt><i>treeName</i> <b>index</b> <i>node</i></dt> 
<dd>Returns the id of <i>node</i>. In addition to standard node id form, <i>node</i> can also be a path (a list of labels from the root) as returned by the <b>path</b> command. If <i>node</i> is invalid, then <b>-1</b> is returned.</dd> 
<dt><i>treeName</i> <b>insert</b> <i>parent</i> ?<i>switches</i>?</dt> 
<dd>Inserts a new node into parent node <i>parent</i>. The id of the new node is returned. The following switches are available:</dd>
</dl> <dl> 
<dt><b>-after</b> <i>child</i></dt> 
<dd>Position <i>node</i> after <i>child</i>. The node <i>child</i> must be a child of <i>parent</i>.</dd> 
<dt><b>-before</b> <i>child</i></dt> 
<dd>Position <i>node</i> before <i>child</i>. The node <i>child</i> must be a child of <i>parent</i>.</dd> 
<dt><b>-data</b> <i>dataList</i></dt> 
<dd>Sets the value for each data field in <i>dataList</i> for the new node. <i>DataList</i> is a list of key-value pairs. May not be used in conjuction with <b>-names</b> or <b>-values</b>.</dd> 
<dt><b>-fixed</b> <i>bool</i></dt> 
<dd>If <i>bool</i> is 1, set <b>fixed</b> field mode after initializing the key/value pairs from <b>-data</b>. This disallows creation of new key fields after the node is created. If not given, the tree default for fixed is used.</dd> 
<dt><b>-label</b> <i>string</i></dt> 
<dd>Designates the labels of the node as <i>string</i>. By default, nodes are labeled as <b>0</b>, <b>1</b>, etc.</dd> 
<dt><b>-names</b> <i>nameList</i></dt> 
<dd>The names for the data fields. This must have the same length as <b>-values</b>, and may not be used in conjuction with <b>-data</b>.</dd> 
<dt><b>-node</b> <i>id</i></dt> 
<dd>Designates the id for the node. Normally new ids are automatically generated. This allows you to create a node with a specific id. It is an error if the id is already used by another node in the tree.</dd> 
<dt><b>-pos</b> <i>number</i></dt> 
<dd>Inserts the node into <i>parent</i>'s list of children at position <i>number</i>. The default is to append.</dd> 
<dt><b>-pretags</b> <i>tagList</i></dt> 
<dd>Adds each tag in <i>tagList</i> to the new node, before data is added. Unlike <b>-tags</b>, traces on these tags will fire on key data during the insert.</dd> 
<dt><b>-tags</b> <i>tagList</i></dt> 
<dd>Adds each tag in <i>tagList</i> to the new node. <i>TagList</i> is a list of tags, so be careful if a tag has embedded space.</dd> 
<dt><b>-values</b> <i>valueList</i></dt> 
<dd>The values for the data fields. This must have the same length as <b>-names</b>, and may not be used in conjuction with <b>-data</b>.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>is</b> <i>property</i> <i>args</i></dt> 
<dd>Indicates the property of a node. Both <i>property</i> and <i>args</i> determine the property being tested. Returns <b>1</b> if true and <b>0</b> otherwise. The following <i>property</i> and <i>args</i> are valid:</dd>
</dl> <dl> 
<dt><b>ancestor</b> <i>node1</i> <i>node2</i></dt> 
<dd>Indicates if <i>node1</i> is an ancestor of <i>node2</i>.</dd> 
<dt><b>before</b> <i>node1</i> <i>node2</i></dt> 
<dd>Indicates if <i>node1</i> is before <i>node2</i> in depth first traversal.</dd> 
<dt><b>leaf</b> <i>node</i></dt> 
<dd>Indicates if <i>node</i> is a leaf (it has no subtrees).</dd> 
<dt><b>root</b> <i>node</i></dt> 
<dd>Indicates if <i>node</i> is the designated root. This can be changed by the <b>root</b> operation.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>ismodified</b> ?<i>nodeOrTag</i>? ?<i>isflag</i>?</dt> 
<dd>Get or set modified state for the tree or nodes. With no args returns modified state for tree. With one args returns modified state for a node. With two args set modified state for one or more nodes. In the last case, where ?<i>nodeOrTag</i>? is the tag <b>all</b>, the state for the tree is also set. <p>Newly created nodes are always considered to be modified until explicitly cleared. After clearing, subsequent updates to keys or tags will toggle the node (and tree) modified again.</p> </dd> 
<dt><i>treeName</i> <b>isset</b> <i>node</i> <i>key</i></dt> 
<dd>Return 1 if key is set in node.</dd> 
<dt><i>treeName</i> <b>keys</b> <i>node</i> ?<i>tagnode ...</i>?</dt> 
<dd>Return list of unique keys for all of the given nodes in <i>tagnode</i>. Keys are in no particular order. Accepts nodes and tags or all. See also <b>names</b>.</dd> 
<dt><i>treeName</i> <b>label</b> <i>node</i> ?<i>newLabel</i>?</dt> 
<dd>Returns the label of the node designated by <i>node</i>. If <i>newLabel</i> is present, the node is relabeled using it as the new label.</dd> 
<dt><i>treeName</i> <b>lappend</b> <i>node key</i> <i>value</i> ?<i>value ...</i>?</dt> 
<dd>Append one or more list values to node/key value.</dd> 
<dt><i>treeName</i> <b>lappendi</b> <i>tagnode key</i> <i>value</i> ?<i>value ...</i>?</dt> 
<dd>The same as <b>lappend</b> but accepts a multi-node tag and an undefined key will be initialized to {}. Returns the number of nodes updated.</dd> 
<dt><i>treeName</i> <b>lastchild</b> <i>node</i></dt> 
<dd>Returns the id of the last child in the <i>node</i>'s list of subtrees. If <i>node</i> is a leaf (has no children), then <b>-1</b> is returned.</dd> 
<dt><i>treeName</i> <b>modify</b> <i>tagnode</i> <i>key value</i> ?<i>key value</i>...?</dt> 
<dd>Update one or more fields in one or more nodes in <i>tagnode</i>. As with <b>set</b>, <i>node</i> can be a tag referring to multiple nodes. This is identical to <b>set</b>, except an error is thrown if any of the key fields do not exist. Despite the error, all nodes that do have said fields get updated. For modifying a single node, see <b>update</b>.</dd> 
<dt><i>treeName</i> <b>move</b> <i>node</i> <i>newParent</i> ?<i>switches</i>?</dt> 
<dd>Moves <i>node</i> into <i>newParent</i>. <i>Node</i> is appended to the list children of <i>newParent</i>. <i>Node</i> can not be an ancestor of <i>newParent</i>. The valid flags for <i>switches</i> are described below.</dd>
</dl> <dl> 
<dt><b>-after</b> <i>child</i></dt> 
<dd>Position <i>node</i> after <i>child</i>. The node <i>child</i> must be a child of <i>newParent</i>.</dd> 
<dt><b>-before</b> <i>child</i></dt> 
<dd>Position <i>node</i> before <i>child</i>. The node <i>child</i> must be a child of <i>newParent</i>.</dd> 
<dt><b>-pos</b> <i>number</i></dt> 
<dd>Inserts <i>node</i> into <i>parent</i>'s list of children at position <i>number</i>. The default is -1 to append the node.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>names</b> <i>node</i> ?<i>key</i>? ?<i>pattern</i>?</dt> 
<dd>Return key names for <i>node</i>, in the order defined (if possible). If a key is given, attempts to return ARRAY fields (see DICT-ARRAYS). If a pattern is given, the array keys are limited to those matching the glob pattern. An error is thrown if the convert to array fails (ie. list-length is odd). The <b>type</b> command can be used to query the type. See also <b>values</b>.</dd> 
<dt><i>treeName</i> <b>next</b> <i>node</i></dt> 
<dd>Returns the next node from <i>node</i> in a preorder traversal. If <i>node</i> is the last node in the tree, then <b>-1</b> is returned.</dd> 
<dt><i>treeName</i> <b>nextsibling</b> <i>node</i></dt> 
<dd>Returns the node representing the next subtree from <i>node</i> in its parent's list of children. If <i>node</i> is the last child, then <b>-1</b> is returned.</dd> 
<dt><i>treeName</i> <b>nodeseq</b> ?<i>start</i>?</dt> 
<dd>Get or set the <i>start</i> sequence number for subsequent node insertions not using <b>-node</b>. The default is 0.</dd> 
<dt><i>treeName</i> <b>notify</b> <i>args</i></dt> 
<dd>Manages notification events that indicate that the tree structure has been changed. See the <small><b>NOTIFY OPERATIONS</b></small> section below.</dd> 
<dt><i>treeName</i> <b>oldvalue</b> ?<i>newvalue</i>?</dt> 
<dd>Return the value from before the last (untraced) change operation. This is used primarly by write traces wishing to restore a key to it's pre-write value (eg. read-only variables). The oldvalue is saved internally everytime a change operation occurs to a key value by deferring its deallocation. Changes made during node traces do not affect oldvalue. <p>If <i>newvalue</i> is provided, the current value of oldvalue is discarded and replaced. This is useful really only for releasing large objects.</p> </dd> 
<dt><i>treeName</i> <b>parent</b> <i>node</i></dt> 
<dd>Returns the parent node of <i>node</i>. If <i>node</i> is the root of the tree, then <b>-1</b> is returned.</dd> 
<dt><i>treeName</i> <b>path</b> <i>node</i> ?<i>delim</i>? ?<i>prefix</i>?</dt> 
<dd>Returns the full path (from root) of <i>node</i> using the node labels. If <i>delim</i> is not specified, the result is a list. Otherwise, the result is a string starting with <i>prefix</i> and each element of the path separated by <i>delim</i>. This latter form is useful for building tags like: <b>.able.baker</b></dd> 
<dt><i>treeName</i> <b>position</b> ?<b>-sort</b>? ?<b>-format</b> <i>ftype</i>? <i>node</i> ?<i>node</i> ...?</dt> 
<dd>Returns the position of the node(s) in its parent's list of children. Positions are numbered from 0. The position of the root node is always 0. The value of <i>ftype</i> is one of: <b>position parent-at-position id+position id+parent-at-position</b>.</dd> 
<dt><i>treeName</i> <b>previous</b> <i>node</i></dt> 
<dd>Returns the previous node from <i>node</i> in a preorder traversal. If <i>node</i> is the root of the tree, then <b>-1</b> is returned.</dd> 
<dt><i>treeName</i> <b>prevsibling</b> <i>node</i></dt> 
<dd>Returns the node representing the previous subtree from <i>node</i> in its parent's list of children. If <i>node</i> is the first child, then <b>-1</b> is returned.</dd> 
<dt><i>treeName</i> <b>restore</b> <i>node</i> <i>switches</i></dt> 
<dd>Performs the inverse function of the <b>dump</b> operation, restoring nodes to the tree. The format of the input data is exactly what is returned by the <b>dump</b> operation. It's a list containing information for each node to be restored. The information consists of 1) the relative path of the node, 2) a sublist of key value pairs representing the node's data, 3) a list of tags for the node, and 4) the label. Nodes are created starting from <i>node</i>. Nodes can be listed in any order. If a node's path describes ancestor nodes that do not already exist, they are automatically created. <p>The valid <i>switches</i> are listed below. Exactly one of <b>-channel</b>, <b>-file</b> or <b>-data</b> must be specified.</p> </dd>
</dl> <dl> 
<dt><b>-addtags</b></dt> 
<dd>List of tags to add to each node restored node. Each tag will be created only if a node loaded.</dd> 
<dt><b>-channel </b><i>chan</i></dt> 
<dd>Obtain data from from the given channel <i>chan</i>. The channel is not closed afterwards.</dd> 
<dt><b>-data </b><i>string</i></dt> 
<dd>Data input is from the given <i>string</i>.</dd> 
<dt><b>-file </b><i>fileName</i></dt> 
<dd>Obtain data from from the file. <i>fileName</i>. This options is unsupported in a safe interp.</dd> 
<dt><b>-keys </b><i>list</i></dt> 
<dd>A list of patterns of matching keys to be restored.</dd> 
<dt><b>-skipkeys </b><i>list</i></dt> 
<dd>A list of patterns of matching keys not to be restored.</dd> 
<dt><b>-tag </b><i>pattern</i></dt> 
<dd>A pattern match for tags to include in a node restore.</dd> 
<dt><b>-skiptag </b><i>pattern</i></dt> 
<dd>A pattern match for tags to not include in a node restore.</dd> 
<dt><b>-notags</b></dt> 
<dd>Do not restore any tags</dd> 
<dt><b>-overwrite</b></dt> 
<dd>Overwrite nodes that already exist. Normally nodes are always created, even if there already exists a node by the same name. This switch indicates to overwrite existing node's data fields.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>root</b> ?<i>node</i>?</dt> 
<dd>Returns the id of the root node. Normally this is node <b>0</b>. If a <i>node</i> argument is provided, it will become the new root of the tree. This lets you temporarily work within a subset of the tree. Changing root affects operations such as <b>next</b>, <b>path</b>, <b>previous</b>, etc.</dd> 
<dt><i>treeName</i> <b>set</b> <i>tagnode</i> <i>key value</i> ?<i>key value</i>...?</dt> 
<dd>Sets one or more data fields in <i>node</i>. <i>tagode</i> may be a tag that represents several nodes and a count of the number of nodes updated is returned. <i>Key</i> is the name of the data field to be set, or an array-like reference such as <b>field(subkey)</b>. See the <small><b>DICT-ARRAYS</b></small> section below. <i>Value</i> is the respective keys value. The <i>Key</i> will be created if it does not exists (see <b>modify</b>). <p>The set operation triggers <b>write</b> and <b>create</b> data traces.</p> </dd> 
<dt><i>treeName</i> <b>size</b> <i>node</i></dt> 
<dd>Returns the number of nodes in the subtree. This includes the node and all its descendants. The size of a leaf node is 1.</dd> 
<dt><i>treeName</i> <b>sort</b> <i>node</i> ?<i>switches</i>?</dt> 
<dd>Return nodes in sorted order.</dd>
</dl> <dl> 
<dt><b>-ascii</b></dt> 
<dd>Compare strings using the ASCII collation order.</dd> 
<dt><b>-command</b> <i>string</i></dt> 
<dd>Use command <i>string</i> as a comparison command. To compare two elements, evaluate a Tcl script consisting of command with the five elements appended as additional arguments: <i>the tree, node1, node1, label1, label2</i>. The script should return an integer less than, equal to, or greater than zero if the first element is to be considered less than, equal to, or greater than the second, respectively.</dd> 
<dt><b>-decreasing</b></dt> 
<dd>Sort in decreasing order (largest items come first).</dd> 
<dt><b>-dictionary</b></dt> 
<dd>Compare strings using a dictionary-style comparison. This is the same as <b>-ascii</b> except (a) case is ignored except as a tie-breaker and (b) if two strings contain embedded numbers, the numbers compare as integers, not characters. For example, in <b>-dictionary</b> mode, bigBoy sorts between bigbang and bigboy, and x10y sorts between x9y and x11y.</dd> 
<dt><b>-integer</b></dt> 
<dd>Compare the nodes as integers.</dd> 
<dt><b>-key</b> <i>string</i></dt> 
<dd>Sort based upon the node's data field keyed by <i>string</i>. Normally nodes are sorted according to their label. label.</dd> 
<dt><b>-real</b></dt> 
<dd>Compare the nodes as real numbers.</dd> 
<dt><b>-recurse</b></dt> 
<dd>Recursively sort the entire subtree rooted at <i>node</i>.</dd> 
<dt><b>-reorder</b></dt> 
<dd>Recursively sort subtrees for each node. <b>Warning</b>. Unlike the normal flat sort, where a list of nodes is returned, this will reorder the tree.</dd> 
<dt><b>-usepath</b></dt> 
<dd>Compare the full path of each node. The default is to compare only the node label.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>sqlload</b> ?<i>switches</i>? <i>dbhfile</i> <i>sqlstmt</i></dt> 
<dd>Load tree with the results of evaling the SQL in <i>sqlstmt</i> using <i>dbhfile</i>. The evaluated SQL creates one tree-node per row result. The returned value is the number of rows loaded. <i>Dbhfile</i> is either an <b>sqlite3</b> database handle, or an <b>sqlite3</b> file. <p>The <b>sqlload</b> command can populate a tree with 10k nodes about 7 times faster than <b>sqlite3 eval</b>. It also preserves NULL values and object types (eg. int or double) used internally by sqlite. This eliminates later reconversion within tree. See the <small><b>SQLLOAD EXAMPLE</b></small> below.</p> <p>The following switches are available:</p> </dd>
</dl> <dl> 
<dt><b>-addtags </b><i>taglist</i></dt> 
<dd>The tags in <i>taglist</i> to add to each inserted node. Each tag will be created only if a node loaded.</dd> 
<dt><b>-fixed</b></dt> 
<dd>Set the <b>fixed</b> flag to disallow new keys after creation.</dd> 
<dt><b>-key </b><i>name</i></dt> 
<dd>Store the entire result in the key <i>name</i> instead of creating one key per column. Array notation can be used to then access column results. This is more efficent as it initially stores just one object per row. Conversion to an array is at the first array access (if that occurs).</dd> 
<dt><b>-labelcol </b><i>column</i></dt> 
<dd>The value of <i>column</i> is used as the label. By default the label is the node id.</dd> 
<dt><b>-maprowid </b><i>num</i></dt> 
<dd>This option maps the node id to the rowid plus the constant <i>num</i>. The key for <b>rowid</b> will also not be created. This is applicable only if <b>rowid</b> is returned in the result-set of <i>sqlstmt</i>. If <b>rowid</b> is not in the result set, this option is ignored. If mapping fails (because the tree already contains a requested node) the load will abort at that point with an error. Note that <i>num</i> must be &gt;= 1 since sqlite rowids start from 0, but the root node of the tree uses the node-id 0.</dd> 
<dt><b>-max </b><i>num</i></dt> 
<dd>The maximum number of rows to return. The default is 100,000. Note that SQL queries on large tables should probably always use LIMIT.</dd> 
<dt><b>-nullvalue </b><i>string</i></dt> 
<dd>Define value to use for null values. The default is no value, meaning do not set key if value is null. Note this is different from the sqlite Tcl extension which uses an empty string for NULL.</dd> 
<dt><b>-parent </b><i>string</i></dt> 
<dd>The node where results are inserted as child nodes. The default is the tree root.</dd> 
<dt><b>-pathcol </b><i>column</i></dt> 
<dd>Name of column containing the full path where node is to be created. This works like <b>-treecols</b>, but uses a singl columns.</dd> 
<dt><b>-skipcols </b><i>columns</i></dt> 
<dd>The given <i>columns</i> are not to be added as keys. This is useful mostly in conjuction with <b>-tagcol</b>, <b>-labelcol</b>, <b>-pathcol</b>.</dd> 
<dt><b>-pos </b><i>num</i></dt> 
<dd>Where to insert into parents list of children. Default is -1, meaning to append.</dd> 
<dt><b>-tagcol </b><i>column</i></dt> 
<dd>The value of <i>column</i> is added as a tag.</dd> 
<dt><b>-treecols </b><i>columns</i></dt> 
<dd>Columns whose values concatenated give the path of where node is to be created. This works like <b>-pathcol</b>, but uses multiple columns.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>sum</b> ?<i>switches</i>? <i>tagnode key</i> ?<i>key ...</i>?</dt> 
<dd>Add values in key fields for all <i>tagnode</i> and return the sum. Values that are not doubles (or integer) are ignored.</dd>
</dl> <dl> 
<dt><b>-diff</b><i> value</i></dt> 
<dd>Double value difference to ignore and not do update for <b>-runtotal</b>. This is unused when using <b>-int</b>.</dd> 
<dt><b>-force</b></dt> 
<dd>Force update <b>-runtotal</b> even if value was unchanged. Normally, a check is made to avoid updating unchanged values.</dd> 
<dt><b>-int</b></dt> 
<dd>Use and accept only integer values.</dd> 
<dt><b>-runtotal </b><i>key</i></dt> 
<dd>Place running total in the given key field (if changed).</dd> 
<dt><b>-start </b><i>num</i></dt> 
<dd>The start value for the sum: default is 0.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>supdate</b> <i>node</i> <i>key value</i> ?<i>key value</i>...?</dt> 
<dd>Like <b>update</b>, but uses a string comparison to avoid writes if the value will not be changed. This is useful primarily for avoiding unnecessary write traces.</dd> 
<dt><i>treeName</i> <b>tag</b> <i>args</i></dt> 
<dd>Manages tags for the tree object. See the <small><b>TAG OPERATIONS</b></small> section below.</dd> 
<dt><i>treeName</i> <b>trace</b> <i>args</i></dt> 
<dd>Manages traces for data fields in the tree object. Traces cause Tcl commands to be executed whenever a data field of a node is created, read, written, or unset. Traces can be set for a specific node or a tag, representing possibly many nodes. See the <small><b>TRACE OPERATIONS</b></small> section below.</dd> 
<dt><i>treeName</i> <b>type</b> <i>node</i> <i>key</i></dt> 
<dd>Return type of value. This is the introspected type from the Tcl_Obj value passed to set.</dd> 
<dt><i>treeName</i> <b>update</b> <i>node</i> <i>key value</i> ?<i>key value</i>...?</dt> 
<dd>Like <b>modify</b>, except an error is generated if a tag is used that applies to more than one node.</dd> 
<dt><i>treeName</i> <b>unset</b> <i>node</i> <i>key</i>...</dt> 
<dd>Removes one or more data fields from <i>node</i>. <i>Node</i> may be a tag that represents several nodes. <i>Key</i> is the name of the data field to be removed. It's not an error is <i>node</i> does not contain <i>key</i>. A count of the number of nodes unset is returned. This operation may trigger <b>unset</b> data traces.</dd> 
<dt><i>treeName</i> <b>values</b> <i>node</i> ?<i>key</i>? ?<i>withnames</i>?</dt> 
<dd>Return values for <i>node</i>. The values are returned in the same order as the keys returned from <b>names</b>. <p>If a <i>key</i> is given, array values get returned for the <i>key</i> value. If <i>withname</i> is <b>True</b>, then key names are also returned with the values. This differs from <b>get</b> in that the result is a true Tcl list object, not an array object. If subsequently using an array value in a list context, this can be more efficient by avoiding a split on string representations.</p> </dd> 
<dt><i>treeName</i> <b>vecdump</b> <i>vector</i> <i>key</i> ?<i>tagnode</i>?</dt> 
<dd>Dump key field to a vector. With no <i>tagnode</i>, dumps every node to the 1-1 corresponding vector index. With <i>tag</i> dumps nodes to consequetive vector elements.</dd> 
<dt><i>treeName</i> <b>vecload</b> <i>vector</i> <i>key</i> ?<i>tagnode</i>?</dt> 
<dd>Loads key field from a vector. With no <i>tagnode</i>, loads every node from the 1-1 corresponding vector index. With <i>tag</i> loads nodes from consequetive vector elements.</dd> 
<dt><i>treeName</i> <b>with</b> <i>variable</i> ?<i>switch</i>? <i>tagnode script</i></dt> 
<dd>For each node in <i>tagnode</i>, evaluate the <i>script</i> after assigning key values to elements of the array <i>variable</i>. The <b>-keys</b> limits which keys may be assigned. If <i>script</i> completes normally, and any of the key values change in the <i>variable</i>, then the updates are reflected back into the key values (unless <b>-noupdate</b> is used). Unsetting a variable key will cause that change to be ignored. New elements added to the array variable are ignored. <p>Doing a <b>return</b>, <b>break</b>, or <b>continue</b> inside <i>script</i> will still cause updates to copy back, but processing will stop and (unless <b>-break</b> is used) the return code will become the return code to the caller. This means that a <b>break</b>, <b>continue</b>, and <b>return</b> will propagate up through multiple nested <b>with</b> statements to the to an enclosing <b>foreach</b>, <b>while</b>, etc. But <b>-break</b> can be used to change this, making <b>with</b> behave more like a <b>foreach</b> loop.</p> <p>If <b>-keys</b> is not used, the list of key names will be stored in <i>variable(*)</i> and the node id stored in <i>variable(#)</i> (which could then be overwritten by a key of that name). By default, the array is not cleaned up before or after each execution. However, if <b>-unset</b> is used, the array is unset at the start of each iteration, and <b>-init</b> can be used to specify a default value. Also, long running queries can speed up by initializing variables prior to the call to <b>with</b>.</p> <p>If the <i>variable</i> name string is zero length, an simple variables are used instead of an array, and * and # do not get set. Note, when not using -keys, arbitrary local variables can get overwritten.</p> <p>If <b>-array</b> is used, <b>with</b> operates on the keys of an tree array/dict instead of the keys of the node.</p> <p>Upon normal completion, the number of times <i>script</i> was evaluated is returned.</p> <p>The valid switches are listed below:</p> </dd>
</dl> <dl> 
<dt><b>-array</b> <i>key</i></dt> 
<dd>Specifies a single key that is to be treated as an array-dict. The fields of the array for that one key are then used (instead of keys from the whole node). This changes the meaning of <b>-keys</b> and <b>-glob</b> to be the keys of the array rather than the keys of the node. Nodes missing the given array key will be skipped. If a key value can not be converted to an array, an error will occur.</dd> 
<dt><b>-break</b></dt> 
<dd>Treat <b>break</b> and <b>continue</b> like <b>foreach</b> does rather than just passing them up to the enclosing script body.</dd> 
<dt><b>-init</b><i> value</i></dt> 
<dd>Variables specified by <b>-keys</b> are to be initialized to <i>value</i> for each node where key is missing.</dd> 
<dt><b>-keys</b> <i>keylist</i></dt> 
<dd>Copy only the named keys and does not set (*).</dd> 
<dt><b>-glob</b> <i>pattern</i></dt> 
<dd>Pattern to limit matching keys. Can not be used with <b>-keys</b>.</dd> 
<dt><b>-noupdate</b></dt> 
<dd>Ignore changes to array variables. This do not copy changed variables back into tree nodes.</dd> 
<dt><b>-unset</b></dt> 
<dd>Unset the array variable at the begin of each evaluation.</dd>
</dl> <h2>DICT-ARRAYS</h2>
<p>Round braces can be used to access sub-values of a key value. In effect, this means each key value can be an array (or dict), eg.</p>
 <pre>
 set t [tree create]
 set n [$t insert 0 -data {a 1   b 2   c &quot;x 9 y 8 z 7&quot;}]
 $t get $n;          #  a 1 b 2 c {x 9 y 8 z 7}
 $t get $n c;        #  x 9 y 8 z 7
 $t get $n c(y);     # 8
 $t update $n c(y) 8.6
 $t get $n c;        # x 9 y 8.6 z 7
 $t unset $n c(y)
 $t get $n c;        # x 9 z 7
 $t set $n d 10
 $t incr $n d</pre> 
<p>If a key value is a dict object tree will make use of it. If not, on access it converts the value to a pure <b>array</b> hash object. The following example shows the type in a comment after each operation.</p>
 <pre>
 set t [tree create]
 $t insert 0 -label A;
 $t set   0-&gt;A  X [dict create a 1 b 2 c 3];   # dict
 array set q { x 1 y 2 };
 $t set   0-&gt;A  Y [array get q];               # dict
 $t set   0-&gt;A  Z {m 0 n 1};                   # string
 $t incr  0-&gt;A  Z(m);                          # array
 dict size [$t get 0-&gt;A Z];                    # dict</pre> 
<p>One advantage of using a dict is that it preserves order. See <b>dictset</b>.</p> <h2>TAG OPERATIONS</h2>
<p>Tags are a general means of selecting and marking nodes in the tree. A tag is just a string of characters, and it may take any form except that of an integer. The same tag may be associated with many different nodes.</p>
<p>Most tree operations use tags. And several operations let you operate on multiple nodes at once. For example, you can use the <b>set</b> operation with the tag <b>all</b> to set a data field in for all nodes in the tree.</p>
<p>Tags are invoked by the <b>tag</b> operation. The general form is</p> <pre><i>treeName</i> <b>tag</b> <i>operation</i> ?<i>arg</i>?...</pre> <p>Both <i>operation</i> and its arguments determine the exact behavior of the command. The operations available for tags are listed below.</p>
<dl> 
<dt><i>treeName</i> <b>tag add</b> <i>string</i> ?<i>node</i>?...</dt> 
<dd>Adds the tag <i>string</i> to zero or more nodes. If no nodes are given, just creates the tag. A count of the number of nodes tagged is returned.</dd> 
<dt><i>treeName</i> <b>tag delete</b> <i>string</i> <i>node</i>...</dt> 
<dd>Remove the tag <i>string</i> from one or more nodes. A count of the number of nodes visited is returned. Calling <b>tag delete</b> with a builtin tag is ignore.</dd> 
<dt><i>treeName</i> <b>tag dump</b> <i>tagnode</i> ?<i>switches</i>?</dt> 
<dd>Dump the nodes specified by the tag <i>tagnode</i>. <p>The valid <i>switches</i> are listed below.</p> </dd>
</dl> <dl> 
<dt><b>-keys </b><i>list</i></dt> 
<dd>A list of patterns of matching keys to be dumped.</dd> 
<dt><b>-skipkeys </b><i>list</i></dt> 
<dd>A list of patterns of matching keys not to be dumped.</dd> 
<dt><b>-tag </b><i>pattern</i></dt> 
<dd>A pattern match for tags to include in a node dump.</dd> 
<dt><b>-skiptag </b><i>pattern</i></dt> 
<dd>A pattern match for tags to not include in a node dump.</dd> 
<dt><b>-notags</b></dt> 
<dd>Do not dump the tags.</dd> 
<dt><b>-nopath</b></dt> 
<dd>To save space, do not dump the full path for each node. Instead output periods for all but the last path element. Full paths are used only for partial restores.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>tag exists</b> <i>string</i> ?<i>id</i>?</dt> 
<dd>If an <i>id</i> is given, return 1 (or 0) if node has (or hasn't) the tag. Otherwise, returns 1 if at least one nodes has tag <i>string</i>.</dd> 
<dt><i>treeName</i> <b>tag forget</b> <i>string</i> ?<i>string</i> ...?</dt> 
<dd>Removes the tag definition for one or more of <i>string</i>. It's not an error if the tag <i>string</i> does not exist.</dd> 
<dt><i>treeName</i> <b>tag lookups</b> ?<i>pattern</i>?</dt> 
<dd>Dump a lookup table (dictionary) of nodes-to-tags, or tags-to-nodes if <i>pattern</i> is given. With no arguments, returns a pair list of nodes/tags, for nodes that have tags. With an argument, returns a pair list of tags/nodes. <b>lookups</b> provides efficient bulk processing when dealing with large numbers of nodes and/or tags.</dd> 
<dt><i>treeName</i> <b>tag names</b> ?<b>-glob</b>? ?<b>-regexp</b>? ?<b>-nocase</b>? ?<i>node</i>? ?<i>node ...</i>?</dt> 
<dd>Returns a list of tags used by the tree. If no <i>node</i> argument is given, returns a list of all known tags. Otherwise, returns the union of the tags used by all given <i>node</i> numbers. Patterns can be used via <b>-glob</b> or <b>-regexp</b>. If <b>-nocase</b> is used, the pattern is expected to be all lower case.</dd> 
<dt><i>treeName</i> <b>tag nodes</b> <i>string</i> ?<i>string ...</i>?</dt> 
<dd>Returns a list of any nodes that have any of given <i>string</i> tag. If no node is tagged with any of the <i>string</i>, then an empty string is returned.</dd>
</dl> <h2>TRACE OPERATIONS</h2>
<p>Data fields can be traced much like tracing Tcl variables. Data traces cause a Tcl command to be executed whenever data fields are created, read, written, or unset. A trace can apply to one or more nodes. You can trace a specific node by using its id, or a group of nodes by a their tag. Note: operations on arrays trigger on the whole key value, not the individual array element.</p>
<p>The tree's <b>get</b>, <b>set</b>, and <b>unset</b> operations can trigger various traces. The <b>get</b> operation can cause a <i>read</i> trace to fire. The <b>set</b> operation causes a <i>write</i> trace to fire. And if the data field is written for the first time, you will also get a <i>create</i> trace. The <b>unset</b> operation triggers <i>unset</i> traces.</p>
<p>Data traces are invoked by the <b>trace</b> operation. The general form is</p> <pre><i>treeName</i> <b>trace</b> <i>operation</i> ?<i>arg</i>?...</pre> <p>Both <i>operation</i> and its arguments determine the exact behavior of the command. The operations available for traces are listed below.</p>
<dl> 
<dt><i>treeName</i> <b>trace create</b> <i>node</i> <i>key</i> <i>ops</i> <i>command</i> ?-bgerror?</dt> 
<dd>Create a trace on data fields (or tags for tag traces) given by the pattern in <i>key</i>. The <i>node</i> argument can be a nodeid, or a tag to refer to multiple nodes eg. <i>all</i>. The return value is an identifier that can be used with &quot;<b>trace info</b>&quot; or &quot;<b>trace delete</b>&quot;. Traces are temporarily disabled while executing <i>command</i> within the trace. <p><i>Command</i> is a command prefix, to which four arguments are appended before invocation: <i>treeName</i>, <i>nodeid</i>, <i>key</i> and, <i>ops</i>. If an error occurs in <i>command</i> (and <i>-bgerror</i> was not used) the invoking operation will also abort.</p> <p><i>Ops</i> indicates which operations are of interest. It consists of one or more of the following letters:</p> </dd>
</dl> <dl> 
<dt><b>r</b></dt> 
<dd>Invoke <i>command</i> whenever <i>key</i> is read.</dd> 
<dt><b>w</b></dt> 
<dd>Invoke <i>command</i> whenever <i>key</i> is written.</dd> 
<dt><b>c</b></dt> 
<dd>Invoke <i>command</i> whenever <i>key</i> is created.</dd> 
<dt><b>u</b></dt> 
<dd>Invoke <i>command</i> whenever <i>key</i> is unset, typically with the <b>unset</b> command. to that.</dd> 
<dt><b>e</b></dt> 
<dd>Invoke <i>command</i> whenever <b>exists</b> is used on an non-existant key. This can be used to populate node key data on demand.</dd> 
<dt><b>t</b></dt> 
<dd>Invoke <i>command</i> whenever tag <i>key</i> is added to a node.</dd> 
<dt><b>m</b></dt> 
<dd>Invoke <i>command</i> when tag <i>key</i> gets added to more than one node. This trace can be used to enforce tags that should be on at most one node. It can avoid later errors with tags used in <b>get</b> or other commands not accepting non-unique tags.</dd> 
<dt><b>d</b></dt> 
<dd>Invoke <i>command</i> whenever tag <i>key</i> is <i>deleted</i> from a node using either <b>tag delete</b> or <b>tag forget</b>. Node deletion will not trigger this trace.  </dd>
</dl> <dl> 
<dt><i>treeName</i> <b>trace delete</b> <i>traceId</i>...</dt> 
<dd>Deletes one of more traces. <i>TraceId</i> is the trace identifier returned by the <b>trace create</b> operation.</dd> 
<dt><i>treeName</i> <b>trace info</b> <i>traceId</i></dt> 
<dd>Returns information about the trace <i>traceId</i>. <i>TraceId</i> is a trace identifier previously returned by the <b>trace create</b> operation. It's the same information specified for the <b>trace create</b> operation. It consists of the node id or tag, data field key, a string of letters indicating the operations that are traced (it's in the same form as <i>ops</i>) and, the command prefix.</dd> 
<dt><i>treeName</i> <b>trace names</b></dt> 
<dd>Returns a list of identifers for all the current traces.</dd>
</dl> <h2>NOTIFY OPERATIONS</h2>
<p>The purpose of <b>notify</b> is to get control when structural operations occur on a tree. This is used internally by <b>treeview</b> or example when a tree object is shared. A client may create nodes, sort a tree, move a node, etc. Notifier can cause such operations to generate events, resulting in Tcl commands being executed.</p>
<p>The general form of <b>notify</b> is:</p>

<p><i>treeName</i> <b>notify</b> <i>operation</i> ?<i>arg</i>?...</p>
<p>The available <i>operation</i> are as follows:</p>
<dl> 
<dt><i>treeName</i> <b>notify create</b> ?<i>switches</i>? <i>command</i> ?<i>args</i>?...</dt> 
<dd>Creates a notifier for the tree. A notify identifier in the form &quot;<b>notify0</b>&quot;, &quot;<b>notify1</b>&quot;, etc. is returned. <p><i>Command</i> and <i>args</i> are saved and invoked whenever the tree structure is changed (controlled by <i>switches</i>). Two arguments are appended to <i>command</i> and <i>args</i> before it's invoked: the id of the node and a string representing the type of event that occured. If an error is returned by <i>command</i> the invoking operation returns an error (when not using <i>-whenidle</i>). One or more of the following switches are used to indicate the events that are of interest:</p> </dd>
</dl> <dl> 
<dt><b>-bgerror</b></dt> 
<dd>Generate a background error if an error occurs.</dd> 
<dt><b>-create</b></dt> 
<dd>Invoke <i>command</i> whenever a new node is added. This is called after the creation. Returning an error will delete the node.</dd> 
<dt><b>-delete</b></dt> 
<dd>Invoke <i>command</i> whenever a node has been deleted. This is called before the delete starts to allow aborting it with an error. Deletes resulting from failed inserts are ignored.</dd> 
<dt><b>-disabletrace</b></dt> 
<dd>Disable traces from firing during a notify event.</dd> 
<dt><b>-get</b></dt> 
<dd>Invoke <i>command</i> whenever a node with no keys is accessed (via <b>get</b> or <b>with</b>). If a node has at least one key, this will not trigger. The invocation occurs before the read, meaning it can be used to implement demand loading of data keys into empty nodes (eg. loading database row data on read).</dd> 
<dt><b>-insert</b></dt> 
<dd>Invoke <i>command</i> when an <b>insert</b> completes. This differs from <b>-create</b> in that the call occurs after the label, tags and data are added (but before <b>-fixed</b> gets set). This trace applies to the subcommands <b>create</b>, <b>copy</b>, <b>restore</b>, <b>sqlload</b>, and <b>insert</b> (both tree and treeview). It is useful for verifying key-data, tags and labels. Returning an error will delete the node and cause the originating command to generate an error.</dd> 
<dt><b>-move</b></dt> 
<dd>Invoke <i>command</i> at the start of a node move.</dd> 
<dt><b>-movepost</b></dt> 
<dd>Invoke <i>command</i> after a node has been moved.</dd> 
<dt><b>-sort</b></dt> 
<dd>Invoke <i>command</i> whenever the tree has been sorted and reordered.</dd> 
<dt><b>-relabel</b></dt> 
<dd>Invoke <i>command</i> at the start of a node relabel.</dd> 
<dt><b>-relabelpost</b></dt> 
<dd>Invoke <i>command</i> after a node has been relabeled.</dd> 
<dt><b>-allevents</b></dt> 
<dd>Invoke <i>command</i> whenever any of the above events occur.</dd> 
<dt><b>-whenidle</b></dt> 
<dd>When an event occurs don't invoke <i>command</i> immediately, but queue it to be run the next time the event loop is entered and there are no events to process. If subsequent events occur before the event loop is entered, <i>command</i> will still be invoked only once.</dd>
</dl> <dl> 
<dt><i>treeName</i> <b>notify delete</b> <i>notifyId</i></dt> 
<dd>Deletes one or more notifiers from the tree. <i>NotifyId</i> is the notifier identifier returned by the <b>notify create</b> operation.</dd> 
<dt><i>treeName</i> <b>notify info</b> <i>notifyId</i></dt> 
<dd>Returns information about the notify event <i>notifyId</i>. <i>NotifyId</i> is a notify identifier previously returned by the <b>notify create</b> operation. It's the same information specified for the <b>notify create</b> operation. It consists of the notify id, a sublist of event flags (it's in the same form as <i>flags</i>) and, the command prefix.</dd> 
<dt><i>treeName</i> <b>notify names</b></dt> 
<dd>Returns a list of identifers for all the current notifiers.  </dd>
</dl> <h2>TABLE EXAMPLE</h2>
<p>The following is a simple example.</p>
 <pre>
 variable Users {
     tom  { Name &quot;Tom Brown&quot;  Sex M Age 19  Class {4 5} Rate {A 1 B 2}}
     mary { Name &quot;Mary Brown&quot; Sex F Age 16  Class {5}   Rate {A 2}}
     sam  { Name &quot;Sam Spade&quot;  Sex M Age 19  Class {3 4} Rate {B 3}}
 }
 set t [tree create]
 foreach {i d} $Users {
    # Use name in -tags so we don't have to do &quot;0-&gt;mary&quot; etc.
    $t insert 0 -tags $i -data $d -label $i
 }
 
 $t update   tom       Sex F   Name &quot;Tomi Brown&quot;
 $t append   sam       Name &quot; Jr&quot;
 $t lappend  sam       Class 5
 $t incr     mary      Age
 $t update   tom       Rate(A) 2
 $t incr     0-&gt;mary   Age
 
 # Set a trace.
 proc ::Aupd {t id key op} { tclLog &quot;AA: $t $id $key $op&quot; }
 $t trace create all Age w ::Aupd
 $t incr     mary Age
 
 # Display it.
 pack [treeview .t -tree $t] -fill both -expand y
 eval .t column insert end [$t keys all]</pre>  <h2>TREE EXAMPLE</h2>
<p>The following is a nested tree example with updates.</p>
 <pre>
 variable Info {
   system {
      sol  { OS Linux Version 3.4 }
      bing { OS Win Version 7 }
      gui  { OS Mac Version 8 }
   }
   network {
      intra { Address 192.168.1  Netmask 255.255.255.0 }
      dmz   { Address 192.168.10 Netmask 255.255.255.0 }
      wan   { Address 0.0.0.0 Netmask 0.0.0.0 Class {A 1 B 4}}
   }
   admins {
      sully { Name &quot;Sully Van Damme&quot; Level 3 }
      maverick { Name &quot;Maverick Gump&quot; Level 1 }
   }
 }
  
 set s [tree create]
 foreach {n vals} $Info {
   set ind [$s insert 0 -label $n]
   foreach {i d} $vals {
      $s insert $ind -label $i -data $d
   }
 }
  
 set old [$s get  0-&gt;system-&gt;bing]
 $s update   0-&gt;system-&gt;bing   OS Linux Version 3.4
 $s update   0-&gt;network-&gt;dmz   Address 192.168.11
 $s update   0-&gt;network-&gt;wan   Class(A) 2
 eval $s set 0-&gt;system-&gt;bing   $old
 $s insert   0-&gt;admins -label linus -data { Name &quot;Linus Torvalds&quot; Level 9 }
 
 
 pack [treeview .s -tree $s -width 600] -fill both -expand y
 eval .s column insert end [$s keys all]</pre>  <h2>SQLLOAD EXAMPLE</h2>
<p>Here is an example using <b>sqlload</b> on table <i>cust</i> from a database file, and displaying it in a treeview:</p> <pre>
  set t [tree create]
  $t sqlload mydb.dat &quot;select rowid,* from cust&quot;
  pack [treeview .t -tree $t -width 500] -fill both -expand y
  eval .t column insert end [lsort [$t keys all]]</pre> <p>Although there is no corresponding <b>sqldump</b> command, scripting it is easy. Following is one approach.</p> <pre>
  proc sqldump {t db table {ids {}}} {
      # Dump nodes from tree t into table in open sqlite database db.
      if {$ids == {}} { set ids [$t children root] }
      set keys [$t keys $ids]
      catch { $db eval &quot;CREATE TABLE $table ( [join $keys ,] )&quot; }
      $t with s $ids {
          set nams {}
          set vals {}
          foreach nam $s(*) {
              lappend vals $s($nam)
              lappend nams $nam
          }
          set vals [join $vals ,]
          set nams [join $nams ,]
          set q [format {INSERT INTO %s (%s) VALUES (%s)} $table $nams $vals]
          $db eval $q
      }
  }
  sqlite3 [set db dbhandle] mydb.dat
  sqldump $t $db cust2</pre>  <h2>TREE KEY STRING STORAGE</h2>
<p>Key name strings are stored by default in a global hash table. However, sometimes this can be undesirable (eg. with threading), and so the behavior may be changed (at tree create time only). To enable per-interp storage of keys, set <b>blt::treeKeysLocal</b> to 1 before tree creation. To enable per-tree storage of keys, set <b>blt::treeKeysLocal</b> to 2 before tree creation. The above is unavailable in safe interps.</p> <h2>C LANGUAGE API</h2>
<p>Blt_TreeApply, Blt_TreeApplyBFS, Blt_TreeApplyDFS, Blt_TreeChangeRoot, Blt_TreeCreate, Blt_TreeCreateEventHandler, Blt_TreeCreateNode, Blt_TreeCreateTrace, Blt_TreeDeleteEventHandler, Blt_TreeDeleteNode, Blt_TreeDeleteTrace, Blt_TreeExists, Blt_TreeFindChild, Blt_TreeFirstChild, Blt_TreeFirstKey, Blt_TreeGetNode, Blt_TreeGetToken, Blt_TreeGetValue, Blt_TreeIsAncestor, Blt_TreeIsBefore, Blt_TreeIsLeaf, Blt_TreeLastChild, Blt_TreeMoveNode, Blt_TreeName, Blt_TreeNextKey, Blt_TreeNextNode, Blt_TreeNextSibling, Blt_TreeNodeDegree, Blt_TreeNodeDepth, Blt_TreeNodeId, Blt_TreeNodeLabel, Blt_TreeNodeParent, Blt_TreePrevNode, Blt_TreePrevSibling, Blt_TreeRelabelNode, Blt_TreeReleaseToken, Blt_TreeRootNode, Blt_TreeSetValue, Blt_TreeSize, Blt_TreeSortNode, and Blt_TreeUnsetValue.</p> <h2>KEYWORDS</h2>
<p>tree, treeview, widget</p>
