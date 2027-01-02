---
title: "mdm.screen(1)"
name: "mdm-screen"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdm-screen/"
description: "mdm.screen – run a command under mdm-master"
---

<p>mdm.screen – run a command under mdm-master</p>
 <h2>SYNOPSIS</h2>
<pre><code>mdm.screen [-c iospec] [-n slaves] command</code></pre><h2>DESCRIPTION</h2>
<p><b>mdm.screen</b> runs <i>command</i> under <b>mdm-master</b> so that <b>mdm-run</b> commands in <i>command</i> can run in parallel.</p>
<p>This program is a part of the Middleman System (mdm).</p>
 <h2>OPTIONS</h2>
<p>The <b>mdm.screen</b> command has two optional options.</p>

<dl> 
<dt>-c iospec</dt> 
<dd>The iospec file (see below).  </dd> 
<dt>-n slaves</dt> 
<dd>The number of <b>mdm-slave</b> process to start (default 6).  </dd>
</dl> <h2>THE IOSPEC FILE</h2>
<p><b>mdm-master</b> uses the <i>iospec</i> file to decide whether two commands interfere with each other, and it only runs two commands at the same time if they do not interfere.</p>
<p>Each line of the <i>iospec</i> file specifies the I/O behavior of a program, unless the line starts with a '#' character, in which case the line is treated as comments and ignored. The format is as follows:</p>

<p><i>program spec spec ...</i></p>

<p><i>program</i> names the program whose behavior you are specifying. For each <i>spec</i> element, the first character indicates <i>usage</i>, and the remaining characters indicate <i>resource</i>.</p>
<p>A <i>resource</i> that starts with a '-' character represents the argument of the corresponding program option. A <i>resource</i> that is an empty string represents a program argument. A <i>resource</i> that is not empty and does not start with a '-' character represents the <i>resource</i> string itself.</p>
<p>A <i>usage</i> is typically an upper-case character. If two commands access the same resource with different <i>usage</i>, <b>mdm-master</b> will not run these two commands at the same time. Furthermore, if a command access a resource with ´W´ <i>usage</i>, <b>mdm-master</b> will not run it with any command that access the same resource in any way (including 'W'). There is a special case: if <i>usage</i> is '0' and <i>resource</i> starts with a '-' character, it means that the <i>resource</i> program option does not take any arguments.</p>
<p>All programs has an implicit <i>spec</i> 'Rglobal', so if you mark a program as 'Wglobal', it will not run while any other command is running.</p>
<p>Here is an example to help clarify matters. Suppose we have the following iospec file:</p>

<p>cc W-o 0-c R
<br/>
rm W</p>

<p>Then these two commands <b>can</b> run at the same time:</p>

<p>cc -o pa pa.o lib.o
<br/>
cc -o pb pb.o lib.o</p>

<p>These two commands <b>cannot</b> run at the same time:</p>

<p>cc -o pa.o -c pa.c
<br/>
cc -o pa pa.o lib.o</p>

<p>And these two commands also <b>cannot</b> run at the same time:</p>

<p>cc -o pa pa.o lib.o
<br/>
rm pa</p>
 <h2>EXIT STATUS</h2>
<p>The exit status of <b>mdm.screen</b> is 0.</p>
 <h2>EXAMPLE</h2>
<p>Here is what you do to decompress all files with .gz extension in the current directory tree.</p>

<p>mdm.screen find . -iname '*.gz' -exec mdm-run gunzip {} \;</p>

<p>Since we run <b>find</b> under <b>mdm.screen</b> and invoking <b>gunzip</b> under <b>mdm-run</b>, we specify that we wish to run the <b>gunzip</b> commands in parallel.</p>
 <h2>SEE ALSO</h2>
<p><b>mdm-run</b>(1), <b>mdm-sync</b>(1), <b>ncpus</b>(1)</p>
