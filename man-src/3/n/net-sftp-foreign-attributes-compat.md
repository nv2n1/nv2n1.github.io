---
title: "Net::SFTP::Foreign::Attributes::Compat(3)"
name: "net-sftp-foreign-attributes-compat"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sftp-foreign-attributes-compat/"
description: "Net::SFTP::Foreign::Attributes::Compat – adapter for Net::SFTP::Attributes compatibility"
---

<p>Net::SFTP::Foreign::Attributes::Compat – adapter for Net::SFTP::Attributes compatibility</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SFTP::Foreign::Attributes::Compat;
    my $attrs = Net::SFTP::Foreign::Attributes-&gt;new(Stat =&gt; [ stat "foo" ]);
    my $size = $attrs-&gt;size;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a wrapper for Net::SFTP::Foreign::Attributes exposing an API compatible to Net::SFTP::Attributes.</p> <h2>AUTHOR &amp; COPYRIGHTS</h2>
<p>Please see the Net::SFTP::Foreign manpage for author, copyright, and license information.</p>
