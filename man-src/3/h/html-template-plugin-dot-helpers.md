---
title: "HTML::Template::Plugin::Dot::Helpers(3)"
name: "html-template-plugin-dot-helpers"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-plugin-dot-helpers/"
description: "HTML::Template::Plugin::Dot::Helpers – Add useful objects to your templates"
---

<p>HTML::Template::Plugin::Dot::Helpers – Add useful objects to your templates</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::Template::Plugin::Dot::Helpers;</code></pre><p>Then in your template, you can do:</p><pre><code>  &lt;tmpl_var Number.format_currency(orderitem.price)&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This helper class adds some useful objects to your Dot-enabled templates (see HTML::Template::Plugin::Dot).</p> <h3>Added objects</h3>
<dl> 
<dt>Number</dt> 
<dd>An extended Number::Format object. See Number::Format for documentation. Note that only the object oriented methods are supported here. <p>I've added several generic numerical methods. Most (well, all in this release) are boolean methods, useful in &quot;&lt;tmpl_if&gt;s&quot;. They are:</p> </dd>
</dl> <dl> 
<dt>equals - test whether two numbers are equal (==)</dt> 
 
<dt>le, lt, ge, gt - test how two numbers compare</dt> 
<dd>(implemented with &lt;=, &lt;, &gt;=, &gt; respectively)</dd>
</dl> <p>The following is not yet implemented.</p> <dl> 
<dt>String</dt> 
<dd>Adds generic string testing functions similar to the above:</dd>
</dl> <dl> 
<dt>equals - test whether two strings are equal (eq)</dt> 
 
<dt>le, lt, ge, gt - test how two strings compare lexically</dt> 

</dl>  <h2>AUTHOR</h2>
<p>Rhesa Rozendaal, &quot;&lt;rhesa@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-html-template-plugin-dot-helpers@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=HTML-Template-Plugin-Dot-Helpers&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>  <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Rhesa Rozendaal, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
