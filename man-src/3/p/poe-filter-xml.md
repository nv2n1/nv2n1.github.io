---
title: "POE::Filter::XML(3)"
name: "poe-filter-xml"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-xml/"
description: "POE::Filter::XML – XML parsing for the POE framework"
---

<p>POE::Filter::XML – XML parsing for the POE framework</p> <h2>VERSION</h2>
<p>version 1.140700</p> <h2>SYNOPSIS</h2>
<pre><code> use POE::Filter::XML;
 my $filter = POE::Filter::XML-&gt;new();
 my $wheel = POE::Wheel:ReadWrite-&gt;new(
        Filter          =&gt; $filter,
        InputEvent      =&gt; 'input_event',
 );</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::XML provides POE with a completely encapsulated XML parsing strategy for POE::Wheels that will be dealing with XML streams.</p>
<p>The parser is XML::LibXML</p> <h2>PUBLIC_ATTRIBUTES</h2> <h3>not_streaming</h3>
<pre>    is: ro, isa: Bool, default: false
</pre>
<p>Setting the not_streaming attribute to true via <b>new()</b> will put this filter into non-streaming mode, meaning that whole documents are parsed before nodes are returned. This is handy for XMLRPC or other short documents.</p> <h2>PRIVATE_ATTRIBUTES</h2> <h3>buffer</h3>
<pre>    is: ro, isa: ArrayRef, traits: Array
</pre>
<p>buffer holds the raw data to be parsed. Raw data should be split on network new lines before being added to the buffer. Access to this attribute is provided by the following methods:</p>

<pre>    handles =&gt;
    {
        has_buffer =&gt; 'count',
        all_buffer =&gt; 'elements',
        push_buffer =&gt; 'push',
        shift_buffer =&gt; 'shift',
        join_buffer =&gt; 'join',
    }
</pre> <h3>callback</h3>
<pre>    is: ro, isa: CodeRef
</pre>
<p>callback holds the CodeRef to be call in the event that there is an exception generated while parsing content. By default it holds a CodeRef that simply calls Carp::confess.</p> <h3>handler</h3>
<pre>    is: ro, isa: POE::Filter::XML::Handler
</pre>
<p>handler holds the SAX handler to be used for processing events from the parser. By default POE::Filter::XML::Handler is instantiated and used.</p>
<p>The &quot;not_streaming&quot; attribute is passed to the constructor of Handler.</p> <h3>parser</h3>
<pre>    is: ro, isa: XML::LibXML
</pre>
<p>parser holds an instance of the XML::LibXML parser. The &quot;handler&quot; attribute is passed to the constructor of XML::LibXML.</p> <h2>PUBLIC_METHODS</h2> <h3>get_one_start</h3>
<pre>    (ArrayRef $raw?)
</pre>
<p>This method is part of the POE::Filter API. See &quot;get_one_start&quot; in POE::Filter for an explanation of its usage.</p> <h3>get_one</h3>
<pre>    returns (ArrayRef)
</pre>
<p>This method is part of the POE::Filter API. See &quot;get_one&quot; in POE::Filter for an explanation of its usage.</p> <h3>put</h3>
<pre>    (ArrayRef $nodes) returns (ArrayRef)
</pre>
<p>This method is part of the POE::Filter API. See &quot;put&quot; in POE::Filter for an explanation of its usage.</p> <h2>PROTECTED_METHODS</h2> <h3>reset</h3>
<p><b>reset()</b> is an internal method that gets called when either a <b>stream_start</b>(1) POE::Filter::XML::Node gets placed into the filter via &quot;put&quot;, or when a <b>stream_end</b>(1) POE::Filter::XML::Node is pulled out of the queue of finished Nodes via &quot;get_one&quot;. This facilitates automagical behavior when using the Filter within the XMPP protocol that requires many new stream initiations. This method is also called after every document when not in streaming mode. Useful for handling XMLRPC processing.</p>
<p>This method really should never be called outside of the Filter, but it is documented here in case the Filter is used outside of the POE context.</p> <h2>PRIVATE_METHODS</h2> <h3>BUILD</h3>
<p>A BUILD method is provided to parse the initial buffer (if any was included when constructing the filter).</p> <h2>AUTHOR</h2>
<p>Nicholas R. Perez &lt;nperez@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Nicholas R. Perez &lt;nperez@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
