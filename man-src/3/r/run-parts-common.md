---
title: "Run::Parts::Common(3)"
name: "run-parts-common"
section: "3"
letter: "r"
url: "/docs/linux/man/3-run-parts-common/"
description: "Run::Parts::Common – Common helpers for Run::Parts and its backends"
---

<p>Run::Parts::Common – Common helpers for Run::Parts and its backends</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>Exports helper functions used by Run::Parts as well as its backends.</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>lines</h3>
<p>Gets an array of strings as parameter.</p>
<p>In scalar context returns a string with all lines concatenated. In array context it passes through the array.</p> <h3>chomped_lines</h3>
<p>Gets an array of strings as parameter and calls <b>chomp()</b> on it.</p>
<p>In scalar context returns a string with all lines concatenated. In array context it passes through the array.</p> <h2>SEE ALSO</h2>
<p>Run::Parts</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-run-parts at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Run-Parts&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Axel Beckert &lt;abe@deuxchevaux.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Axel Beckert.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
