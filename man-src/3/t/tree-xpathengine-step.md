---
title: "Tree::XPathEngine::Step(3)"
name: "tree-xpathengine-step"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-xpathengine-step/"
description: "Tree::XPathEngine::Step – implements a step in an XPath location path"
---

<p>Tree::XPathEngine::Step – implements a step in an XPath location path</p> <h2>METHODS</h2>
<p>These methods should probably not be called from outside of Tree::XPathEngine.</p> <h3>new</h3>
<p>create the step</p> <h3>evaluate $nodeset</h3>
<p>evaluate the step against a nodeset</p> <h3>evaluate_node $node</h3>
<p>evaluate the step against a single node</p> <h3>axis methods</h3>
<p>All these methods return the nodes along the chosen axis</p>
<dl> 
<dt>axis_ancestor =item axis_ancestor_or_self =item axis_attribute =item axis_child =item axis_descendant =item axis_descendant_or_self =item axis_following =item axis_following_sibling =item axis_parent =item axis_preceding =item axis_preceding_sibling =item axis_self</dt> 

</dl> <h3>node_test</h3>
<p>apply the node test to the nodes gathered by the axis method</p> <h3>test_attribute</h3>
<p>test on attribute existence</p> <h3>filter_by_predicate</h3>
<p>filter the results on a predicate</p> <h3>as_string</h3>
<p>dump the step as a string</p> <h3>as_xml</h3>
<p>dump the step as xml</p> <h2>Test type constants</h2>
<p>These constants are used in this package and in Tree::XPathEngine to describe the type of test in a step:</p>
<dl> 
<dt>test_name =item test_any =item test_attr_name =item test_attr_any =item test_nt_text =item test_nt_node</dt> 

</dl>
