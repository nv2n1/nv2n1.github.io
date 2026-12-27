---
title: "Sys::Hostname(3)"
name: "sys-hostname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-hostname/"
description: "Sys::Hostname – Try every conceivable way to get hostname"
---

<p>Sys::Hostname – Try every conceivable way to get hostname</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sys::Hostname;
    my $host = hostname;</code></pre><h2>DESCRIPTION</h2>
<p>Attempts several methods of getting the system hostname and then caches the result. It tries the first available of the C library's <b>gethostname()</b>, `$Config{aphostname}`, <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2), syscall(SYS_gethostname), `hostname`, `uname -n`, and the file <i>/com/host</i>. If all that fails it &quot;croak&quot;s.</p>
<p>All NULs, returns, and newlines are removed from the result.</p> <h2>AUTHOR</h2>
<p>David Sundstrom &lt;<i>sunds@asictest.sc.ti.com</i>&gt;</p>
<p>Texas Instruments</p>
<p>XS code added by Greg Bacon &lt;<i>gbacon@cs.uah.edu</i>&gt;</p>
