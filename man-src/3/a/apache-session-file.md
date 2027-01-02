---
title: "Apache::Session::File(3)"
name: "apache-session-file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-file/"
description: "Apache::Session::File – An implementation of Apache::Session"
---

<p>Apache::Session::File – An implementation of Apache::Session</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::File;
 tie %hash, 'Apache::Session::File', $id, {
    Directory =&gt; '/tmp/sessions',
    LockDirectory   =&gt; '/var/lock/sessions',
 };</code></pre><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session. It uses the File backing store and the File locking scheme. You must specify the directory for the object store and the directory for locking in arguments to the constructor. See the example, and the documentation for Apache::Session::Store::File and Apache::Session::Lock::File.</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::DB_File, Apache::Session::Flex, Apache::Session::MySQL, Apache::Session::Postgres, Apache::Session</p>
