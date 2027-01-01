---
title: "treeql(3)"
name: "treeql"
section: "3"
letter: "t"
url: "/docs/linux/man/3-treeql/"
description: "treeql – Query tree objects"
---

<p>treeql – Query tree objects</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit</p><p>package require struct::list</p><p>package require struct::set</p><p>package require treeql ?1.3.2?</p><p>treeql objectname -tree tree ?-query query? ?-nodes nodes? ?args...?</p><p>qo query args...</p><p>qo result</p><p>qo discard</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides objects which can be used to query and transform tree objects following the API of tree objects created by the package <b>struct::tree</b>.</p>
<p>The tree query and manipulation language used here, TreeQL, is inspired by Cost (See section <b>References</b> for more information).</p>
<p><b>treeql</b>, the package, is a fairly thin query facility over tree-structured data types. It implements an ordered set of nodes (really a list) which are generated and filtered through the application of TreeQL operators to each node in turn.</p> <h2>API</h2> <h3>TREEQL CLASS API</h3>
<p>The command <b>treeql</b> is a <b>snit</b>::type which implements the Treeql Query Language. This means that it follows the API for class commands as specified by the package <b>snit</b>. Its general syntax is</p>
<dl> 
<dt><b>treeql</b> <i>objectname</i> <b>-tree</b> <i>tree</i> ?<b>-query</b> <i>query</i>? ?<b>-nodes</b> <i>nodes</i>? ?<i>args</i>...?</dt> 
<dd>The command creates a new tree query object and returns the fully qualified name of the object command as its result. The API the returned command is following is described in the section <b>TreeQL OBJECT API</b> <p>Each query object is associated with a single <i>tree</i> object. This is the object all queries will be run against.</p> <p>If the option <b>-nodes</b> was specified then its argument is treated as a list of nodes. This list is used to initialize the node set. It defaults to the empty list.</p> <p>If the option <b>-query</b> was specified then its argument will be interpreted as an object, the <i>parent query</i> of this query. It defaults to the object itself. All queries will be interpreted in the environment of this object.</p> <p>Any arguments coming after the options are treated as a query and run immediately, after the <i>node set</i> has been initialized. This uses the same syntax for the query as the method <b>query</b>.</p> <p>The operations of the TreeQL available for this are explained in the section about <b>The Tree Query Language</b>. This section also explains the term <i>node set</i> used above.</p> </dd>
</dl> <h3>TREEQL OBJECT API</h3>
<p>As <b>treeql</b> has been implemented in <b>snit</b> all the standard methods of <b>snit</b>-based classes are available to the user and therefore not listed here. Please read the documentation for <b>snit</b> for what they are and what functionality they provide</p>
<p>The methods provided by the package <b>treeql</b> itself are listed and explained below.</p>
<dl> 
<dt><i>qo</i> <b>query</b> <i>args</i>...</dt> 
<dd>This method interprets its arguments as a series of TreeQL operators and interpretes them from the left to right (i.e. first to last). Note that the first operator uses the <i>node set</i> currently known to the object to perform its actions. In other words, the <i>node set</i> is <i>not</i> cleared, or modified in other ways, before the query is run. This allows the user to run several queries one after the other and have each use the results of the last. Any initialization has to be done by any query itself, using TreeQL operators. The result of the method is the <i>node set</i> after the last operator of the query has been executed. <p><i>Note</i> that uncaught errors will leave the <i>node set</i> of the object in an intermediate state, per the TreeQL operators which were executed successfully before the error occurred.</p> <p>The above means in detail that:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The first argument is interpreted as the name of a query operator, the number of arguments required by that operator is then determined, and taken from the immediately following arguments. <p>Because of this operators cannot have optional arguments, all arguments have to be present as defined. Failure to do this will, at least, confuse the query interpreter, but more likely cause errors.</p> </dd> 
<dt>[2]</dt> 
<dd>The operator is applied to the current node set, yielding a new node set, and/or manipulating the tree object the query object is connected to.</dd> 
<dt>[3]</dt> 
<dd>The arguments used (i.e. operator name and arguments) are removed from the list of method arguments, and then the whole process is repeated from step [1], until the list of arguments is empty or an error occurred.</dd>
</dl>  <pre>    # q is the query object.
    q query root children get data
    # The above query
    # - Resets the node set to the root node - root
    # - Adds the children of root to the set - children
    # - Replaces the node set with the       - get data
    #   values for the attribute 'data',
    #   for all nodes in the set which
    #   have such an attribute.
    # - And returns this information.
    # Below we can see the same query, but rewritten
    # to show the structure as it is seen by the query
    # interpreter.
    q query \
	    root \
	    children \
	    get data
</pre> <p>The operators of the TreeQL language available for this are explained in the section about <b>The Tree Query Language</b>. This section also explains the term <i>node set</i> used above.</p>
<dl> 
<dt><i>qo</i> <b>result</b></dt> 
<dd>This method returns a list containing the current node set.</dd> 
<dt><i>qo</i> <b>discard</b></dt> 
<dd>This method returns the current node set (like method <b>result</b>), but also destroys the query object (<i>qo</i>). This is useful when constructing and using sub-queries (%AUTO% objects immediately destroyed after use).</dd>
</dl> <h2>THE TREE QUERY LANGUAGE</h2>
<p>This and the following sections specify the Tree Query Language used by the query objects of this package in detail.</p>
<p>First we explain the general concepts underneath the language which are required to comprehend it. This is followed by the specifications for all the available query operators. They fall into eight categories, and each category has its own section.</p>
<dl> 
<dt>[1]</dt> 
<dd><b>TreeQL Concepts</b></dd> 
<dt>[2]</dt> 
<dd><b>Structural generators</b></dd> 
<dt>[3]</dt> 
<dd><b>Attribute Filters</b></dd> 
<dt>[4]</dt> 
<dd><b>Attribute Mutators</b></dd> 
<dt>[5]</dt> 
<dd><b>Attribute String Accessors</b></dd> 
<dt>[6]</dt> 
<dd><b>Sub-queries</b></dd> 
<dt>[7]</dt> 
<dd><b>Node Set Operators</b></dd> 
<dt>[8]</dt> 
<dd><b>Node Set Iterators</b></dd> 
<dt>[9]</dt> 
<dd><b>Typed node support</b></dd>
</dl> <h3>TREEQL CONCEPTS</h3>
<p>The main concept which has to be understood is that of the <i>node set</i>. Each query object maintains exactly one such <i>node set</i>, and essentially all operators use it and input argument and for their result. This structure simply contains the handles of all nodes which are currently of interest to the query object. To name it a <i>set</i> is a bit of a misnomer, because</p>
<dl> 
<dt>[1]</dt> 
<dd>A node (handle) can occur in the structure more than once, and</dd> 
<dt>[2]</dt> 
<dd>the order of nodes in the structure is important as well. Whenever an operator processes all nodes in the node set it will do so in the order they occur in the structure.</dd>
</dl>
<p>Regarding the possible multiple occurrence of a node, consider a node set containing two nodes A and B, both having node P as their immediate parent. Application of the TreeQL operator &quot;parent&quot; will then add P to the new node set twice, once per node it was parent of. I.e. the new node set will then be {P P}.</p> <h3>STRUCTURAL GENERATORS</h3>
<p>All tree-structural operators locate nodes in the tree based on a structural relation ship to the nodes currently in the set and then replace the current node set with the set of nodes found Nodes which fulfill such a relationship multiple times are added to the result as often as they fulfill the relationship.</p>
<p>It is important to note that the found nodes are collected in a separate storage area while processing the node set, and are added to (or replacing) the current node set only after the current node set has been processed completely. In other words, the new nodes are <i>not</i> processed by the operator as well and do not affect the iteration.</p>
<p>When describing an operator the variable <b>N</b> will be used to refer to any node in the node set.</p>
<dl> 
<dt><b>ancestors</b></dt> 
<dd>Replaces the current node set with the ancestors for all nodes <b>N</b> in the node set, should <b>N</b> have a parent. In other words, nodes without a parent do not contribute to the new node set. In other words, uses all nodes on the path from node <b>N</b> to root, in this order (root last), for all nodes <b>N</b> in the node set. This includes the root, but not the node itself.</dd> 
<dt><b>rootpath</b></dt> 
<dd>Replaces the current node set with the ancestors for all nodes <b>N</b> in the node set, should <b>N</b> have a parent. In other words, nodes without a parent do not contribute to the new node set. In contrast to the operator <b>ancestors</b> the nodes are added in reverse order however, i.e. the root node first.</dd> 
<dt><b>parent</b></dt> 
<dd>Replaces the current node set with the parent of node <b>N</b>, for all nodes <b>N</b> in the node set, should <b>N</b> have a parent. In other words, nodes without a parent do not contribute to the new node set.</dd> 
<dt><b>children</b></dt> 
<dd>Replaces the current node set with the immediate children of node <b>N</b>, for all nodes <b>N</b> in the node set, should <b>N</b> have children. In other words, nodes without children do not contribute to the new node set.</dd> 
<dt><b>left</b></dt> 
<dd>Replaces the current node set with the previous/left sibling for all nodes <b>N</b> in the node set, should <b>N</b> have siblings to the left. In other words, nodes without left siblings do not contribute to the new node set.</dd> 
<dt><b>right</b></dt> 
<dd>Replaces the current node set with the next/right sibling for all nodes <b>N</b> in the node set, should <b>N</b> have siblings to the right. In other words, nodes without right siblings do not contribute to the new node set.</dd> 
<dt><b>prev</b></dt> 
<dd>Replaces the current node set with all previous/left siblings of node <b>N</b>, for all nodes <b>N</b> in the node set, should <b>N</b> have siblings to the left. In other words, nodes without left siblings are ignored. The left sibling adjacent to the node is added first, and the leftmost sibling last (reverse tree order).</dd> 
<dt><b>esib</b></dt> 
<dd>Replaces the current node set with all previous/left siblings of node <b>N</b>, for all nodes <b>N</b> in the node set, should <b>N</b> have siblings to the left. In other words, nodes without left siblings are ignored. The leftmost sibling is added first, and the left sibling adjacent to the node last (tree order). <p>The method name is a shorthand for <i>Earlier SIBling</i>.</p> </dd> 
<dt><b>next</b></dt> 
<dd>Replaces the current node set with all next/right siblings of node <b>N</b>, for all nodes <b>N</b> in the node set, should <b>N</b> have siblings to the right. In other words, nodes without right siblings do not contribute to the new node set. The right sibling adjacent to the node is added first, and the rightmost sibling last (tree order).</dd> 
<dt><b>root</b></dt> 
<dd>Replaces the current node set with a node set containing a single node, the root of the tree.</dd> 
<dt><b>tree</b></dt> 
<dd>Replaces the current node set with a node set containing all nodes found in the tree. The nodes are added in pre-order (parent first, then children, the latter from left to right, first to last).</dd> 
<dt><b>descendants</b></dt> 
<dd>Replaces the current node set with the nodes in all subtrees rooted at node <b>N</b>, for all nodes <b>N</b> in the node set, should <b>N</b> have children. In other words, nodes without children do not contribute to the new node set. <p>This is like the operator <b>children</b>, but covers the children of children as well, i.e. all the <i>proper descendants</i>. &quot;Rooted at <b>N</b>&quot; means that <b>N</b> itself is not added to the new set, which is also implied by <i>proper descendants</i>.</p> </dd> 
<dt><b>subtree</b></dt> 
<dd>Like operator <b>descendants</b>, but includes the node <b>N</b>. In other words: <p>Replaces the current node set with the nodes of the subtree of node <b>N</b>, for all nodes <b>N</b> in the node set, should <b>N</b> have children. In other words, nodes without children do not contribute to the new node set. I.e this is like the operator <b>children</b>, but covers the children of children, etc. as well. &quot;Of <b>N</b>&quot; means that <b>N</b> itself is added to the new set.</p> </dd> 
<dt><b>forward</b></dt> 
<dd>Replaces the current node set with the nodes in the subtrees rooted at the right siblings of node <b>N</b>, for all nodes <b>N</b> in the node set, should <b>N</b> have right siblings, and they children. In other words, nodes without right siblings, and them without children are ignored. <p>This is equivalent to the operator sequence</p> </dd>
</dl> <pre>next descendants</pre> <dl> 
<dt><b>later</b></dt> 
<dd>This is an alias for the operator <b>forward</b>.</dd> 
<dt><b>backward</b></dt> 
<dd>Replaces the current node set with the nodes in the flattened previous subtrees, in reverse tree order. <p>This is nearly equivalent to the operator sequence</p> </dd>
</dl> <pre>prev descendants</pre> <dl> 
 
<dd>The only difference is that this uses the nodes in reverse order.</dd>
</dl>
<dl> 
<dt><b>earlier</b></dt> 
<dd>Replaces the current node set with the nodes in the flattened previous subtrees, in tree order. <p>This is equivalent to the operator sequence</p> </dd>
</dl> <pre>prev subtree</pre> <h3>ATTRIBUTE FILTERS</h3>
<p>These operators filter the node set by reference to attributes of nodes and their properties. Filter means that all nodes not fulfilling the criteria are removed from the node set. In other words, the node set is replaced by the set of nodes fulfilling the filter criteria.</p>
<dl> 
<dt><b>hasatt</b> <i>attr</i></dt> 
<dd>Reduces the node set to nodes which have an attribute named <i>attr</i>.</dd> 
<dt><b>withatt</b> <i>attr</i> <i>value</i></dt> 
<dd>Reduces the node set to nodes which have an attribute named <i>attr</i>, and where the value of that attribute is equal to <i>value</i> (The &quot;==&quot; operator is <b>string equal -nocase</b>).</dd> 
<dt><b>withatt!</b> <i>attr</i> <i>val</i></dt> 
<dd>This is the same as <b>withatt</b>, but all nodes in the node set have to have the attribute, and the &quot;==&quot; operator is <b>string equal</b>, i.e. no <b>-nocase</b>. The operator will fail with an error if they don't have the attribute.</dd> 
<dt><b>attof</b> <i>attr</i> <i>vals</i></dt> 
<dd>Reduces the node set to nodes which which have an attribute named <i>attr</i> and where the value of that attribute is contained in the list <i>vals</i> of legal values. The contained-in operator used here does glob matching (using the attribute value as pattern) and ignores the case of the attribute value, <i>but not</i> for the elements of <i>vals</i>.</dd> 
<dt><b>attmatch</b> <i>attr</i> <i>match</i></dt> 
<dd>Same as <b>withatt</b>, but <b>string match</b> is used as the &quot;==&quot; operator, and <i>match</i> is the pattern checked for. <p><i>Note</i> that <i>match</i> is a interpreted as a partial argument <i>list</i> for <b>string match</b>. This means that it is interpreted as a list containing the pattern, and the pattern element can be preceded by options understand by <b>string match</b>, like <b>-nocase</b>. This is especially important should the pattern contain spaces. It has to be wrapped into a list for correct interpretation by this operator</p> </dd>
</dl> <h3>ATTRIBUTE MUTATORS</h3>
<p>These operators change node attributes within the underlying tree. In other words, all these operators have <i>side effects</i>.</p>
<dl> 
<dt><b>set</b> <i>attr</i> <i>val</i></dt> 
<dd>Sets the attribute <i>attr</i> to the value <i>val</i>, for all nodes <b>N</b> in the node set. The operator will fail if a node does not have an attribute named <i>attr</i>. The tree will be left in a partially modified state.</dd> 
<dt><b>unset</b> <i>attr</i></dt> 
<dd>Unsets the attribute <i>attr</i>, for all nodes <b>N</b> in the node set. The operator will fail if a node does not have an attribute named <i>attr</i>. The tree will be left in a partially modified state.</dd>
</dl> <h3>ATTRIBUTE STRING ACCESSORS</h3>
<p>These operators retrieve the values of node attributes from the underlying tree. The collected results are stored in the node set, but are not actually nodes.</p>
<p>In other words, they redefine the semantics of the node set stored by the query object to contain non-node data after their completion.</p>
<p>The query interpreter will terminate after it has finished processing one of these operators, silently discarding any later query elements. It also means that our talk about maintenance of a node set is not quite true. It is a node set while the interpreter is processing commands, but can be left as an attribute value set at the end of query processing.</p>
<dl> 
<dt><b>string</b> <i>op</i> <i>attr</i></dt> 
<dd>Applies the string operator <i>op</i> to the attribute named <i>attr</i>, for all nodes <b>N</b> in the node set, collects the results of that application and places them into the node set. <p>The operator will fail if a node does not have an attribute named <i>attr</i>.</p> <p>The argument <i>op</i> is interpreted as partial argument list for the builtin command <b>string</b>. Its first word has to be any of the sub-commands understood by <b>string</b>. This has to be followed by all arguments required for the subcommand, except the last. that last argument is supplied by the attribute value.</p> </dd> 
<dt><b>get</b> <i>pattern</i></dt> 
<dd>For all nodes <b>N</b> in the node set it determines all their attributes with names matching the glob <i>pattern</i>, then the values of these attributes, at last it replaces the node set with the list of these attribute values.</dd> 
<dt><b>attlist</b></dt> 
<dd>This is a convenience definition for the operator <b>getvals *</b>. In other words, it replaces the node set with a list of the attribute values for all attributes for all nodes <b>N</b> in the node set.</dd> 
<dt><b>attrs</b> <i>glob</i></dt> 
<dd>Replaces the current node set with a list of attribute lists, one attribute list per for all nodes <b>N</b> in the node set.</dd> 
<dt><b>attval</b> <i>attname</i></dt> 
<dd>Reduces the current node set with the operator <b>hasatt</b>, and then replaces it with a list containing the values of the attribute named <i>attname</i> for all nodes <b>N</b> in the node set.</dd>
</dl> <h3>SUB-QUERIES</h3>
<p>Sub-queries yield node sets which are then used to augment, reduce or replace the current node set.</p>
<dl> 
<dt><b>andq</b> <i>query</i></dt> 
<dd>Replaces the node set with the set-intersection of the node set generated by the sub-query <i>query</i> and itself. <p>The execution of the sub-query uses the current node set as its own initial node set.</p> </dd> 
<dt><b>orq</b> <i>query</i></dt> 
<dd>Replaces the node set with the set-union of the node set generated by the sub-query <i>query</i> and itself. Duplicate nodes are removed. <p>The execution of the sub-query uses the current node set as its own initial node set.</p> </dd> 
<dt><b>notq</b> <i>query</i></dt> 
<dd>Replaces the node set with the set of nodes generated by the sub-query <i>query</i> which are also not in the current node set. In other word the set difference of itself and the node set generated by the sub-query. <p>The execution of the sub-query uses the current node set as its own initial node set.</p> </dd>
</dl> <h3>NODE SET OPERATORS</h3>
<p>These operators change the node set directly, without referring to the tree.</p>
<dl> 
<dt><b>unique</b></dt> 
<dd>Removes duplicate nodes from the node set, preserving order. In other words, the earliest occurrence of a node handle is preserved, every other occurrence is removed.</dd> 
<dt><b>select</b></dt> 
<dd>Replaces the current node set with a node set containing only the first node from the current node set</dd> 
<dt><b>transform</b> <i>query</i> <i>var</i> <i>body</i></dt> 
<dd>First it interprets the sub-query <i>query</i>, using the current node set as its initial node set. Then it iterates over the result of that query, binding the handle of each node to the variable named in <i>var</i>, and executing the script <i>body</i>. The collected results of these executions is made the new node set, replacing the current one. <p>The script <i>body</i> is executed in the context of the caller.</p> </dd> 
<dt><b>map</b> <i>var</i> <i>body</i></dt> 
<dd>Iterates over the current node set, binding the handle of each node to the variable named in <i>var</i>, and executing the script <i>body</i>. The collected results of these executions is made the new node set, replacing the current one. <p>The script <i>body</i> is executed in the context of the caller.</p> </dd> 
<dt><b>quote</b> <i>val</i></dt> 
<dd>Appends the literal value <i>val</i> to the current node set.</dd> 
<dt><b>replace</b> <i>val</i></dt> 
<dd>Replaces the current node set with the literal list value <i>val</i>.</dd>
</dl> <h3>NODE SET ITERATORS</h3>
<dl> 
<dt><b>foreach</b> <i>query</i> <i>var</i> <i>body</i></dt> 
<dd>Interprets the sub-query <i>query</i>, then performs the equivalent of operator <b>over</b> on the nodes in the node set created by that query. The current node set is not changed, except through side effects from the script <i>body</i>. <p>The script <i>body</i> is executed in the context of the caller.</p> </dd> 
<dt><b>with</b> <i>query</i> <i>body</i></dt> 
<dd>Interprets the <i>query</i>, then runs the script <i>body</i> on the node set generated by the query. At last it restores the current node set as it was before the execution of the query. <p>The script <i>body</i> is executed in the context of the caller.</p> </dd> 
<dt><b>over</b> <i>var</i> <i>body</i></dt> 
<dd>Executes the script <i>body</i> for each node in the node set, with the variable named by <i>var</i> bound to the name of the current node. The script <i>body</i> is executed in the context of the caller. <p>This is like the builtin <b>foreach</b>, with the node set as the source of the list to iterate over.</p> <p>The results of executing the <i>body</i> are ignored.</p> </dd> 
<dt><b>delete</b></dt> 
<dd>Deletes all the nodes contained in the current node set from the tree.</dd>
</dl> <h3>TYPED NODE SUPPORT</h3>
<p>These filters and accessors assume the existence of an attribute called <b>@type</b>, and are short-hand forms useful for cost-like tree query, html tree editing, and so on.</p>
<dl> 
<dt><b>nodetype</b></dt> 
<dd>Returns the node type of nodes. Attribute string accessor. This is equivalent to</dd>
</dl> <pre>get @type</pre> <dl> 
<dt><b>oftype</b> <i>t</i></dt> 
<dd>Reduces the node set to nodes whose type is equal to <i>t</i>, with letter case ignored.</dd> 
<dt><b>nottype</b> <i>t</i></dt> 
<dd>Reduces the node set to nodes whose type is not equal to <i>t</i>, with letter case ignored.</dd> 
<dt><b>oftypes</b> <i>attrs</i></dt> 
<dd>Reduces set to nodes whose @type is an element in the list <i>attrs</i> of types. The value of @type is used as a glob pattern, and letter case is relevant.</dd>
</dl> <h2>EXAMPLES</h2>
<p>... TODO ...</p> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>COST</i> [http://wiki.tcl.tk/COST] on the Tcler's Wiki.</dd> 
<dt>[2]</dt> 
<dd><i>TreeQL</i> [http://wiki.tcl.tk/treeql] on the Tcler's Wiki. Discuss this package there.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>treeql</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>Cost, DOM, TreeQL, XPath, XSLT, structured queries, tree, tree query language</p> <h2>CATEGORY</h2>
<p>Data structures</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Colin McCormack &lt;coldstore@users.sourceforge.net&gt;
Copyright (c) 2004 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
