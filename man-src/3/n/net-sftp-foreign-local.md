---
title: "Net::SFTP::Foreign::Local(3)"
name: "net-sftp-foreign-local"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sftp-foreign-local/"
description: "Net::SFTP::Foreign::Local – access local file system through Net::SFTP::Foreign API."
---

<p>Net::SFTP::Foreign::Local – access local file system through Net::SFTP::Foreign API.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $localfs = Net::SFTP::Foreign::Local-&gt;new;
    my @find = $localfs-&gt;find('.', no_wanted =&gt; qr/(?:\/|^).svn/);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a partial implementation of the Net::SFTP::Foreign interface for the local filesystem.</p>
<p>The methods currently implemented are: &quot;stat&quot;, &quot;lstat&quot;, &quot;ls&quot; and &quot;find&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006 Salvador Fandiño.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
