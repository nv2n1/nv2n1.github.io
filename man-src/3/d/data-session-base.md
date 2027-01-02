---
title: "Data::Session::Base(3)"
name: "data-session-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-session-base/"
description: "Data::Session::Base – A persistent session manager"
---

<p>Data::Session::Base – A persistent session manager</p> <h2>Synopsis</h2>
<pre><code>See Data::Session for details.</code></pre><h2>Description</h2>
<p>Provide a set of methods for all derived classes, including <b>log()</b>.</p> <h2>Method: <b>new()</b></h2>
<p>This class is never used on its own.</p> <h2>Method: log($s)</h2>
<p>Print the string to STDERR.</p>
<p>If $s is empty, use '' (the empty string), to avoid a warning message.</p>
<p>Lastly, the string is output preceded by a '#', so it does not interfere with test output. That is, log($s) emulates diag $s.</p> <h2>Support</h2>
<p>Log a bug on RT: &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Data-Session&gt;.</p> <h2>Author</h2>
<p>Data::Session was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2010.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>Copyright</h2>
<p>Australian copyright (c) 2010, Ron Savage.</p>

<pre>        All Programs of mine are 'OSI Certified Open Source Software';
        you can redistribute them and/or modify them under the terms of
        The Artistic License, a copy of which is available at:
        http://www.opensource.org/licenses/index.html
</pre>
