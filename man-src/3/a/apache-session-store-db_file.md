---
title: "Apache::Session::Store::DB_File(3)"
name: "apache-session-store-db_file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-store-db_file/"
description: "Apache::Session::Store::DB_File – Use DB_File to store persistent objects"
---

<p>Apache::Session::Store::DB_File – Use DB_File to store persistent objects</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Store::DB_File;
 my $store = new Apache::Session::Store::DB_File;
 $store-&gt;insert($ref);
 $store-&gt;update($ref);
 $store-&gt;materialize($ref);
 $store-&gt;remove($ref);</code></pre><h2>DESCRIPTION</h2>
<p>This module fulfills the storage interface of Apache::Session. The serialized objects are stored in a Berkeley DB file using the DB_File Perl module. If DB_File works on your platform, this module should also work.</p> <h2>OPTIONS</h2>
<p>This module requires one argument in the usual Apache::Session style. The name of the option is FileName, and the value is the full path of the database file to be used as the backing store. If the database file does not exist, it will be created. Example:</p>

<pre> tie %s, 'Apache::Session::DB_File', undef,
    {FileName =&gt; '/tmp/sessions'};
</pre> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session, DB_File</p>
