---
title: "Pod::Abstract::Parser(3)"
name: "pod-abstract-parser"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract-parser/"
description: "Pod::Abstract::Parser – Internal Parser class of Pod::Abstract."
---

<p>Pod::Abstract::Parser – Internal Parser class of Pod::Abstract.</p> <h2>DESCRIPTION</h2>
<p>This is a &quot;Pod::Parser&quot; subclass, used by &quot;Pod::Abstract&quot; to convert Pod text into a Node tree.</p>
<p>Use this class via the Pod::Abstract class which has &quot;load&quot; methods provided.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> Pod::Abstract::Parser-&gt;new( $pod_abstract );
</pre>
<p>Requires a Pod::Abstract object to load Pod data into. Should only be called internally by Pod::Abstract.</p>
<p>This is a subclass of Pod::Parser and uses that class to handle all basic Pod parsing, but implements the additional rules from perlpodspec that require more context.</p> <h3>verbatim</h3>
<p>In general, a verbatim node is created as any indented text in a POD block. However, there's a special case which is that -</p>
<ul> <li>If we are in a &quot;begin/end&quot; block, that's by default not parsed, and this should be text, not verbatim.</li> <li><b>But</b> if we are in a parsed begin/end block (&quot;parse_me&quot;) it should still be a verbatim node.</li>
</ul>
<p>The behaviour here is very much a DWIM - if you're in a non-parsed block this will interpret it correctly even though &quot;Pod::Parser&quot; will tell you it's a verbatim. If you're in a parsed block it will be a &quot;:text&quot;.</p>

<pre> This would be verbatim.
 =begin example
 But if this command was at the start of the line, this would be non-parsed
 and would instead be a text node.
 =end
</pre> <h3>textblock</h3>
<p>Textblock handling as &quot;Pod::Parser&quot; class - we are keeping a command stack which lets us know if we should parse the interior sequences of the text block - the &quot;<b>interior sequences</b>&quot; style commands. In some cases perlpodspec requires them to be ignored, and in some cases they should be parsed.</p>
<p>The %no_parse hash defines commands that generally shouldn't be parsed, but the command parser may add a parameter &quot;parse_me&quot; to the command which will cause their text to be parsed as normal POD text.</p> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
