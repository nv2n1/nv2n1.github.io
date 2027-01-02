---
title: "confuga_adm(1)"
name: "confuga_adm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-confuga_adm/"
description: "Confuga Administration – Administrating the Confuga cluster."
---

<p><b>Confuga Administration</b> - Administrating the Confuga cluster.</p>
 <h2>SYNOPSIS</h2>
<pre><code>confuga_adm [options] &lt;Confuga URI&gt; &lt;command&gt; [command options] ... confuga_adm [options] &lt;Confuga URI&gt; &lt;command&gt; [command options] ...</code></pre><h2>DESCRIPTION</h2>
<p>Performs administrative commands on the Confuga cluster.</p>

<p>For complete details with examples, see the Confuga User's Manual (<b>http://ccl.cse.nd.edu/software/manuals/confuga.html</b>).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this sybsystem</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Give help information.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show version info.   </dd>
</dl> <h2>COMMANDS</h2>

<ul> <li><b>sn-add [-r </b><i>&lt;root&gt;</i><b>] [-p </b><i>&lt;password-file&gt;</i><b>] --uuid|--address </b><i>&lt;uuid|address&gt;</i><b></b><i> Add a storage node to the cluster. Using the UUID of the Chirp server is recommended.</i></li> <li><b>sn-add [-r </b><i>&lt;root&gt;</i><b>] [-p </b><i>&lt;password-file&gt;</i><b>] --uuid|address </b><i>&lt;uuid|address&gt;</i><b></b><i> Add a storage node to the cluster. Using the UUID of the Chirp server is recommended.</i></li> <li><b>sn-rm [options] --uuid|--address </b><i>&lt;uuid|address&gt;</i><b></b><i> Remove a storage from the cluster. Using the UUID of the Chirp server is recommended. The storage node is removed when Confuga no longer relies on it to maintain minimum replication for files and when the storage node completes all running jobs.</i>   </li>
</ul> <h2>EXAMPLES</h2>
<p>Add a storage node with Confuga state stored in <b>/u/joe/confuga</b>:</p>

<dl> 
 
<dd> <pre>confuga_adm sn-add -r /u/joe/confuga address 10.0.1.125:9090</pre> </dd>
</dl>
<p>Remove a storage node:</p>

<dl> 
 
<dd> <pre>confuga_adm sn-rm address 10.0.1.125:9090</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<p><b>confuga(1)</b></p>
