---
title: "Weasel::Widgets::HTML::Selectable(3)"
name: "weasel-widgets-html-selectable"
section: "3"
letter: "w"
url: "/docs/linux/man/3-weasel-widgets-html-selectable/"
description: "Weasel::Widgets::HTML::Selectable – Wrapper for selectable elements"
---

<p>Weasel::Widgets::HTML::Selectable – Wrapper for selectable elements</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>  my $selectable = $session-&gt;page-&gt;find('./option');
  $selectable-&gt;selected(1);   # select option</code></pre>  <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>selected([$value])</dt> 
<dd>Returns selected status of the element. If $value is provided, sets the selected status.</dd> 
<dt>value([$new_value])</dt> 
<dd>Returns the value of the 'value' attribute; when the element is <i>not</i> selected, the 'value' attribute is overruled to return &quot;false&quot; (an empty string).</dd>
</dl> <h2>AUTHOR</h2>
<p>Erik Huelsmann</p> <h2>CONTRIBUTORS</h2>
<p>Erik Huelsmann Yves Lavoie</p> <h2>MAINTAINERS</h2>
<p>Erik Huelsmann</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Bugs can be filed in the GitHub issue tracker for the Weasel project: <br/> https://github.com/perl-weasel/weasel/issues</p> <h2>SOURCE</h2>
<p>The source code repository for Weasel is at <br/> https://github.com/perl-weasel/weasel</p> <h2>SUPPORT</h2>
<p>Community support is available through perl-weasel@googlegroups.com &lt;mailto:perl-weasel@googlegroups.com&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<pre> (C) 2016-2023  Erik Huelsmann
</pre>
<p>Licensed under the same terms as Perl.</p>
