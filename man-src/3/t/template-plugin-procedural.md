---
title: "Template::Plugin::Procedural(3)"
name: "template-plugin-procedural"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-procedural/"
description: "Template::Plugin::Procedural – Base class for procedural plugins"
---

<p>Template::Plugin::Procedural – Base class for procedural plugins</p> <h2>SYNOPSIS</h2>
<pre><code>    package Template::Plugin::LWPSimple;
    use base qw(Template::Plugin::Procedural);
    use LWP::Simple;  # exports 'get'
    1;
    [% USE LWPSimple %]
    [% LWPSimple.get("http://www.tt2.org/") %]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Template::Plugin::Procedural&quot; is a base class for Template Toolkit plugins that causes defined subroutines to be called directly rather than as a method. Essentially this means that subroutines will not receive the class name or object as its first argument.</p>
<p>This is most useful when creating plugins for modules that normally work by exporting subroutines that do not expect such additional arguments.</p>
<p>Despite the fact that subroutines will not be called in an OO manner, inheritance still function as normal. A class that uses &quot;Template::Plugin::Procedural&quot; can be subclassed and both subroutines defined in the subclass and subroutines defined in the original class will be available to the Template Toolkit and will be called without the class/object argument.</p> <h2>AUTHOR</h2>
<p>Mark Fowler &lt;mark@twoshortplanks.com&gt; &lt;http://www.twoshortplanks.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Mark Fowler &lt;mark@twoshortplanks.com&gt;</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template, Template::Plugin</p>
