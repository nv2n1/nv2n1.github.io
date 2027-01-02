---
title: "WWW::Noss::TextToHtml(3)"
name: "www-noss-texttohtml"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-texttohtml/"
description: "WWW::Noss::TextToHtml – Convert text to HTML"
---

<p>WWW::Noss::TextToHtml – Convert text to HTML</p> <h2>USAGE</h2>
<pre>  use WWW::Noss::TextToHtml(text2html);
  my $html = text2html($text);
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::TextToHtml</b> is a module that provides subroutines for converting plain text to HTML. This is a private module, please consult the noss manual for user documentation.</p> <h2>SUBROUTINES</h2>
<p>Subroutines are not exported automatically.</p>
<dl> 
<dt>$html = text2html($text)</dt> 
<dd>Converts the given string $text to HTML.</dd> 
<dt>$escaped = escape_html($text)</dt> 
<dd>Escapes the given text by converting special HTML characters (&quot;&lt;&quot;, &quot;&gt;&quot;, and &quot;&amp;&quot;) into their entity equivalents.</dd> 
<dt>$unescaped = unescape_html($text)</dt> 
<dd>Unescapes the given text by converting HTML entities to their string equivalents.</dd> 
<dt>$stripped = strip_tags($text)</dt> 
<dd>Strips HTML tags from the given text.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>noss</p>
