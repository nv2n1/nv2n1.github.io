---
title: "Ace::Browser::LocalSiteDefs(3)"
name: "ace-browser-localsitedefs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-browser-localsitedefs/"
description: "Ace::Browser::LocalSiteDefs – Master Configuration file for AceBrowser"
---

<p>Ace::Browser::LocalSiteDefs – Master Configuration file for AceBrowser</p> <h2>SYNOPSIS</h2>
<pre><code> use Ace::Browser::LocalSiteDefs qw(  );</code></pre><h2>DESCRIPTION</h2>
<p>This file, which is created at install time, defines three exportable variables:</p>

<pre>    Location of the directory that hold's AceBrowser's database-specific
              configuration files, e.g. /usr/local/apache/conf/ace/
    Location of AceBrowser's HTML files and images, e.g. ~www/htdocs/ace/
     Location of AceBrowser's CGI scripts, e.g. ~www/cgi-bin/ace/
</pre> <h2>SEE ALSO</h2>
<p>Ace</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;</p>
<p>Copyright (c) 1997-1998 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
