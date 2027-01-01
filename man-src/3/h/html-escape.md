---
title: "HTML::Escape(3)"
name: "html-escape"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-escape/"
description: "HTML::Escape – Extremely fast HTML escaping"
---

<p>HTML::Escape – Extremely fast HTML escaping</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Escape qw/escape_html/;
    my $escaped = escape_html("&lt;^o^&gt;");</code></pre><h2>DESCRIPTION</h2>
<p>This modules provides a function which escapes HTML's special characters. It performs a similar function to PHP's htmlspecialchars. It escapes the following characters:</p>

<pre>    &quot; &amp; ' &lt; &gt; ` { }
</pre>
<p>This module uses XS for better performance, but it also provides a pure perl version.</p> <h2>FAQ</h2>
<dl> 
<dt>Is there also an unescape_html?</dt> 
<dd>No. Unescaping HTML requires a lot of code, and we don't want to do it. Please use HTML::Entities for it.</dd>
</dl> <h2>BENCHMARK</h2>
<pre>                     Rate HTML::Entities   HTML::Escape
    HTML::Entities 14.0/s             --           -91%
    HTML::Escape    150/s           975%             --
</pre> <h2>AUTHOR</h2>
<p>Goro Fuji</p>
<p>Tokuhiro Matsuno &lt;tokuhirom AAJKLFJEF@ GMAIL COM&gt;</p> <h2>SEE ALSO</h2>
<p>Text::Xslate, HTML::Entities</p> <h2>LICENSE</h2>
<p>Copyright (C) Tokuhiro Matsuno</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
