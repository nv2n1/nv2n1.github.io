---
title: "scan-perl-prereqs(1)"
name: "scan-perl-prereqs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scan-perl-prereqs/"
description: "Perl::PrereqScanner::App – scan your working dir for likely prereqs"
---

<p>Perl::PrereqScanner::App – scan your working dir for likely prereqs</p> <h2>VERSION</h2>
<p>version 1.100</p> <h2>SYNOPSIS</h2>
<pre><code>    scan-perl-prereqs [--by-file] [--pretty] [DIRS | FILES]</code></pre><p>Directories are traversed with File::Find to collect all ".pl", ".pm", ".psgi" and ".t" files. If no directories or files are specified, the current working directory is scanned.</p><p>The default is to print a single combined list suitable for piping to "cpanm" or similar tools.</p><p>The "--by-file" switch will print results grouped by the files in which they were found.</p><p>The "--pretty" swith will print results in a more human-friendly format, with names and versions vertically aligned.</p><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Jerome Quelin</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
