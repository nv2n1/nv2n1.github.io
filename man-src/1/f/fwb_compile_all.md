---
title: "fwb_compile_all(1)"
name: "fwb_compile_all"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fwb_compile_all/"
description: "fwb_compile_all – Wrapper script that compiles policies for multiple firewall objects"
---

<p>fwb_compile_all – Wrapper script that compiles policies for multiple firewall objects</p> <h2>SYNOPSIS</h2>
<pre><code>fwb_compile_all -ffile.xml [-dwdir] [-av] [obj[ obj ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>fwb_compile_all</b> is a wrapper script that compiles policies for several firewall objects in one batch job. This script takes a list of firewall object names on the command line (or '-a' command line option, see below) and calls policy compiler for each one. The script correctly determines which policy compiler is needed depending on the firewall platform of each object.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-a</dt> 
<dd>The script processes all firewall objects in the &quot;/Firewalls&quot; subtree.  </dd> 
<dt>-d wdir</dt> 
<dd>Specify working directory. Compiler creates file with iptables script in this directory. If this parameter is missing, then iptables script will be placed in the current working directory.  </dd> 
<dt>-f FILE</dt> 
<dd>Specify the name of the data file to be processed.  </dd> 
<dt>-v</dt> 
<dd>Script passes this option to the compiler, this makes it print diagnostic messages indicating its progress.  </dd>
</dl> <h2>URL</h2>
<p>Firewall Builder home page is located at the following URL: <b>http://www.fwbuilder.org/</b></p>
 <h2>BUGS</h2>
<p>Please report bugs using bug tracking system on SourceForge:</p>
<p><b>http://sourceforge.net/tracker/?group_id=5314&amp;atid=105314</b></p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fwbuilder/">fwbuilder</a>(1),</b> <b><a href="/docs/linux/man/1-fwb_ipt/">fwb_ipt</a>(1)</b> <b><a href="/docs/linux/man/1-fwb_ipf/">fwb_ipf</a>(1)</b> <b><a href="/docs/linux/man/1-fwb_pf/">fwb_pf</a>(1)</b> <b><a href="/docs/linux/man/1-fwbedit/">fwbedit</a>(1),</b> <b>fwblookup(1)</b></p>
