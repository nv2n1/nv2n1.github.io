---
title: "HTML::ElementRaw(3)"
name: "html-elementraw"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-elementraw/"
description: "HTML::ElementRaw – Perl extension for HTML::Element(3)."
---

<p>HTML::ElementRaw – Perl extension for HTML::Element(3).</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::ElementRaw;
  $er = new HTML::ElementRaw;
  $text = '&lt;p&gt;I would like this &amp;nbsp; HTML to not be encoded&lt;/p&gt;';
  $er-&gt;push_content($text);
  $h = new HTML::Element 'h2';
  $h-&gt;push_content($er);
  # Now $text will appear as you typed it, non-escaped,
  # embedded in the HTML produced by $h.
  print $h-&gt;as_HTML;</code></pre><h2>DESCRIPTION</h2>
<p>Provides a way to graft raw HTML strings into your <b>HTML::Element</b>(3) structures. Since they represent raw text, these can only be leaves in your HTML element tree. The only methods that are of any real use in this degenerate element are <b>push_content()</b> and <b>as_HTML()</b>. The <b>push_content()</b> method will simply prepend the provided text to the current content. If you happen to pass an HTML::element to push_content, the output of the <b>as_HTML()</b> method in that element will be prepended.</p> <h2>REQUIRES</h2>
<p><b>HTML::Element</b>(3)</p> <h2>AUTHOR</h2>
<p>Matthew P. Sisk, &lt;<i>sisk@mojotoad.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2010 Matthew P. Sisk. All rights reserved. All wrongs revenged. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>HTML::Element</b>(3), <b>HTML::ElementSuper</b>(3), <b>HTML::Element::Glob</b>(3), <b>HTML::ElementTable</b>(3), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
