---
title: "SHARYANTO::Log::Util(3)"
name: "sharyanto-log-util"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sharyanto-log-util/"
description: "SHARYANTO::Log::Util – Log-related utilities"
---

<p>SHARYANTO::Log::Util – Log-related utilities</p> <h2>VERSION</h2>
<p>This document describes version 0.77 of SHARYANTO::Log::Util (from Perl distribution SHARYANTO-Utils), released on 2015-09-04.</p> <h2>SYNOPSIS</h2>
<pre><code> use SHARYANTO::Log::Util qw(@log_levels $log_levels_re);</code></pre> <h2>VARIABLES</h2>
<p>None are exported by default, but they are exportable.</p> <h3>@log_levels</h3>
<p>Contains log levels, from lowest to highest. Currently these are:</p>

<pre> (qw/trace debug info warn error fatal/)
</pre>
<p>They can be used as method names to Log::Any ($log-&gt;debug, $log-&gt;warn, etc).</p> <h3>$log_levels_re</h3>
<p>Contains regular expression to check valid log levels.</p> <h2>SEE ALSO</h2>
<p>SHARYANTO</p>
<p>Log::Any</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/SHARYANTO-Utils&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-SHARYANTO-Utils&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=SHARYANTO-Utils&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
