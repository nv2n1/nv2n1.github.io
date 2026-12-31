---

title: "lirc-lsremotes(1)"
name: "lirc-lsremotes"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lirc-lsremotes/"
description: "lirc-lsremotes – parse lirc configuration files."
---

<p><b>lirc-lsremotes</b> - parse lirc configuration files.</p> <h2>SYNOPSIS</h2>
<p>lirc-lsremotes [options] &lt;directory&gt;</p><p>lirc-lsremotes [options] &lt;file&gt;</p><h2>DESCRIPTION</h2>
<p>lirc-lsremotes can parse lirc remote configuration files (i. e., lircd.conf) and display a condensed index line, the complete data and/or diagnostics.</p>
<p>When given a directory (first form) it expects this to contain a number of vendor directories, each of which containing one or more configuration files.</p>
<p>In the second form lirc-lsremotes displays remote configurations for a given config file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --dump</b></dt> 
<dd>Dump the complete configuration data for listed configurations.</dd> 
<dt><b>-s, --silent</b></dt> 
<dd>Only print diagnostics.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Print version info</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help message.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print a status line and possible diagnostics for a file:</p>
<dl> 
 
<dd> <pre>$ lirc-lsremotes  remotes/hitachi/RM-466E.lircd.conf
lirc-lsremotes: Warning RM-466E: you should specify a valid gap value
hitachi;RM-466E.lircd.conf;no_lircmd;no_photo;RM-466E;timing;no_raw</pre> </dd>
</dl>
<p>List a status line for all remotes under remotes, saving diagnostics into a file:</p>
<dl> 
 
<dd> <pre>$ lirc-lsremotes  remotes &gt; remotes.list 2&gt;warnings.txt</pre>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>http://sourceforge.net/projects/lirc-remotes</p>
