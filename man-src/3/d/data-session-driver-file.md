---
title: "Data::Session::Driver::File(3)"
name: "data-session-driver-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-session-driver-file/"
description: "Data::Session::Driver::File – A persistent session manager"
---

<p>Data::Session::Driver::File – A persistent session manager</p> <h2>Synopsis</h2>
<pre><code>See Data::Session for details.</code></pre><h2>Description</h2>
<p>Data::Session::Driver::File allows Data::Session to manipulate sessions via files.</p>
<p>To use this module do this:</p>
<dl> 
<dt>o Specify a driver of type File, as Data::Session -&gt; new(type =&gt; 'driver:File ...')</dt> 

</dl> <h2>Case-sensitive Options</h2>
<p>See &quot;Case-sensitive Options&quot; in Data::Session for important information.</p> <h2>Method: <b>new()</b></h2>
<p>Creates a new object of type Data::Session::Driver::File.</p>
<p>&quot;new()&quot; takes a hash of key/value pairs, some of which might mandatory. Further, some combinations might be mandatory.</p>
<p>The keys are listed here in alphabetical order.</p>
<p>They are lower-case because they are (also) method names, meaning they can be called to set or get the value at any time.</p>
<dl> 
<dt>o debug =&gt; $Boolean</dt> 
<dd>Specifies that debugging should be turned on (1) or off (0) in Data::Session::File::Driver and Data::Session::ID::AutoIncrement. <p>When debug is 1, $! is included in error messages, but because this reveals directory names, it is 0 by default.</p> <p>This key is optional.</p> <p>Default: 0.</p> </dd> 
<dt>o directory =&gt; $string</dt> 
<dd>Specifies the path to the directory which will contain the session files. <p>This key is normally passed in as Data::Session -&gt; new(directory =&gt; $string).</p> <p>Default: File::Spec -&gt; tmpdir.</p> <p>This key is optional.</p> </dd> 
<dt>o file_name =&gt; $string_containing_%s</dt> 
<dd>Specifies the pattern to use for session file names. It must contain 1 '%s', which will be replaced by the session id before the pattern is used as a file name. <p>This key is normally passed in as Data::Session -&gt; new(file_name =&gt; $string_containing_%s).</p> <p>Default: 'cgisess_%s'.</p> <p>This key is optional.</p> </dd> 
<dt>o no_flock =&gt; $boolean</dt> 
<dd>Specifies (no_flock =&gt; 1) to not use <b>flock()</b> to obtain a lock on a session file before processing it, or (no_flock =&gt; 0) to use <b>flock()</b>. <p>This key is normally passed in as Data::Session -&gt; new(no_flock =&gt; $boolean).</p> <p>Default: 0.</p> <p>This key is optional.</p> </dd> 
<dt>o no_follow =&gt; $value</dt> 
<dd>Influences the mode to use when calling <b>sysopen()</b> on session files. <p>'Influences' means the value is bit-wise ored with O_RDWR for reading and with O_WRONLY for writing.</p> <p>This key is normally passed in as Data::Session -&gt; new(no_follow =&gt; $boolean).</p> <p>Default: eval{O_NOFOLLOW} || 0.</p> <p>This key is optional.</p> </dd> 
<dt>o umask =&gt; $octal_value</dt> 
<dd>Specifies the mode to use when calling <b>sysopen()</b> on session files. <p>This key is normally passed in as Data::Session -&gt; new(umask =&gt; $octal_value).</p> <p>Default: 0660.</p> <p>This key is optional.</p> </dd> 
<dt>o verbose =&gt; $integer</dt> 
<dd>Print to STDERR more or less information. <p>Typical values are 0, 1 and 2.</p> <p>This key is normally passed in as Data::Session -&gt; new(verbose =&gt; $integer).</p> <p>This key is optional.</p> </dd>
</dl> <h2>Method: remove($id)</h2>
<p>Deletes from storage the session identified by $id.</p>
<p>Returns 1 if it succeeds, and dies if it can't.</p> <h2>Method: retrieve($id)</h2>
<p>Retrieves from storage the session identified by $id, or dies if it can't.</p>
<p>Returns the result of reading the session from the file identified by $id.</p>
<p>This result is a frozen session. This value must be thawed by calling the appropriate serialization driver's <b>thaw()</b> method.</p>
<p>Data::Session calls the right <b>thaw()</b> automatically.</p> <h2>Method: store($id =&gt; $data)</h2>
<p>Writes to storage the session identified by $id, together with its data $data.</p>
<p>Storage is a file identified by $id.</p>
<p>Returns 1 if it succeeds, and dies if it can't.</p> <h2>Method: traverse($sub)</h2>
<p>Retrieves all ids via their file names, and for each id calls the supplied subroutine with the id as the only parameter.</p>
<p>Returns 1.</p> <h2>Support</h2>
<p>Log a bug on RT: &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Data-Session&gt;.</p> <h2>Author</h2>
<p>Data::Session was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2010.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>Copyright</h2>
<p>Australian copyright (c) 2010, Ron Savage.</p>

<pre>        All Programs of mine are 'OSI Certified Open Source Software';
        you can redistribute them and/or modify them under the terms of
        The Artistic License, a copy of which is available at:
        http://www.opensource.org/licenses/index.html
</pre>
