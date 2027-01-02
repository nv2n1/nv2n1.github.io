---
title: "Apache::Session::Store::MongoDB(3)"
name: "apache-session-store-mongodb"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-store-mongodb/"
description: "Apache::Session::MongoDB – An implementation of Apache::Session"
---

<p>Apache::Session::MongoDB – An implementation of Apache::Session</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::MondoDB;
 
 # Using localhost server
 tie %hash, 'Apache::Session::MongoDB', $id, {};
  
 # Example with default values
 tie %hash, 'Apache::Session::MongoDB', $id, {
    host       =&gt; 'locahost:27017',
    db_name    =&gt; 'sessions',
    collection =&gt; 'sessions',
 };</code></pre><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session. It uses the MongoDB backing store and no locking.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::MongoDB, Apache::Session</p> <h2>AUTHOR</h2>
<p>Xavier Guimard, &lt;x.guimard@free.fr&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2016 by Xavier Guimard, &lt;x.guimard@free.fr&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
