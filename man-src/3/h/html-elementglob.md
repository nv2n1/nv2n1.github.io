---
title: "HTML::ElementGlob(3)"
name: "html-elementglob"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-elementglob/"
description: "HTML::ElementGlob – Perl extension for managing HTML::Element based objects as a single object."
---

<p>HTML::ElementGlob – Perl extension for managing HTML::Element based objects as a single object.</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::ElementGlob;
  $element_a = new HTML::Element 'font', color =&gt; 'red';
  $element_b = new HTML::Element 'font', color =&gt; 'blue';
  $element_a-&gt;push_content('red');
  $element_b-&gt;push_content('blue');
  $p = new HTML::Element 'p';
  $p-&gt;push_content($element_a, ' and ', $element_b, ' boo hoo hoo');
  # Tag type of the glob is not really relevant unless
  # you plan on seeing the glob as_HTML()
  $eglob = new HTML::ElementGlob 'p';
  $eglob-&gt;glob_push_content($element_a, $element_b);
  # Alter both elements at once
  $eglob-&gt;attr(size =&gt; 5);
  # They still belong to their original parent
  print $p-&gt;as_HTML;</code></pre><h2>DESCRIPTION</h2>
<p>HTML::ElementGlob is a managing object for multiple <b>HTML::Element</b>(3) style elements. The children of the glob element retain their original parental elements and have no knowledge of the glob that manipulates them. All methods that do not start with 'glob_' will be passed, sequentially, to all elements contained within the glob element. Methods starting with 'glob_' will operate on the glob itself, rather than being passed to its foster children.</p>
<p>For example, $eglob-&gt;attr(size =&gt; 3) will invoke attr(size =&gt; 3) on all children contained by $eglob. $eglob-&gt;glob_attr(size =&gt; 3), on the other hand, will set the attr attribute on the glob itself.</p>
<p>The tag type passed to HTML::Element::Glob is largely irrrelevant as far as how methods are passed to children. However, if you choose to invoke $eglob-&gt;<b>as_HTML()</b>, you might want to pick a tag that would sensibly contain the globbed children for debugging or display purposes.</p>
<p>The 'glob_*' methods that operate on the glob itself are limited to those available in an <b>HTML::Element</b>(3). All other methods get passed blindly to the globbed children, which can be enhanced elements with arbitrary methods, such as <b>HTML::ElementSuper</b>(3).</p>
<p>Element globs can contain other element globs. In such cases, the plain methods will cascade down to the leaf children. 'glob_*' methods, of course, will not be propogated to children globs. You will have to rely on <b>glob_content()</b> to access those glob children and access their 'glob_*' methods directly.</p> <h2>REQUIRES</h2>
<p><b>HTML::ElementSuper</b>(3)</p> <h2>AUTHOR</h2>
<p>Matthew P. Sisk, &lt;<i>sisk@mojotoad.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2010 Matthew P. Sisk. All rights reserved. All wrongs revenged. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>HTML::Element</b>(3), HTML::ElementSuper, HTML::ElementRaw, <b>HTML::Element::Table</b>(3), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
