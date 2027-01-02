---
title: "Data::Session::ID::AutoIncrement(3)"
name: "data-session-id-autoincrement"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-session-id-autoincrement/"
description: "Data::Session::ID::AutoIncrement – A persistent session manager"
---

<p>Data::Session::ID::AutoIncrement – A persistent session manager</p> <h2>Synopsis</h2>
<pre><code>See Data::Session for details.</code></pre><h2>Description</h2>
<p>Data::Session::ID::AutoIncrement allows Data::Session to generate session ids.</p>
<p>To use this module do this:</p>
<dl> 
<dt>o Specify an id generator of type AutoIncrement, as Data::Session -&gt; new(type =&gt; '... id:AutoIncrement ...')</dt> 

</dl> <h2>Case-sensitive Options</h2>
<p>See &quot;Case-sensitive Options&quot; in Data::Session for important information.</p> <h2>Method: <b>new()</b></h2>
<p>Creates a new object of type Data::Session::ID::AutoIncrement.</p>
<p>&quot;new()&quot; takes a hash of key/value pairs, some of which might mandatory. Further, some combinations might be mandatory.</p>
<p>The keys are listed here in alphabetical order.</p>
<p>They are lower-case because they are (also) method names, meaning they can be called to set or get the value at any time.</p>
<dl> 
<dt>o id_base =&gt; $integer</dt> 
<dd>Specifies the base value for the auto-incrementing sessions ids. <p>This key is normally passed in as Data::Session -&gt; new(id_base =&gt; $integer).</p> <p>Note: The first id returned by <b>generate()</b> is id_base + id_step.</p> <p>Default: 0.</p> <p>This key is optional.</p> </dd> 
<dt>o id_file =&gt; $file_name</dt> 
<dd>Specifies the file name in which to save the 'current' id. <p>This key is normally passed in as Data::Session -&gt; new(id_file =&gt; $file_name).</p> <p>Note: The next id returned by <b>generate()</b> is 'current' id + id_step.</p> <p>Default: File::Spec -&gt; catdir(File::Spec -&gt; tmpdir, 'data.session.id').</p> <p>The reason Data::Session -&gt; new(directory =&gt; ...) is not used as the default directory is because this latter option is for where the session files are stored if the driver is File and the id generator is not AutoIncrement.</p> <p>This key is optional.</p> </dd> 
<dt>o id_step =&gt; $integer</dt> 
<dd>Specifies the amount to be added to the previous id to get the next id. <p>This key is normally passed in as Data::Session -&gt; new(id_step =&gt; $integer).</p> <p>Default: 1.</p> <p>This key is optional.</p> </dd> 
<dt>o no_flock =&gt; $boolean</dt> 
<dd>Specifies (no_flock =&gt; 1) to not use <b>flock()</b> to obtain a lock on $file_name (which holds the 'current' id) before processing it, or (no_flock =&gt; 0) to use <b>flock()</b>. <p>This key is normally passed in as Data::Session -&gt; new(no_flock =&gt; $boolean).</p> <p>Default: 0.</p> <p>This key is optional.</p> </dd> 
<dt>o umask =&gt; $octal_value</dt> 
<dd>Specifies the mode to use when calling <b>sysopen()</b> on $file_name. <p>This key is normally passed in as Data::Session -&gt; new(umask =&gt; $octal_value).</p> <p>Default: 0660.</p> <p>This key is optional.</p> </dd> 
<dt>o verbose =&gt; $integer</dt> 
<dd>Print to STDERR more or less information. <p>Typical values are 0, 1 and 2.</p> <p>This key is normally passed in as Data::Session -&gt; new(verbose =&gt; $integer).</p> <p>This key is optional.</p> </dd>
</dl> <h2>Method: <b>generate()</b></h2>
<p>Generates the next session id, or dies if it can't.</p>
<p>Returns the new id.</p> <h2>Method: <b>id_length()</b></h2>
<p>Returns 32 because that's the classic value of the size of the id field in the sessions table.</p>
<p>This can be used to generate the SQL to create the sessions table.</p> <h2>Support</h2>
<p>Log a bug on RT: &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Data-Session&gt;.</p> <h2>Author</h2>
<p>Data::Session was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2010.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>Copyright</h2>
<p>Australian copyright (c) 2010, Ron Savage.</p>

<pre>        All Programs of mine are 'OSI Certified Open Source Software';
        you can redistribute them and/or modify them under the terms of
        The Artistic License, a copy of which is available at:
        http://www.opensource.org/licenses/index.html
</pre>
