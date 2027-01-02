---
title: "Run::Parts::Perl(3)"
name: "run-parts-perl"
section: "3"
letter: "r"
url: "/docs/linux/man/3-run-parts-perl/"
description: "Run::Parts::Perl – Pure Perl implementation of Debian's run-parts tool"
---

<p>Run::Parts::Perl – Pure Perl implementation of Debian's run-parts tool</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<p>Pure Perl reimplementation of basic functionality of Debian's <a href="/docs/linux/man/8-run-parts/">run-parts</a>(8) tool.</p><p><a href="/docs/linux/man/8-run-parts/">run-parts</a>(8) runs all the executable files named within constraints described below, found in the given directory. Other files and directories are silently ignored.</p><p>Additionally it can just print the names of the all matching files (not limited to executables, but ignores blacklisted files like e.g. backup files), but don't actually run them.</p><p>This is useful when functionality or configuration is split over multiple files in one directory.</p><p>This module is not thought to be used directly and its interface may change. See Run::Parts for a stable user interface.</p><h2>FILE NAME CONSTRAINTS</h2>
<p>On unix-ish operating systems, the file name (but not the path) must match ^[-A-Za-z0-9_]+$, i.e. may not contain a dot.</p>
<p>On dos-ish operating systems, the file name without suffix must match ^[-A-Za-z0-9_]+$, i.e. may not contain a dot. The suffix may contain alphanumeric characters and is not mandatory. The full regular expression the file name including the suffix must match is ^[-A-Za-z0-9_]+(\.[A-Za-z0-9]+)?$.</p>
<p>Debian's <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8) tool also offers to use alternative regular expressions as file name constraints. This is not yet implemented in Run::Parts::Perl.</p> <h2>METHODS</h2> <h3>new (Constructor)</h3>
<p>Creates a new Run::Parts object. Takes one parameter, the directory on which run-parts should work.</p> <h3>run_parts_command</h3>
<p>Executes the given action with the given parameters</p> <h3>list</h3>
<p>Lists all relevant files in the given directory. Equivalent to &quot;run-parts --list&quot;. Returns an array.</p> <h3>test</h3>
<p>Lists all relevant executables in the given directory. Equivalent to &quot;run-parts --tests&quot;. Returns an array.</p> <h3>run</h3>
<p>Executes all relevant executables in the given directory. Equivalent to &quot;run-parts --tests&quot;. Returns an array.</p> <h2>INTERNAL FUNCTIONS</h2> <h3>dosish</h3>
<p>Returns true if ran on a dos-ish platform, i.e. MS-DOS, Windows or OS/2.</p> <h2>SEE ALSO</h2>
<p>Run::Parts, <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8)</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-run-parts at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Run-Parts&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Axel Beckert &lt;abe@deuxchevaux.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Axel Beckert.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
