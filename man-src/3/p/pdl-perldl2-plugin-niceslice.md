---
title: "PDL::Perldl2::Plugin::NiceSlice(3)"
name: "pdl-perldl2-plugin-niceslice"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-perldl2-plugin-niceslice/"
description: "PDL::Perldl2::Plugin::NiceSlice – enable PDL NiceSlice syntax"
---

<p>PDL::Perldl2::Plugin::NiceSlice – enable PDL NiceSlice syntax</p> <h2>DESCRIPTION</h2>
<p>This plugin enables one to use the PDL::NiceSlice syntax in an instance of &quot;Devel::REPL&quot; such as the new Perldl2 shell, &quot;pdl2&quot;. Without the plugin, array slicing looks like this:</p>

<pre>  pdl&gt; use PDL;
  
  pdl&gt; $x = sequence(10);
  $PDL1 = [0 1 2 3 4 5 6 7 8 9];
  
  pdl&gt; $x-&gt;slice(&quot;2:9:2&quot;);
  $PDL1 = [2 4 6 8];
</pre>
<p>After the NiceSlice plugin has been loaded, you can use this:</p>

<pre>  pdl&gt; $x(2:9:2)
  $PDL1 = [2 4 6 8];
</pre> <h2>CAVEATS</h2>
<p>&quot;PDL::NiceSlice&quot; uses Perl source preprocessing. If you need 100% pure Perl compatibility, use the slice method instead.</p> <h2>SEE ALSO</h2>
<p>&quot;PDL::NiceSlice&quot;, &quot;Devel::REPL&quot;, &quot;PDL::Perldl&quot;</p> <h2>AUTHOR</h2>
<p>Chris Marshall, &quot;&lt;chm at cpan dot org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Christopher Marshall</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
