---
title: "URI::cpan::distfile(3)"
name: "uri-cpan-distfile"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-cpan-distfile/"
description: "URI::cpan::distfile – cpan:///distfile/AUTHOR/Dist-1.234.tar.gz"
---

<p>URI::cpan::distfile – cpan:///distfile/AUTHOR/Dist-1.234.tar.gz</p> <h2>VERSION</h2>
<p>version 1.009</p> <h2>SYNOPSIS</h2>
<pre><code>This URL refers to a file in an author directory on the CPAN, and expects the format AUTHOR/DISTFILE</code></pre><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p>  <h2>dist_name</h2>
<p>This returns the name of the dist, like <i>CGI.pm</i> or <i>Acme-Drunk</i>.</p> <h2>dist_version</h2>
<p>This returns the version of the dist, or undef if the version can't be found or is the string &quot;undef&quot;</p> <h2>dist_filepath</h2>
<p>This returns the path to the dist file. This is the whole URL after the &quot;distfile&quot; part.</p> <h2>author</h2>
<p>This returns the name of the author whose file is referred to.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
