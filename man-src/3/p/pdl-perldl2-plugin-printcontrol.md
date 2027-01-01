---
title: "PDL::Perldl2::Plugin::PrintControl(3)"
name: "pdl-perldl2-plugin-printcontrol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-perldl2-plugin-printcontrol/"
description: "PDL::Perldl2::Plugin::PrintControl – disable default print output"
---

<p>PDL::Perldl2::Plugin::PrintControl – disable default print output</p> <h2>SYNOPSIS</h2>
<pre><code>  pdl&gt; $x = 3;
  3
  pdl&gt; $_REPL-&gt;load_plugin('PDL::Perldl2::Plugin::PrintControl');
  pdl&gt; $x;
  pdl&gt; $_REPL-&gt;print_by_default(1);
  1
  pdl&gt; $x;
  3</code></pre><h2>DESCRIPTION</h2>
<p>By default the Devel::REPL always prints the results of its evaluation. This is fine for small objects but for things like large data objects (e.g. a 100x100 matrix in PDL) the result can be hundreds of lines of output for each command.</p>
<p>This plugin disables the default print output and adds an attribute with accessor method &quot;print_by_default&quot; which can be used to toggle the print default on or off.</p> <h2>METHODS</h2> <h3>print_by_default</h3>
<p>By default, the &quot;PrintControl&quot; plugin sets &quot;print_by_default&quot; to 0 (false), which disables automatic printing of results. Call the print_by_default accessor with a 1 (true value) to enable default printing.</p> <h3>do_print</h3>
<p>This is a convenience accessor for the print_by_default attribute. If you call this method without a value, it toggles the current setting. Otherwise, it just sets print_by_default to the value.</p>
<p>It is also available in the &quot;pdl2&quot; shell as the do_print sub with the same operation but with an implicit use of $_REPL.</p> <h2>SEE ALSO</h2>
<p>&quot;Devel::REPL&quot;</p> <h2>AUTHOR</h2>
<p>Chris Marshall, &quot;&lt;chm at cpan dot org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Christopher Marshall</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
