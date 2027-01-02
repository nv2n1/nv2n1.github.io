---
title: "Net::INET6Glue::FTP(3)"
name: "net-inet6glue-ftp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-inet6glue-ftp/"
description: "Net::INET6Glue::FTP – adds IPv6 support to Net::FTP by hotpatching"
---

<p>Net::INET6Glue::FTP – adds IPv6 support to Net::FTP by hotpatching</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::INET6Glue::FTP;
 use Net::FTP;
 my $ftp = Net::FTP-&gt;new( '::1' );
 $ftp-&gt;login(...)</code></pre><h2>DESCRIPTION</h2>
<p>This module adds support for IPv6 by hotpatching support for EPRT and EPSV commands into Net::FTP and hotpatching <b>pasv</b>, <b>port</b> and <b>_dataconn</b> methods to make use of EPRT and EPSV on IPv6 connections.</p>
<p>It also includes Net::INET6Glue::INET_is_INET6 to make the Net::FTP sockets IPv6 capable.</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2008..2014, Steffen Ullrich. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
