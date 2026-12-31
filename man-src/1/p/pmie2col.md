---

title: "pmie2col(1)"
name: "pmie2col"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmie2col/"
description: "pmie2col – convert pmie output to multi-column format"
---

<p><b>pmie2col</b> - convert pmie output to multi-column format</p> <h2>SYNOPSIS</h2>
<pre><code>pmie2col [-?] [-d delimiter] [-p precision] [-w width]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmie2col</b> is a simple tool that converts output from <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) into regular column format. Each column is 7 characters wide (by default, may be changed with the <b>-w</b> option) with a single space between columns. That single space can be substituted with an alternate delimiter using the <b>-d</b> option (this is useful for importing the data into a spreadsheet, for example).</p>
<p>The precision of the tabulated values from <b>pmie</b> can be specified with the <b>-p</b> option (default is 2 decimal places). This option can and will override any width setting in order to present the requested precision.</p>
<p>The <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) configuration must follow these rules:</p>
<dl> 
<dt>(1)</dt> 
<dd>Each <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) expression is of the form ``NAME = expr;''. NAME will be used as the column heading, and must contain no white space, although special characters can be escaped by enclosing NAME in single quotes.</dd> 
<dt>(2)</dt> 
<dd>The ``expr'' must be a valid <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) expression that produces a singular value.</dd>
</dl>
<p>In addition, <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) must be run with the <b>-v</b> command line option.</p>
<p>It is also possible to use the <b>-e</b> command line to <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) and output lines will be prefixed by a timestamp.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-d</b> <i>char</i>, <b>--delimiter</b>=<i>char</i></dt> 
<dd>Use <i>char</i> as output delimiter.</dd> 
<dt><b>-p</b> <i>N</i>, <b>--precision</b>=<i>N</i></dt> 
<dd>Use <i>n</i> as output floating point precision.</dd> 
<dt><b>-w</b> <i>N</i>, <b>--width</b>=<i>N</i></dt> 
<dd>Use <i>n</i> as output column width.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Given this <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) configuration file <i>(config)</i>: <br/>
</p>

<pre>loadav = kernel.all.load #'1 minute';
'%usr' = kernel.all.cpu.user;
'%sys' = kernel.all.cpu.sys;
'%wio' = kernel.all.cpu.wait.total;
'%idle' = kernel.all.cpu.idle;
'max-iops' = max_inst(disk.dev.total);</pre>
<p> <br/> Then this command pipeline: <br/>
</p>

<pre>$ pmie -v -t 5 &lt;config | pmie2col -w 8</pre>
<p> <br/> Produces output like this: <br/>
</p>

<pre>   loadav     %usr     %sys     %wio    %idle max-iops
     0.21        ?        ?        ?        ?        ?
     0.36     0.49     0.03     0.18     0.29    25.40
     0.49     0.41     0.10     0.36     0.13    51.00
     0.69     0.49     0.10     0.05     0.37    43.20
     0.71     0.39     0.08     0.04     0.49    14.00
     0.83     0.63     0.15     0.00     0.21    32.30
     1.09     0.60     0.02     0.10     0.27    47.00
     0.92     0.01     0.00     0.00     0.99     2.40</pre>
 <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) and <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1).</p>
