---
title: "ceph-conf(8)"
name: "ceph-conf"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ceph-conf/"
description: "ceph-conf – ceph conf file tool"
---

<p>ceph-conf – ceph conf file tool</p> <h2>SYNOPSIS</h2>
<pre><code>ceph-conf -c conffile --list-all-sections
ceph-conf -c conffile -L
ceph-conf -c conffile -l prefix
ceph-conf key -s section1 ...
ceph-conf [-s section ] [-r] --lookup key
ceph-conf [-s section ] key</code></pre><h2>DESCRIPTION</h2>
<p><b>ceph-conf</b> is a utility for getting information from a ceph configuration file. As with most Ceph programs, you can specify which Ceph configuration file to use with the <b>-c</b> flag.</p>
<p>Note that unlike other ceph tools, <b>ceph-conf</b> will <i>only</i> read from config files (or return compiled-in default values)--it will <i>not</i> fetch config values from the monitor cluster. For this reason it is recommended that <b>ceph-conf</b> only be used in legacy environments that are strictly config-file based. New deployments and tools should instead rely on either querying the monitor explicitly for configuration (e.g., <b>ceph config get &lt;daemon&gt; &lt;option&gt;</b>) or use daemons themselves to fetch effective config options (e.g., <b>ceph-osd -i 123 --show-config-value osd_data</b>). The latter option has the advantages of drawing from compiled-in defaults (which occasionally vary between daemons), config files, and the monitor's config database, providing the exact value that that daemon would be using if it were started.</p> <h2>ACTIONS</h2>
<p><b>ceph-conf</b> performs one of the following actions:</p> <dl> 
<dt><b>-L, --list-all-sections</b></dt> 
<dd>list all sections in the configuration file.</dd>
</dl><dl> 
<dt><b>-l, --list-sections *prefix*</b></dt> 
<dd>list the sections with the given <i>prefix</i>. For example, <b>--list-sections mon</b> would list all sections beginning with <b>mon</b>.</dd>
</dl><dl> 
<dt><b>--lookup *key*</b></dt> 
<dd>search and print the specified configuration setting. Note: <b>--lookup</b> is the default action. If no other actions are given on the command line, we will default to doing a lookup.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>print a summary of usage.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-c *conffile*</b></dt> 
<dd>the Ceph configuration file.</dd>
</dl><dl> 
<dt><b>--filter-key *key*</b></dt> 
<dd>filter section list to only include sections with given <i>key</i> defined.</dd>
</dl><dl> 
<dt><b>--filter-key-value *key* ``=`` *value*</b></dt> 
<dd>filter section list to only include sections with given <i>key</i>/<i>value</i> pair.</dd>
</dl><dl> 
<dt><b>--name *type.id*</b></dt> 
<dd>the Ceph name in which the sections are searched (default 'client.admin'). For example, if we specify <b>--name osd.0</b>, the following sections will be searched: [osd.0], [osd], [global]</dd>
</dl><dl> 
<dt><b>--pid *pid*</b></dt> 
<dd>override the <b>$pid</b> when expanding options. For example, if an option is configured like <b>/var/log/$name.$pid.log</b>, the <b>$pid</b> portion in its value will be substituted using the PID of <b>ceph-conf</b> instead of the PID of the process specified using the <b>--name</b> option.</dd>
</dl><dl> 
<dt><b>-r, --resolve-search</b></dt> 
<dd>search for the first file that exists and can be opened in the resulted comma delimited search list.</dd>
</dl><dl> 
<dt><b>-s, --section</b></dt> 
<dd>additional sections to search. These additional sections will be searched before the sections that would normally be searched. As always, the first matching entry we find will be returned.</dd>
</dl><h2>EXAMPLES</h2>
<p>To find out what value osd 0 will use for the &quot;osd data&quot; option:</p> 
<pre>ceph-conf -c foo.conf  --name osd.0 --lookup &quot;osd data&quot;
</pre>
<p>To find out what value will mds a use for the &quot;log file&quot; option:</p> 
<pre>ceph-conf -c foo.conf  --name mds.a &quot;log file&quot;
</pre>
<p>To list all sections that begin with &quot;osd&quot;:</p> 
<pre>ceph-conf -c foo.conf -l osd
</pre>
<p>To list all sections:</p> 
<pre>ceph-conf -c foo.conf -L
</pre>
<p>To print the path of the &quot;keyring&quot; used by &quot;client.0&quot;:</p> 
<pre>ceph-conf --name client.0 -r -l keyring
</pre>
<h2>FILES</h2>
<p><b>/etc/ceph/$cluster.conf</b>, <b>~/.ceph/$cluster.conf</b>, <b>$cluster.conf</b></p>
<p>the Ceph configuration files to use if not specified.</p> <h2>AVAILABILITY</h2>
<p><b>ceph-conf</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>ceph &lt;&gt;(8),</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>
