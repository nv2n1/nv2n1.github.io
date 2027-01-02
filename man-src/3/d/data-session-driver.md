---
title: "Data::Session::Driver(3)"
name: "data-session-driver"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-session-driver/"
description: "Data::Session::Driver – A persistent session manager"
---

<p>Data::Session::Driver – A persistent session manager</p> <h2>Synopsis</h2>
<pre><code>See Data::Session for details.</code></pre><h2>Description</h2>
<p>Data::Session::Driver is the parent of all Data::Session::Driver::* modules.</p> <h2>Case-sensitive Options</h2>
<p>See &quot;Case-sensitive Options&quot; in Data::Session for important information.</p> <h2>Method: <b>new()</b></h2>
<p>Creates a new object of type Data::Session::Driver.</p>
<p>&quot;new()&quot; takes a hash of key/value pairs, some of which might mandatory. Further, some combinations might be mandatory.</p> <h2>Method: remove($id)</h2>
<p>Deletes from storage the session identified by $id, or dies if it can't.</p>
<p>Returns 1.</p> <h2>Method: retrieve($id)</h2>
<p>Retrieve from storage the session identified by $id, or dies if it can't.</p>
<p>Returns the session.</p>
<p>This is a frozen session. This value must be thawed by calling the appropriate serialization driver's <b>thaw()</b> method.</p>
<p>Data::Session calls the right <b>thaw()</b> automatically.</p> <h2>Support</h2>
<p>Log a bug on RT: &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Data-Session&gt;.</p> <h2>Author</h2>
<p>Data::Session was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2010.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>Copyright</h2>
<p>Australian copyright (c) 2010, Ron Savage.</p>

<pre>        All Programs of mine are 'OSI Certified Open Source Software';
        you can redistribute them and/or modify them under the terms of
        The Artistic License, a copy of which is available at:
        http://www.opensource.org/licenses/index.html
</pre>
