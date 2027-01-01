---

title: "pdl2(1)"
name: "pdl2"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdl2/"
description: "pdl2 – Simple shell (version 2) for PDL"
---

<p>pdl2 – Simple shell (version 2) for PDL</p> <h2>SYNOPSIS</h2>
<p>Use PDL interactively:</p><pre><code>  %&gt; pdl2
  pdl&gt; $x = sequence(10)  # or any other perl or PDL command
  pdl&gt; print "\$x = $x\n";
  $x = [0 1 2 3 4 5 6 7 8 9]
  pdl&gt; with_time { print +($A-&gt;matmult($B))-&gt;info, "\n" } for 1..5;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;pdl2&quot; program, also known as the Perldl2 shell, is a second generation version of the original &quot;perldl&quot; interactive PDL shell. It attempts to be backward compatible in usage while providing improved features, better support for Perl syntax, and an more easily extended framework based on the Devel::REPL shell.</p>
<p>If you have Devel::REPL version 1.003011 or later, then &quot;pdl2&quot; will start with full functionality. If Devel::REPL is not installed or found then &quot;pdl2&quot; will print a warning and run the legacy &quot;perldl&quot; shell command instead.</p>
<p>By default, command lines beginning with the default prompt of either &quot;pdl2&quot; or &quot;perldl&quot; (one of 'pdl&gt; ', 'PDL&gt; ', or 'perldl&gt; ') will have the prefix string and surrounding whitespace stripped. This allows for easy cut-and-paste from sample PDL shell sessions or other examples into another PDL shell session.</p>
<p>For shell-like &quot;Ctrl-C&quot; handling, you need Sys::SigAction installed.</p> <h2>FUNCTIONS</h2> <h3>do_print</h3>
<p>Toggle print-by-default on and off (default value: off)</p>
<p>By default, &quot;pdl2&quot; does not print the results of operations since the results can be very large (e.g., a small 640x480 RGBA image is still more than 1_000_000 elements). However, for experimenting and debugging more complex structures, it helps to see the results of <i>every</i> operation. The &quot;do_print&quot; routine allows you to toggle between the default &quot;quiet&quot; operation and a full Read, Evaluate, Loop style.</p>

<pre>  pdl&gt; $x = pdl(3,2)
  pdl&gt; do_print
  1
  pdl&gt; $x = pdl(3,2)
  $PDL1 = [3 2];
  pdl&gt; do_print
  pdl&gt; $x = pdl(3,2)
</pre> <h2>VARIABLES</h2>
<dl> 
<dt>$PDL::toolongtoprint</dt> 
<dd>The maximal size pdls to print (defaults to 10000 elements). This is not just a &quot;perldl&quot; or &quot;pdl2&quot; variable but it is something that is usually needed in an interactive debugging session.</dd>
</dl> <h2>SEE ALSO</h2>
<p>perldl, Devel::REPL</p>
