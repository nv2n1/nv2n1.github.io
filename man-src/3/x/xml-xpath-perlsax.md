---
title: "XML::XPath::PerlSAX(3)"
name: "xml-xpath-perlsax"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xpath-perlsax/"
description: "XML::XPath::PerlSAX – A PerlSAX event generator for my weird node structure"
---

<p>XML::XPath::PerlSAX – A PerlSAX event generator for my weird node structure</p> <h2>SYNOPSIS</h2>
<pre><code>        use XML::XPath;
        use XML::XPath::PerlSAX;
        use XML::DOM::PerlSAX;
        my $xp = XML::XPath-&gt;new(filename =&gt; 'test.xhtml');
        my $paras = $xp-&gt;find('/html/body/p');
        my $handler = XML::DOM::PerlSAX-&gt;new();
        my $generator = XML::XPath::PerlSAX-&gt;new( Handler =&gt; $handler );
        foreach my $node ($paras-&gt;get_nodelist) {
                my $domtree = $generator-&gt;parse($node);
                # do something with $domtree
        }</code></pre><h2>DESCRIPTION</h2>
<p>This module generates PerlSAX events to pass to a PerlSAX handler such as XML::DOM::PerlSAX. It operates specifically on my weird tree format.</p>
<p>Unfortunately SAX doesn't seem to cope with namespaces, so these are lost completely. I believe SAX2 is doing namespaces.</p> <h2>Other</h2>
<p>The XML::DOM::PerlSAX handler I tried was completely broken (didn't even compile before I patched it a bit), so I don't know how correct this is or how far it will work.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is copyright 2000 AxKit.com Ltd. This is free software, and as such comes with NO WARRANTY. No dates are used in this module. You may distribute this module under the terms of either the Gnu GPL, or the Artistic License (the same terms as Perl itself).</p>
