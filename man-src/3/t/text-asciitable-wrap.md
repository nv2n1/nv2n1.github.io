---
title: "Text::ASCIITable::Wrap(3)"
name: "text-asciitable-wrap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-asciitable-wrap/"
description: "Text::ASCIITable::Wrap – Wrap text"
---

<p>Text::ASCIITable::Wrap – Wrap text</p> <h2>SHORT DESCRIPTION</h2>
<p>Make sure a text never gets wider than the specified width using wordwrap.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::ASCIITable::Wrap qw{ wrap };
  print wrap('This is a long line which will be cut down to several lines',10);</code></pre><h2>FUNCTIONS</h2> <h3>wrap($text,$width[,$nostrict]) (exportable)</h3>
<p>Wraps text at the specified width. Unless the $nostrict parameter is set, it will cut down the word if a word is wider than $width. Also supports text with linebreaks.</p> <h2>REQUIRES</h2>
<p>Exporter, Carp</p> <h2>AUTHOR</h2>
<p>HXkon NessjXen, lunatic@cpan.org</p> <h2>VERSION</h2>
<p>Current version is 0.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2003 by HXkon NessjXen. All rights reserved. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Text::ASCIITable, Text::Wrap</p>
