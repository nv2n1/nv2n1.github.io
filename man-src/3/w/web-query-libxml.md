---
title: "Web::Query::LibXML(3)"
name: "web-query-libxml"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-query-libxml/"
description: "Web::Query::LibXML – fast, drop-in replacement for Web::Query"
---

<p>Web::Query::LibXML – fast, drop-in replacement for Web::Query</p> <h2>VERSION</h2>
<p>version 1.01</p> <h2>SYNOPSIS</h2>
<pre><code>    use Web::Query::LibXML; 
    
    # imports wq()
    # all methods inherited from Web::Query
    # see Web::Query for documentation</code></pre><h2>DESCRIPTION</h2>
<p>Web::Query::LibXML is Web::Query subclass that overrides the <b>_build_tree()</b> method to use HTML::TreeBuilder::LibXML instead of HTML::TreeBuilder::XPath. Its a lot faster than its superclass. Use this module unless you can't install (or depend on) XML::LibXML on your system.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>wq($stuff)</dt> 
<dd>This is a shortcut for &quot;Web::Query::LibXML-&gt;new($stuff)&quot;. This function is exported by default.</dd>
</dl> <h2>METHODS</h2>
<p>All public methods are inherited from Web::Query.</p> <h2>LICENSE</h2>
<p>Copyright (C) Carlos Fernando Avila Gratz.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carlos Fernando Avila Gratz &lt;cafe@q1software.com&gt;</p> <h2>SEE ALSO</h2>
<p>Web::Query, HTML::TreeBuilder::LibXML, XML::LibXML</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/tokuhirom/Web-Query/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
