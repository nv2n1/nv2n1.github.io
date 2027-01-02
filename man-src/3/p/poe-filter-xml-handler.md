---
title: "POE::Filter::XML::Handler(3)"
name: "poe-filter-xml-handler"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-xml-handler/"
description: "POE::Filter::XML::Handler – Default SAX Handler for POE::Filter::XML"
---

<p>POE::Filter::XML::Handler – Default SAX Handler for POE::Filter::XML</p> <h2>VERSION</h2>
<p>version 1.140700</p> <h2>DESCRIPTION</h2>
<p>POE::Filter::XML::Handler is the default SAX handler for POE::Filter::XML. It extends XML::SAX::Base to provide different semantics for streaming vs. non-streaming contexts. This handle by default builds POE::Filter::XML::Nodes.</p> <h2>PUBLIC_ATTRIBUTES</h2> <h3>not_streaming</h3>
<pre>    is: ro, isa: Bool, default: false
</pre>
<p>not_streaming determines the behavior for the opening tag parsed. If what is being parsed is not a stream, the document will be parsed in full then placed into the finished_nodes attribute. Otherwise, the opening tag will be placed immediately into the finished_nodes bucket.</p> <h2>PRIVATE_ATTRIBUTES</h2> <h3>current_node</h3>
<pre>    is: rw, isa: POE::Filter::XML::Node
</pre>
<p>current_node holds the node being immediately parsed.</p> <h3>finished_nodes</h3>
<pre>    is: ro, isa: ArrayRef, traits: Array
</pre>
<p>finished_nodes holds the nodes that have been completely parsed. Access to this attribute is provided through the following methods:</p>

<pre>    handles =&gt;
    {
        all_finished_nodes =&gt; 'elements',
        has_finished_nodes =&gt; 'count',
        add_finished_node =&gt; 'push',
        get_finished_node =&gt; 'shift',
    }
</pre> <h3>depth_stack</h3>
<pre>    is: ro, isa: ArrayRef, traits: Array
</pre>
<p>depth_stack holds the operating stack for the parsed nodes. As nodes are processed, ancendants of the current node are stored in the stack. When done they are popped off the stack. Access to this attribute is provided through the following methods:</p>

<pre>    handles =&gt;
    {
        push_depth_stack =&gt; 'push',
        pop_depth_stack =&gt; 'pop',
        depth =&gt; 'count',
    }
</pre> <h2>PUBLIC_METHODS</h2> <h3>reset</h3>
<p>reset will clear the current node, the finished nodes, and the depth stack.</p> <h2>PROTECTED_METHODS</h2> <h3>override start_element</h3>
<pre>    (HashRef $data)
</pre>
<p>start_element is overridden from the XML::SAX::Base class to provide our custom behavior for dealing with streaming vs. non-streaming data. It builds Nodes then attaches them to either the root node (non-streaming) or as stand-alone top level fragments (streaming) sets them to the current node. Children nodes are appended to their parents before getting set as the current node. Then the base class method is called via <b>super()</b></p> <h3>override end_element</h3>
<pre>    (HashRef $data)
</pre>
<p>end_element is overridden from the XML::SAX::Base class to provide our custom behavior for dealing with streaming vs. non-streaming data. Mostly this method is in charge of stack management when the depth of the stack reaches certain points. In streaming documents, this means that top level fragments (not root) are popped off the stack and added to the finished_nodes collection. Otherwise a Node is created with stream_end set and added to the finished nodes.</p>
<p>Then the base class method is called via <b>super()</b></p> <h3>override characters</h3>
<pre>    (HashRef $data)
</pre>
<p>characters merely applies the character data as text to the current node being processed. It then calls the base class method via <b>super()</b>.</p> <h2>AUTHOR</h2>
<p>Nicholas R. Perez &lt;nperez@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Nicholas R. Perez &lt;nperez@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
