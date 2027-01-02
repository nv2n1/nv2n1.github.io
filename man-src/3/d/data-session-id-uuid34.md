---
title: "Data::Session::ID::UUID34(3)"
name: "data-session-id-uuid34"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-session-id-uuid34/"
description: "Data::Session::ID::UUID34 – A persistent session manager"
---

<p>Data::Session::ID::UUID34 – A persistent session manager</p> <h2>Synopsis</h2>
<pre><code>See Data::Session for details.</code></pre><h2>Description</h2>
<p>Data::Session::ID::UUID34 allows Data::Session to generate session ids using Data::UUID.</p>
<p>To use this module do this:</p>
<dl> 
<dt>o Specify an id generator of type UUID34, as Data::Session -&gt; new(type =&gt; '... id:UUID34 ...')</dt> 

</dl> <h2>Case-sensitive Options</h2>
<p>See &quot;Case-sensitive Options&quot; in Data::Session for important information.</p> <h2>Method: <b>new()</b></h2>
<p>Creates a new object of type Data::Session::ID::UUID34.</p>
<p>&quot;new()&quot; takes a hash of key/value pairs, some of which might mandatory. Further, some combinations might be mandatory.</p>
<p>The keys are listed here in alphabetical order.</p>
<p>They are lower-case because they are (also) method names, meaning they can be called to set or get the value at any time.</p>
<dl> 
<dt>o verbose =&gt; $integer</dt> 
<dd>Print to STDERR more or less information. <p>Typical values are 0, 1 and 2.</p> <p>This key is normally passed in as Data::Session -&gt; new(verbose =&gt; $integer).</p> <p>This key is optional.</p> </dd>
</dl> <h2>Method: <b>generate()</b></h2>
<p>Generates the next session id, or dies if it can't.</p>
<p>The algorithm is Data::UUID -&gt; new -&gt; create_hex.</p>
<p>Returns the new id.</p>
<p>Note: Data::UUID returns '0x' as the prefix of the 34-byte hex digest. You have been warned.</p> <h2>Method: <b>id_length()</b></h2>
<p>Returns 34 because that's the number of bytes in a UUID34 digest.</p>
<p>This can be used to generate the SQL to create the sessions table.</p>
<p>See scripts/digest.pl.</p> <h2>Support</h2>
<p>Log a bug on RT: &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Data-Session&gt;.</p> <h2>Author</h2>
<p>Data::Session was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2010.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>Copyright</h2>
<p>Australian copyright (c) 2010, Ron Savage.</p>

<pre>        All Programs of mine are 'OSI Certified Open Source Software';
        you can redistribute them and/or modify them under the terms of
        The Artistic License, a copy of which is available at:
        http://www.opensource.org/licenses/index.html
</pre>
