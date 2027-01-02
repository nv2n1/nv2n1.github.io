---
title: "Apache::Session::Flex(3)"
name: "apache-session-flex"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-flex/"
description: "Apache::Session::Flex – Specify everything at runtime"
---

<p>Apache::Session::Flex – Specify everything at runtime</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Flex;
 tie %hash, 'Apache::Session::Flex', $id, {
    Store     =&gt; 'DB_File',
    Lock      =&gt; 'Null',
    Generate  =&gt; 'MD5',
    Serialize =&gt; 'Storable'
 };
 # or
 tie %hash, 'Apache::Session::Flex', $id, {
    Store     =&gt; 'Postgres',
    Lock      =&gt; 'Null',
    Generate  =&gt; 'MD5',
    Serialize =&gt; 'Base64'
 };
 # you decide!</code></pre><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session. Unlike other implementations, it allows you to specify the backing store, locking scheme, ID generator, and data serializer at runtime. You do this by passing arguments in the usual Apache::Session style (see SYNOPSIS). You may use any of the modules included in this distribution, or a module of your own making. If you wish to use a module of your own making, you should make sure that it is available under the Apache::Session package namespace.</p> <h2>USAGE</h2>
<p>You pass the modules you want to use as arguments to the constructor. The Apache::Session::Whatever part is appended for you: you should not supply it. For example, if you wanted to use MySQL as the backing store, you should give the argument &quot;Store =&quot; 'MySQL'&gt;, and not &quot;Store =&quot; 'Apache::Session::Store::MySQL'&gt;. There are four modules that you need to specify. Store is the backing store to use. Lock is the locking scheme. Generate is the ID generation module. Serialize is the data serialization module.</p>
<p>There are many modules included in this distribution. For each role, they are:</p>

<pre> Store:
    MySQL
    Postgres
    DB_File
    File
 Lock:
    Null
    MySQL
    Semaphore
 Generate:
    MD5
 Serialize:
    Storable
    Base64
    UUEncode
</pre>
<p>In addition to the arguments needed by this module, you must provide whatever arguments are expected by the backing store and lock manager that you are using. Please see the documentation for those modules.</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::File, Apache::Session::DB_File, Apache::Session::MySQL, Apache::Session::Postgres, Apache::Session</p>
