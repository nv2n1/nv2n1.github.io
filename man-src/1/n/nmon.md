---
title: "nmon(1)"
name: "nmon"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nmon/"
description: "nmon – systems administrator, tuner, benchmark tool."
---

<p>nmon – systems administrator, tuner, benchmark tool.</p> <h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>nmon</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>nmon</b> is is a systems administrator, tuner, benchmark tool. It can display the CPU, memory, network, disks (mini graphs or numbers), file systems, NFS, top processes, resources (Linux version &amp; processors) and on Power micro-partition information.</p> <h2>OPTIONS</h2>
<p><b>nmon</b> follow the usual GNU command line syntax, with long options starting with two dashes (`-'). nmon [-h] [-s &lt;seconds&gt;] [-c &lt;count&gt;] [-f <b>-d</b> &lt;disks&gt; <b>-t</b> <b>-r</b> &lt;name&gt;] [-x] A summary of options is included below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>FULL help information</dd>
<dd>Interactive-Mode: read startup banner and type: &quot;h&quot; once it is running For Data-Collect-Mode (<b>-f</b>)</dd></dl>
<dl> 
<dt><b>-f</b> spreadsheet output format [note: default <b>-s300</b> <b>-c288]</b></dt> 
<dd>optional</dd> 
<dt><b>-s</b> &lt;seconds&gt; between refreshing the screen [default 2]</dt> 
 
<dt><b>-c</b> &lt;number&gt; of refreshes [default millions]</dt> 
 
<dt><b>-d</b> &lt;disks&gt; to increase the number of disks [default 256]</dt> 
 
<dt><b>-t</b> spreadsheet includes top processes</dt> 
 
<dt><b>-x</b> capacity planning (15 min for 1 day = <b>-fdt</b> <b>-s</b> 900 <b>-c</b> 96)</dt> 

</dl> <h2>AUTHOR</h2>
<p>nmon was written by Nigel Griffiths &lt;nag@uk.ibm.com&gt;</p>
<p>This manual page was written by Giuseppe Iuculano &lt;giuseppe@iuculano.it&gt;, for the Debian project (but may be used by others).</p>
