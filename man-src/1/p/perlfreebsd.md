---

title: "perlfreebsd(1)"
name: "perlfreebsd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlfreebsd/"
description: "perlfreebsd – Perl version 5 on FreeBSD systems"
---

<p>perlfreebsd – Perl version 5 on FreeBSD systems</p> <h2>DESCRIPTION</h2>
<p>This document describes various features of FreeBSD that will affect how Perl version 5 (hereafter just Perl) is compiled and/or runs.</p> <h3>FreeBSD core dumps from readdir_r with ithreads</h3>
<p>When perl is configured to use ithreads, it will use re-entrant library calls in preference to non-re-entrant versions. There is a bug in FreeBSD's &quot;readdir_r&quot; function in versions 4.5 and earlier that can cause a SEGV when reading large directories. A patch for FreeBSD libc is available (see &lt;https://bugs.freebsd.org/bugzilla/show_bug.cgi?id=30631&gt;) which has been integrated into FreeBSD 4.6.</p> <h3>$^X doesn't always contain a full path in FreeBSD</h3>
<p>perl sets $^X where possible to a full path by asking the operating system. On FreeBSD the full path of the perl interpreter is found by using &quot;sysctl&quot; with &quot;KERN_PROC_PATHNAME&quot; if that is supported, else by reading the symlink <i>/proc/curproc/file</i>. FreeBSD 7 and earlier has a bug where either approach sometimes returns an incorrect value (see &lt;https://bugs.freebsd.org/bugzilla/show_bug.cgi?id=35703&gt;). In these cases perl will fall back to the old behaviour of using C's &quot;argv[0]&quot; value for $^X.</p> <h2>AUTHOR</h2>
<p>Nicholas Clark &lt;nick@ccl4.org&gt;, collating wisdom supplied by Slaven Rezic and Tim Bunce.</p>
<p>Please report any errors, updates, or suggestions to &lt;https://github.com/Perl/perl5/issues&gt;.</p>
