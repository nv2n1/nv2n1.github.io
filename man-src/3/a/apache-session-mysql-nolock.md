---
title: "Apache::Session::MySQL::NoLock(3)"
name: "apache-session-mysql-nolock"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-mysql-nolock/"
description: "Apache::Session::MySQL::NoLock – An implementation of Apache::Session::MySQL without locking"
---

<p>Apache::Session::MySQL::NoLock – An implementation of Apache::Session::MySQL without locking</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::MySQL::NoLock;
 #if you want Apache::Session to open new DB handles:
 tie %hash, 'Apache::Session::MySQL::NoLock', $id, {
    DataSource =&gt; 'dbi:mysql:sessions',
    UserName =&gt; $db_user,
    Password =&gt; $db_pass,
 };
 #or, if your handles are already opened:
 tie %hash, 'Apache::Session::MySQL::NoLock', $id, {
    Handle =&gt; $dbh,
 };
 To configure the non-locking session store in RT (what I use this module for),
 put the following into your C&lt;RT_SiteConfig.pm&gt; module:
    Set($WebSessionClass , 'Apache::Session::MySQL::NoLock');</code></pre><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session. It uses the MySQL backing store and the Null locking scheme. See the example, and the documentation for Apache::Session::Store::MySQL for more details.</p> <h2>WARNING</h2>
<p>This module explicitly <b>DOES NOT DO ANY LOCKING</b>. This can cause your session data to be overwritten or stale data to be read by subsequent requests.</p>
<p>This <b>CAN CAUSE LARGE PROBLEMS IN YOUR APPLICATION</b>.</p> <h2>AUTHOR</h2>
<p>This module was written by Tomas Doran &lt;bobtfish@bobtfish.net&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::MySQL, Apache::Session::Flex, Apache::Session</p>
