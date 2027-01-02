---
title: "Apache::Session::Serialize::MongoDB(3)"
name: "apache-session-serialize-mongodb"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-serialize-mongodb/"
description: "Apache::Session::Serialize::MongoDB – Does nothing since MongoDB can store Perl objects;"
---

<p>Apache::Session::Serialize::MongoDB – Does nothing since MongoDB can store Perl objects;</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::MongoDB;
 
 tie %hash, 'Apache::Session::MongoDB', $id, {};</code></pre><h2>DESCRIPTION</h2>
<p>This module does nothing.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::MongoDB</p> <h2>AUTHOR</h2>
<p>Xavier Guimard, &lt;x.guimard@free.fr&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2016 by Xavier Guimard, &lt;x.guimard@free.fr&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
