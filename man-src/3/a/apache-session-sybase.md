---
title: "Apache::Session::Sybase(3)"
name: "apache-session-sybase"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-sybase/"
description: "Apache::Session::Sybase – An implementation of Apache::Session"
---

<p>Apache::Session::Sybase – An implementation of Apache::Session</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Sybase;
 # if you want Apache::Session to open new DB handles:
 tie %hash, 'Apache::Session::Sybase', $id, {
    DataSource =&gt; 'dbi:Sybase:database=sessions;server=SYBASE',
    UserName   =&gt; $db_user,
    Password   =&gt; $db_pass,
    Commit     =&gt; 1,
 };
 # or, if your handle is already opened:
 tie %hash, 'Apache::Session::Sybase', $id, {
    Handle     =&gt; $dbh,
    Commit     =&gt; 0,    
 };</code></pre><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session. It uses the Sybase backing store and the Null locking scheme. See the example, and the documentation for Apache::Session::Store::Sybase (also for the parameters that get passed to the backing store along with the schema necessary to save the sessions) and Apache::Session::Lock::Null for more details.</p> <h2>AUTHOR</h2>
<p>This module was based on Apache::Session::MySQL which was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;; it was modified by Chris Winters &lt;chris@cwinters.com&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
