---

title: "xine-remote(1)"
name: "xine-remote"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xine-remote/"
description: "xine-remote – a small tool to connect xine remote control server."
---

<p>xine-remote – a small tool to connect xine remote control server.</p> <h2>SYNOPSIS</h2>
<pre><code>xine-remote [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>xine-remote</b> tool.</p>
<p><b>xine-remote</b> can replace a <i>raw</i> telnet connection to a xine remote control server. It use the <b>readline</b> facilities (completion, vi/emacs shortcuts, command history, etc...). By default, it try to connect the localhost, using the default port (see <i><a href="/docs/linux/man/1-xine/">xine</a></i>(1)).</p> <h2>OPTIONS</h2>
<p>The program follow the usual GNU command line syntax, with long ioptions starting with two dashes (`-´). A summary of options are included below.</p>
<dl> 
<dt><b>-H, --host </b>&lt;hostname&gt;</dt> 
<dd>Try to connect &lt;<b>hostname</b>&gt;.</dd> 
<dt><b>-P, --port </b>&lt;port&gt;</dt> 
<dd>Try to connect the host using &lt;<b>port</b>&gt;.</dd> 
<dt><b>-c, --command </b>&lt;command&gt;</dt> 
<dd>Send &lt;<b>command</b>&gt; to server then quit. The command should be single quoted if it contain spaces or special characters.</dd> 
<dt><b>-n, --noconnect</b></dt> 
<dd>Do not initiate the connection on startup.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display version.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display options summary.</dd>
</dl> <h2>COMMANDS</h2>
<p>Few commands are available, which are used to open or close a connection:</p>
<dl> 
<dt><b>?</b></dt> 
<dd>Display available commands (the xine-remote ones + server ones when connection is established).</dd> 
<dt><b>help </b>&lt;command&gt;</dt> 
<dd>Display the purpose of &lt;<b>command</b>&gt;, if that is omitted, display available commands.</dd> 
<dt><b>syntax </b>&lt;command&gt;</dt> 
<dd>Display the usage of &lt;<b>command</b>&gt;.</dd> 
<dt><b>version</b></dt> 
<dd>Display version.</dd> 
<dt><b>open </b>&lt;server[:port]&gt;</dt> 
<dd>Open connection to <b>server</b>. A <b>port</b> can be optionally specified, using colon (<b>:</b>) separator.</dd> 
<dt><b>close</b></dt> 
<dd>Close connection.</dd> 
<dt><b>quit</b></dt> 
<dd>Leaving xine-remote.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xine/">xine</a></b>(1).</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Caujolle-Bert &lt;f1rmb@users.sourceforge.net&gt; for the xine project.</p>
