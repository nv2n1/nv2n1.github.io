---
title: "tbench_srv(1)"
name: "tbench_srv"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tbench_srv/"
description: "dbench – Measure disk throughput for simulated netbench run"
---

<p>dbench – Measure disk throughput for simulated netbench run</p> <h2>SYNOPSIS</h2>
<pre><code>dbench [options]numclients
tbench [options]numclientsserver tbench_srv [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>dbench</b> and <b>tbench</b> benchmarks. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. However, it has fairly easy to read source code.</p>
<p>Netbench is a terrible benchmark, but it's an &quot;industry standard&quot; and it's what is used in the press to rate windows fileservers like Samba and WindowsNT. <br/> Given the requirements of running netbench (60 and 150 Windows PCs all on switched fast ethernet and a really grunty server, and some way to nurse all those machines along so they will run a very fussy benchmark suite without crashing), these programs were written to open up netbench to the masses. <br/> Both <b>dbench</b> and <b>tbench</b> read a load description file called client.txt that was derived from a network sniffer dump of a real netbench run. client.txt is about 4MB and describes the 90 thousand operations that a netbench client does in a typical netbench run. They parse client.txt and use it to produce the same load without having to buy a huge lab. <br/> dbench produces only the filesystem load. It does all the same IO calls that the smbd server in Samba would produce when confronted with a netbench run. It does no networking calls. <br/> tbench produces only the TCP and process load. It does the same socket calls that smbd would do under a netbench load. It does no filesystem calls. The idea behind tbench is to eliminate smbd from the netbench test, as though the smbd code could be made infinately fast.</p> <h2>OPTIONS</h2>
<p>The <b>dbench</b> program takes a number, which indicates the number of clients to run simultaneously. It can also take the following options:</p>
<dl> 
<dt><b>-c client.txt</b></dt> 
<dd>Use this as the full path name of the client.txt file (the default is /usr/share/dbench/client.txt).</dd> 
<dt><b>-s</b></dt> 
<dd>Use synchronous file IO on all file operations.</dd> 
<dt><b>-t TIME</b></dt> 
<dd>set the runtime of the benchmark in seconds (default 600)</dd> 
<dt><b>-D DIR</b></dt> 
<dd>set the base directory to run the filesystem operations in</dd> 
<dt><b>-x</b></dt> 
<dd>enable xattr support, simulating the xattr operations Samba4 would need to perform to run the load</dd> 
<dt><b>-S</b></dt> 
<dd>Use synchronous IO for all directory operations (unlink, rmdir, mkdir and rename). <br/> The <b>tbench</b> program takes a number, which indicates the number of clients to run simultaneously, and a server name: <b>tbench_srv</b> should be invoked on that server before invoking <b>tbench</b>. <b>tbench</b> can also take the following options:</dd> 
<dt><b>-T option[,...]</b></dt> 
<dd>This sets the socket options for the connection to the server. The options are a comma-separated list of one or more of the following: <b>SO_KEEPALIVE</b>, <b>SO_REUSEADDR</b>, <b>SO_BROADCAST</b>, <b>SO_NODELAY</b>, <b>SO_LOWDELAY</b>, <b>SO_THROUGHPUT</b>, <b>SO_SNDBUF</b>=number, <b>SO_RCVBUF</b>=number, <b>SO_SNDLOWAT</b>=number, <b>SO_RCVLOWAT</b>=number, <b>SO_SNDTIMEO</b>=number,<b>and</b> <b>SO_RCVTIMEO</b>=number. See <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7) for details about these options. <br/> The <b>tbench_srv</b> can only take one option: <b>-T option[,...]</b> as documented above.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>/usr/share/doc/dbench/README</i> contains the original README by Andrew Tridgell which accompanies the dbench source.</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Paul Russell &lt;prussell@alderaan.franken.de&gt;, for the Debian GNU/Linux system (but may be used by others). Modified and updated by Mattias Nordstrom &lt;nordstrom@realnode.com&gt;.</p>
