---
title: "Apache::Session::Store::File(3)"
name: "apache-session-store-file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-store-file/"
description: "Apache::Session::Store::File – Store persistent data on the filesystem"
---

<p>Apache::Session::Store::File – Store persistent data on the filesystem</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Store::File;
 my $store = Apache::Session::Store::File-&gt;new;
 $store-&gt;insert($ref);
 $store-&gt;update($ref);
 $store-&gt;materialize($ref);
 $store-&gt;remove($ref);</code></pre><h2>DESCRIPTION</h2>
<p>This module fulfills the storage interface of Apache::Session. The serialized objects are stored in files on your filesystem.</p> <h2>OPTIONS</h2>
<p>This module requires one argument in the usual Apache::Session style. The name of the option is Directory, and the value is the full path of the directory where you wish to place the files. Example</p>

<pre> tie %s, 'Apache::Session::File', undef,
    {Directory =&gt; '/tmp/sessions'};
</pre> <h2>NOTES</h2>
<p>All session objects are stored in the same directory. Some filesystems, such as Linux's ext2fs, have O(n) performance where n is the number of files in a directory. Other filesystems, like Sun's UFS, and Linux's reiserfs, do not have this problem. You should consider your filesystem's performance before using this module to store many objects.</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
