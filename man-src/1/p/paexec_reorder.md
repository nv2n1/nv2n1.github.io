---
title: "paexec_reorder(1)"
name: "paexec_reorder"
section: "1"
letter: "p"
url: "/docs/linux/man/1-paexec_reorder/"
description: "paexec_reorder – reorder sliced output of \"paexec -l\""
---

<p>paexec_reorder – reorder sliced output of &quot;paexec -l&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>paexec_reorder [OPTIONS] [files...]</code></pre><h2>DESCRIPTION</h2>
<p><b>paexec</b> with -l option produces a sliced output where results of different tasks are intermixed. The intent of <b>paexec_reorder</b> is to produce ordered output where results for all tasks follow each other without intermixing. It is strongly recommended to send output of &quot;<b>paexec</b> <i>-le</i>&quot; or &quot;<b>paexec</b> <i>-gle</i>&quot; to the input of <b>paexec_reorder</b>. Otherwise more memory or disk space for temporary files will be required.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help information.</dd> 
<dt><b>-M</b> <i>method</i></dt> 
<dd>If <i>method</i> is <i>m</i>, result is reordered in memory, this is the default. If it is <i>f</i>, temporary files are used for reordering. If <i>s</i>, <b><a href="/docs/linux/man/1-sort/">sort</a>(1)</b> command is used.</dd> 
<dt><b>-l</b></dt> 
<dd>Prepand output lines with the task number.</dd> 
<dt><b>-g</b></dt> 
<dd>By default output of &quot;<b>paexec</b> <i>-le</i>&quot; is expected on input. With <i>-g</i> option, output of &quot;<b>paexec</b> <i>-gle</i>&quot; is expected. In this case <b>paexec_reorder</b> will react on &quot;fatal&quot; <b>paexec's</b> keyword.</dd> 
<dt><b>-x</b></dt> 
<dd>If applied, output of &quot;<b>paexec</b> -le [-g] <i>-x</i>&quot; is expected on input. This option has higher priority than PAEXEC_EOT environment variable. Actually <b>-x</b> and <b>-y</b> are synonyms.</dd> 
<dt><b>-y</b></dt> 
<dd>If applied, output of &quot;<b>paexec</b> -le [-g] <i>-y</i>&quot; is expected on input. This option has higher priority than PAEXEC_EOT environment variable.</dd> 
<dt><b>-S</b></dt> 
<dd>Remove leading space character.</dd> 
<dt><b>-m</b> s=<i>success</i></dt> 
 
<dt><b>-m</b> f=<i>failure</i></dt> 
 
<dt><b>-m</b> F=<i>fatal</i></dt> 
 
<dt><b>-m</b> t=<i>eot</i></dt> 
<dd>Set alternative string for 'success', 'failure', 'fatal' and '' (end of task).</dd>
</dl> <h2>EXAMPLES</h2>
<pre> paexec -t '/usr/bin/ssh -x' -n 'host1 host2 host3' \
        -l -c ~/bin/complex_task | paexec_reorder
 paexec -gEI -lr -n 'host1 host2 host3' \
   -c command -t /usr/bin/rsh &lt; tasks.txt | paexec_reorder -lgS -Mf
 For other examples, see examples/ directory
</pre> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>TMPDIR</i></dt> 
<dd><b><i>tempnam</i></b><i>(3)</i> is used for creating temporary directory. See the appropriate man page.</dd> 
<dt><i>PAEXEC_EOT</i></dt> 
<dd>The same as in <b>paexec</b>.</dd>
</dl> <h2>BUGS/FEEDBACK</h2>
<p>Please send any comments, questions, bug reports etc. to me by e-mail or (even better) register them at sourceforge project home. Feature requests are also welcomed.</p> <h2>HOME</h2>
<p>&lt;http://sourceforge.net/projects/paexec&gt;</p> <h2>SEE ALSO <b>paexec</b>(1) <b><a href="/docs/linux/man/3-tempnam/">tempnam</a></b>(3)</h2>
