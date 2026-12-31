---
title: "amtoc(8)"
name: "amtoc"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amtoc/"
description: "amtoc – generate TOC (Table Of Contents) for an Amanda run"
---

<p>amtoc – generate TOC (Table Of Contents) for an Amanda run</p> <h2>SYNOPSIS</h2>
<pre><code>amtoc [-a] [-i] [-t] [-f file] [-s subs] [-w] [--] logfile</code></pre><h2>DESCRIPTION</h2>
<p><i>Amtoc</i> generates a table of contents for an Amanda run. It's a perl script (if you don't have perl, install it first!).</p> <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p>The output file name will be <i>label-of-the-tape</i>.toc in the same directory as <i>logfile</i>.</p>
<p><b>-i</b></p>
<p>Display help about <b>amtoc</b>.</p>
<p><b>-t</b></p>
<p>Generate the output in tabular form.</p>
<p><b>-f file</b></p>
<p>Write the output to a file ('-' for stdout).</p>
<p><b>-s subs</b></p>
<p>Evaluate the output file name from <i>subs</i>, with $_ set to <i>label-of-the-tape</i>. The <b>-a</b> option is equivalent to <b>-s</b> <i>'s/$_/.toc/'</i>.</p>
<p><b>-w</b></p>
<p>Separate tapes with form-feeds and display blank lines before totals.</p>
<p><b>--</b></p>
<p>Marks the last option so the next parameter is the <i>logfile</i>.</p>
<p><b>logfile</b></p>
<p>(use '-' for stdin)</p> <h2>OUTPUT FORMAT</h2>
<p>The standard output has five fields separated by two spaces:</p>
<pre>#  Server:/partition  date  level  size[Kb]
0  daily-05:  19991005  -  -
1  cuisun15:/cuisun15/home  19991005  1  96
2  cuinfs:/export/dentiste  19991005  1  96
  ...
103  cuisg11:/  19991005  0  4139136
103  total:  -  -  16716288</pre>
<p>In tabular format (-t), this would look like:</p>
<pre>  #  Server:/partition           date      lev  size[Kb]
  0  daily-05:                   19991005    -         -
  1  cuisun15:/cuisun15/home     19991005    1        96
  2  cuinfs:/export/dentiste     19991005    1        96
  ...
103  cuisg11:/                   19991005    0   4139136
103  total:                      -           -  16716288</pre> <h2>USAGE</h2>
<p>The easiest way to use it is to run <b>amtoc</b> right after <i>amdump</i> in the <i>cron job:</i></p>
<pre>amdump daily ; logdir=`amgetconf daily logdir` ; log=`ls -1t $logdir/log.*.[0-9] | head -1` ; amtoc -a $log</pre>
<p>which will generate /usr/local/etc/amanda//daily/<i>tape_label</i>.toc. You may also want to call <b>amtoc</b> after an <i>amflush</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8), <b><a href="/docs/linux/man/8-amflush/">amflush</a></b>(8), <b><a href="/docs/linux/man/8-amgetconf/">amgetconf</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Nicolas Mayencourt</b> &lt;Nicolas.Mayencourt@cui.unige.ch&gt;</p>
<p>University of Geneva/Switzerland</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
