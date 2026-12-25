---
title: "unbound-checkconf(8)"
name: "unbound-checkconf"
section: "8"
letter: "u"
url: "/docs/linux/man/8-unbound-checkconf/"
description: "unbound-checkconf – Check Unbound 1.25.1 configuration file for errors."
---

<p>unbound-checkconf – Check Unbound 1.25.1 configuration file for errors.</p> <h2>SYNOPSIS</h2>
<pre><code>unbound-checkconf [-hf] [-o option]
  [cfgfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>unbound-checkconf</b> checks the configuration file for the <i><a href="/docs/linux/man/8-unbound/">unbound</a>(8)</i> DNS resolver for syntax and other errors. The config file syntax is described in <i><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a>(5)</i>.</p>
<p>The available options are:</p> <dl> 
<dt><b>-h</b></dt> 
<dd>Show the version and commandline option help.</dd>
</dl><dl> 
<dt><b>-f</b></dt> 
<dd>Print full pathname, with chroot applied to it. Use with the <i>-o</i> option.</dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>Make the operation quiet, suppress output on success.</dd>
</dl><dl> 
<dt><b>-o &lt;option&gt;</b></dt> 
<dd>If given, after checking the config file the value of this option is printed to stdout. For <b>&quot;&quot;</b> (disabled) options an empty line is printed.</dd>
</dl><dl> 
<dt><b>cfgfile</b></dt> 
<dd>The config file to read with settings for Unbound. It is checked. If omitted, the config file at the default location is checked.</dd>
</dl><h2>EXIT CODE</h2>
<p>The <b>unbound-checkconf</b> program exits with status code 1 on error, 0 for a correct config file.</p> <h2>FILES</h2> <dl> 
<dt><b>/etc/unbound/unbound.conf</b></dt> 
<dd>Unbound configuration file.</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-unbound/">unbound</a>(8)</i>.</p> <h2>AUTHOR</h2>
<p>Unbound developers are mentioned in the CREDITS file in the distribution.</p> <h2>COPYRIGHT</h2>
<p>1999-2026, NLnet Labs</p>
