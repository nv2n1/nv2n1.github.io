---
title: "dpipe(1)"
name: "dpipe"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpipe/"
description: "dpipe – bi-directional pipe command"
---

<p>dpipe – bi-directional pipe command</p> <h2>SYNOPSIS</h2>
<pre><code>dpipe [ OPTIONS ] command [ args ] = command [ args ] [ = [ command [ args ] ] ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>dpipe</b> is a general tool to run two commands diverting the standard output of the first command into the standard input of the second and vice-versa. It is the bi-directional extension of the <b>|</b> (pipe) syntax used by all the shells. The <b>=</b> has been chosen as a metaphor of two parallel communication lines between the commands. It is also possible to concatenate several tools. Intermediate programs communicate using standard input and standard output with the preceding tool and alternate standard input and output towards the following tool. The number of the file descriptors is use as alternate standard input and output can be retrieved from the envirnonment variables ALTERNATE_STDIN and ALTERNATE_STDOUT using <b><a href="/docs/linux/man/3-getenv/">getenv</a>(3)</b> or <b>getenv(1)</b>. If an intermediate tool should process only the data flowing in one direction use <b>{</b> or <b>}</b> as suffix for the preceding <b>=</b> and prefix of the following one. <br/> This tool has been written as a tool for the Virtual Distributed Ethernet.</p> <h2>OPTIONS</h2>
<p><b>dpipe</b> accepts the following options:</p>
<dl> 
<dt><b>-n</b></dt> 
 
<dt><b>--nowrapproc</b></dt> 
<dd>create only one process per command, the last one being the parent of all the others (the standard behavior of dpipe is to create a process for dpipe and all the processes running the commands are children of dpipe).</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--daemon</b></dt> 
<dd>run as a daemon.</dd> 
<dt><b>-p</b> <i>PIDFILE</i></dt> 
 
<dt><b>--pidfile</b> <i>PIDFILE</i></dt> 
<dd>write the process id of the dpipe process (or the id of the last command if <b>-r</b>) to the file <i>PIDFILE</i></dd> 
<dt><b>-P</b> <i>PGRPFILE</i></dt> 
 
<dt><b>--pgrpfile</b> <i>PGRPFILE</i></dt> 
<dd>write the process group id (negative) including all the processes launched by dpipe to the file <i>PGRPFILE</i></dd> 
<dt><b>-N</b></dt> 
 
<dt><b>--nowrapnoclean</b></dt> 
<dd>Like -n but it does not remove PIDFILE or PGRPFILE. (when <b>-n</b> is used together with <b>-p</b> or <b>-P</b>, dpipe creates a cleanup process to wait for the processes to terminate and remove the files. <b>-N</b> avoids the creation of the cleanup process)</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>dpipe a = b</b> <br/> processes a and b are bidirectionally connected: stdin of a is connected to stdout of b and vice-versa <br/> <b>dpipe a = b = c</b> <br/> a and b are connected as above. Alternate stdin of b is connected to stdout of c and alternate stdout of b to stdin of c <br/> <b>dpipe a =} b }= c</b> <br/> This is a cycle of pipes: stdout of a is connected to stdin of b, stdout of b with stdin of c, and stdout of c to stdin of a <br/> <b>dpipe a =} b }={ c {= d = e</b> <br/> all the notations can be mixed together. this is a -&gt; b -&gt; d -&gt; c and back to a; alternate ports of d are connected to e</p> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1), <b>vde_plug</b>(1), <b>vde_plug2tap</b>(1), <b>vdeq</b>(1). <b>wirefilter</b>(1).</p> <h2>AUTHOR</h2>
<p>VDE is a project by Renzo Davoli &lt;renzo@cs.unibo.it&gt;.</p>
