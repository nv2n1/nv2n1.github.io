---
title: "Poet::Util::Web(3)"
name: "poet-util-web"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-util-web/"
description: "Poet::Util::Web – Web-related utilities"
---

<p>Poet::Util::Web – Web-related utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a script...
    use Poet::Script qw(:web);
    # In a module...
    use Poet qw(:web);
    # Automatically available in Mason components</code></pre><h2>DESCRIPTION</h2>
<p>This group of utilities includes</p>
<dl> 
<dt>html_escape ($str)</dt> 
<dd>Return <i></i><i>$str</i><i></i> with HTML entities escaped/unescaped.</dd> 
<dt>uri_escape ($str), uri_unescape ($str)</dt> 
<dd>Return <i></i><i>$str</i><i></i> URI escaped/unescaped, from URI::Escape</dd> 
<dt>js_escape ($str)</dt> 
<dd>Return <i></i><i>$str</i><i></i> escaped for Javascript, borrowed from JavaScript::Value::Escape.</dd> 
<dt>make_uri ($path, $args)</dt> 
<dd>Create a URL by combining <i></i><i>$path</i><i></i> with a query string formed from hashref <i></i><i>$args</i><i></i>. e.g.  <pre>    make_uri(&quot;/foo/bar&quot;, { a =&gt; 5, b =&gt; 6 });
        ==&gt; /foo/bar?a=5&amp;b=6
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
