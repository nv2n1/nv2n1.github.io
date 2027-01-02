---
title: "CLI::Simple::Utils(3)"
name: "cli-simple-utils"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-simple-utils/"
description: "CLI::Simple::Utils – Utilities that might be useful when writing command line scripts."
---

<pre> CLI::Simple::Utils - Useful utility functions for CLI::Simple-based applications
</pre> <h2>SYNOPSIS</h2>
<pre><code> CLI::Simple::Utils qw(choose);</code></pre><h2>DESCRIPTION</h2>
<p>Utilities that might be useful when writing command line scripts.</p> <h2>METHODS AND SUBROUTINES</h2> <h3>choose</h3>
<p>An anonymous subroutine disguising as a block level internal subroutine (of sorts). Use when a ternary or a cascading if/else block just seems wrong.</p>

<pre> choose {
   return &quot;foo&quot;
     if $bar;
   return &quot;bar&quot;
     if $foo;
 };
</pre> <h3>dmp</h3>
<pre> dmp this =&gt; $this, that =&gt; $that;
</pre>
<p>Shortcut for:</p>

<pre> print {*STDERR} Dumper([this =&gt; $this, that =&gt; $that]);
</pre> <h3>slurp_json</h3>
<pre> slurp_json($file)
</pre>
<p>Returns a Perl object from a presumably JSON encoded file.</p> <h3>slurp</h3>
<pre> slurp(file)
</pre>
<p>Return the entire contents of a file.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See &lt;https://dev.perl.org/licenses/&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Rob Lauer - &lt;rlauer@treasurersbriefcase.com&gt;</p> <h2>SEE ALSO</h2>
<p>CLI::Simple</p>
