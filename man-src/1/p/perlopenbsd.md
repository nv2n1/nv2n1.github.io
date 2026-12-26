---

title: "perlopenbsd(1)"
name: "perlopenbsd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlopenbsd/"
description: "perlopenbsd – Perl version 5 on OpenBSD systems"
---

<p>perlopenbsd – Perl version 5 on OpenBSD systems</p> <h2>DESCRIPTION</h2>
<p>This document describes various features of OpenBSD that will affect how Perl version 5 (hereafter just Perl) is compiled and/or runs.</p> <h3>OpenBSD core dumps from getprotobyname_r and getservbyname_r with ithreads</h3>
<p>When Perl is configured to use ithreads, it will use re-entrant library calls in preference to non-re-entrant versions. There is an incompatibility in OpenBSD's &quot;getprotobyname_r&quot; and &quot;getservbyname_r&quot; function in versions 3.7 and later that will cause a SEGV when called without doing a &quot;bzero&quot; on their return structs prior to calling these functions. Current Perl's should handle this problem correctly. Older threaded Perls (5.8.6 or earlier) will run into this problem. If you want to run a threaded Perl on OpenBSD 3.7 or higher, you will need to upgrade to at least Perl 5.8.7.</p> <h2>AUTHOR</h2>
<p>Steve Peters &lt;steve@fisharerojo.org&gt;</p>
<p>Please report any errors, updates, or suggestions to &lt;https://github.com/Perl/perl5/issues&gt;.</p>
