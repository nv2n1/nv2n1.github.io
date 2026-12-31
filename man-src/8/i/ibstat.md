---
title: "ibstat(8)"
name: "ibstat"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ibstat/"
description: "ibstat – query basic status of InfiniBand device(s)"
---

<p>ibstat - query basic status of InfiniBand device(s)</p> <h2>SYNOPSIS</h2>
<pre><code>ibstat [options] &lt;ca_name&gt; [portnum]</code></pre><h2>DESCRIPTION</h2>
<p>ibstat is a binary which displays basic information obtained from the local IB driver. Output includes LID, SMLID, port state, link width active, and port physical state.</p>
<p>It is similar to the ibstatus utility but implemented as a binary rather than a script. It has options to list CAs and/or ports and displays more information than ibstatus.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-l, --list_of_cas</b></b></dt> 
<dd>list all IB devices</dd> 
<dt><b><b>-s, --short</b></b></dt> 
<dd>short output</dd> 
<dt><b><b>-p, --port_list</b></b></dt> 
<dd>show port list</dd> 
<dt><b><b>ca_name</b></b></dt> 
<dd>InfiniBand device name</dd> 
<dt><b><b>portnum</b></b></dt> 
<dd>port number of InfiniBand device</dd>
</dl><h3>Debugging flags</h3> <dl> 
<dt><b>-d</b></dt> 
<dd>raise the IB debugging level. May be used several times (-ddd or -d -d -d).</dd>
</dl><p><b>-h, --help</b> show the usage message</p> <dl> 
<dt><b><b>-v, --verbose</b></b></dt> 
<dd>increase the application verbosity level. May be used several times (-vv or -v -v -v)</dd>
</dl><p><b>-V, --version</b> show the version info.</p> <h3>Configuration flags</h3>
<p><b>--config, -z &lt;config_file&gt;</b> Specify alternate config file.</p> <p>Default: /etc/infiniband-diags/ibdiag.conf</p><h2>EXAMPLES</h2> 
<pre>ibstat            # display status of all ports on all IB devices
ibstat -l         # list all IB devices
ibstat -p         # show port guids
ibstat mthca0 2   # show status of port 2 of 'mthca0'
</pre>
<h2>SEE ALSO</h2>
<p>ibstatus (8)</p> <h2>AUTHOR</h2> <dl> 
<dt><b>Hal Rosenstock</b></dt> 
<dd>&lt; &lt;halr@voltaire.com&gt; &gt;</dd>
</dl>
