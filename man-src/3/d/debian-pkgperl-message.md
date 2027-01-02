---
title: "Debian::PkgPerl::Message(3)"
name: "debian-pkgperl-message"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-pkgperl-message/"
description: "Debian::PkgPerl::Message – Builds messages to be forwarded."
---

<p>Debian::PkgPerl::Message – Builds messages to be forwarded.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Debian::PkgPerl::Message;
    my $msg = Debian::PkgPerl::Message-&gt;new();
    my $subject = $msg-&gt;get_subject();
    my $body = $msg-&gt;prepare_body();
    $msg-&gt;send_by_mail();</code></pre><h2>DESCRIPTION</h2>
<p>Helper class that builds different kind of messages to be forwarded upstream. They may be delivered by mail or comments on a bug tracker.</p> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright 2016 Alex Muntada.</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
