---

title: "dssi_list_plugins(1)"
name: "dssi_list_plugins"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dssi_list_plugins/"
description: "dssi_list_plugins – list available DSSI plugins"
---

<p>dssi_list_plugins – list available DSSI plugins</p> <h2>SYNOPSIS</h2>
<pre><code>dssi_list_plugins [-v|--verbose]</code></pre><h2>DESCRIPTION</h2>
<p><b>dssi_list_plugins</b> scans a list of directories specified by the environment variable <b>DSSI_PATH</b>, looking for DSSI (or LADSPA) shared libraries. It reports each library found, and lists the plugins contained within the library. It ignores subdirectories and libtool *.la files; otherwise it will complain if any of the files found are not DSSI or LADSPA shared libraries.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Causes <b>dssi_list_plugins</b> to be more verbose in its reporting. It will note conditions which are typically ignored by most DSSI hosts, yet may indicate problems, including malformed or unreadable components of <b>DSSI_PATH</b>, directories which contain no plugin libraries, libraries which appear more than once in the <b>DSSI_PATH</b>, and libraries which contain no plugins.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DSSI_PATH</b></dt> 
<dd>A colon-separated list of directories to scan for DSSI plugins.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>DSSI RFC version 1.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dssi_analyse_plugin/">dssi_analyse_plugin</a></b>(1), http://dssi.sourceforge.net/</p>
