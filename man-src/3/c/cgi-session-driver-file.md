---
title: "CGI::Session::Driver::file(3)"
name: "cgi-session-driver-file"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-driver-file/"
description: "CGI::Session::Driver::file – Default CGI::Session driver"
---

<p>CGI::Session::Driver::file – Default CGI::Session driver</p> <h2>SYNOPSIS</h2>
<pre><code>    $s = CGI::Session-&gt;new();
    $s = CGI::Session-&gt;new("driver:file", $sid);
    $s = CGI::Session-&gt;new("driver:file", $sid, {Directory=&gt;'/tmp'});</code></pre><h2>DESCRIPTION</h2>
<p>When CGI::Session object is created without explicitly setting <i>driver</i>, <i>file</i> will be assumed. <i>file</i> - driver will store session data in plain files, where each session will be stored in a separate file.</p>
<p>Naming conventions of session files are defined by $CGI::Session::Driver::file::FileName global variable. Default value of this variable is <i>cgisess_%s</i>, where %s will be replaced with respective session ID. Should you wish to set your own FileName template, do so before requesting for session object:</p>

<pre>    use CGI::Session::Driver::file; # This line is mandatory.
    # Time passes...
    $CGI::Session::Driver::file::FileName = &quot;%s.dat&quot;;
    $s = CGI::Session-&gt;new();
</pre>
<p>For backwards compatibility with 3.x, you can also use the variable name $CGI::Session::File::FileName, which will override the one above.</p> <h3>DRIVER ARGUMENTS</h3>
<p>If you wish to specify a session directory, use the <b>Directory</b> option, which denotes location of the directory where session ids are to be kept. If <b>Directory</b> is not set, defaults to whatever File::Spec-&gt;<b>tmpdir()</b> returns. So all the three lines in the SYNOPSIS section of this manual produce the same result on a UNIX machine.</p>
<p>If specified <b>Directory</b> does not exist, all necessary directory hierarchy will be created.</p>
<p>By default, sessions are created with a umask of 0660. If you wish to change the umask for a session, pass a <b>UMask</b> option with an octal representation of the umask you would like for said session.</p> <h2>NOTES</h2>
<p>If your OS doesn't support flock, you should understand the risks of going without locking the session files. Since sessions tend to be used in environments where race conditions may occur due to concurrent access of files by different processes, locking tends to be seen as a good and very necessary thing. If you still want to use this driver but don't want flock, set $CGI::Session::Driver::file::NoFlock to 1 or pass &quot;NoFlock =&gt; 1&quot; and this driver will operate without locks.</p> <h2>LICENSING</h2>
<p>For support and licensing see CGI::Session</p>
