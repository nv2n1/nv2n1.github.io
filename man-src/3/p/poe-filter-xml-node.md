---
title: "POE::Filter::XML::Node(3)"
name: "poe-filter-xml-node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-xml-node/"
description: "POE::Filter::XML::Node – A XML::LibXML::Element subclass that adds streaming semantics"
---

<p>POE::Filter::XML::Node – A XML::LibXML::Element subclass that adds streaming semantics</p> <h2>VERSION</h2>
<p>version 1.140700</p> <h2>SYNOPSIS</h2>
<pre><code>    use POE::Filter::XML::Node;
    my $node = POE::Filter::XML::Node-&gt;new('iq');
    $node-&gt;setAttributes(
        ['to', 'foo@other', 
        'from', 'bar@other',
        'type', 'get']
    );
    my $query = $node-&gt;addNewChild('jabber:iq:foo', 'query');
    $query-&gt;appendTextChild('foo_tag', 'bar');
    say $node-&gt;toString();
    -- 
    (newlines and tabs for example only)
    &lt;iq to='foo@other' from='bar@other' type='get'&gt;
        &lt;query xmlns='jabber:iq:foo'&gt;
            &lt;foo_tag&gt;bar&lt;/foo_tag&gt;
        &lt;/query&gt;
    &lt;/iq&gt;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::XML::Node is a XML::LibXML::Element subclass that aims to provide a few extra convenience methods and light integration into a streaming context.</p>
<p>This module can be used to create arbitrarily complex XML data structures that know how to stringify themselves.</p> <h2>PUBLIC_ATTRIBUTES</h2> <h3>stream_[start|end]</h3>
<pre>    is: ro, isa: Bool, default: false
</pre>
<p>These two attributes define behaviors to <b>toString()</b> for the node. In the case of stream_start, this means dropping all children and merely leaving the tag unterminated (eg. &lt;start&gt;). For stream_end, it will drop any children and treat the tag like a terminator (eg. &lt;/end&gt;).</p>
<p>Each attribute has a private writer ('_set_stream_[start|end]') if it necessary to manipulate these attributes post construction.</p> <h2>PUBLIC_METHODS</h2> <h3>override cloneNode</h3>
<pre>    (Bool $deep)
</pre>
<p>cloneNode is overridden to carry forward the stream_[end|start] attributes</p> <h3>override toString</h3>
<pre>    (Bool $formatted)
</pre>
<p>toString was overridden to provide special stringification semantics for when stream_start or stream_end are boolean true.</p> <h3>setAttributes</h3>
<pre>    (ArrayRef $array_of_tuples)
</pre>
<p><b>setAttributes()</b> accepts a single argument: an array reference. Basically you pair up all the attributes you want to be into the node (ie. [attrib, value]) and this method will process them using <b>setAttribute()</b>. This is just a convenience method.</p>
<p>If one of the attributes is 'xmlns', <b>setNamespace()</b> will be called with the value used as the $nsURI argument, with no prefix, and not activated.</p>

<pre> eg. 
 ['xmlns', 'http://foo']
        |
        V
 setNamespace($value, '', 0)
        |
        V
 &lt;node xmlns=&quot;http://foo&quot;/&gt;
</pre> <h3>getAttributes</h3>
<pre>    returns (HashRef)
</pre>
<p>This method returns all of the attribute nodes on the Element (filtering out namespace declarations) as a HashRef.</p> <h3>getFirstChildByTagName(Str $name)</h3>
<pre>    returns (Maybe[POE::Filter::XML::Node])
</pre>
<p>This is a convenience method that basically does: <br/> (getChildrenByTagName($name))[0]</p> <h3>getChildrenHash</h3>
<pre>    returns (HashRef)
</pre>
<p><b>getChildrenHash()</b> returns a hash reference to all the children of that node. Each key in the hash will be node name, and each value will be an array reference with all of the children with that name.</p> <h2>AUTHOR</h2>
<p>Nicholas R. Perez &lt;nperez@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Nicholas R. Perez &lt;nperez@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
