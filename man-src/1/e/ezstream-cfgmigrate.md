---
title: "ezstream-cfgmigrate(1)"
name: "ezstream-cfgmigrate"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ezstream-cfgmigrate/"
description: "ezstream-cfgmigrate – migrate old ezstream configuration"
---

<p><code>ezstream-cfgmigrate</code> – migrate old ezstream configuration</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ezstream-cfgmigrate</code></td> <td>[<code>-hv</code>] <code>-0</code> <var>v0-cfgfile</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>ezstream-cfgmigrate</code> utility reads configuration files from older versions of <code>ezstream</code> and prints its current equivalent to standard output.</p>
<p>It supports reading XML configuration from <code>ezstream</code> version 0.x (zero).</p> <h3>Command line arguments</h3>
<dl> 
<dt><code>-0</code> <var>v0-cfgfile</var></dt> 
<dd>(The number zero.) <p>Read the XML configuration in <var>v0-cfgfile</var> and print its migrated content to standard output.</p> </dd> 
<dt><code>-h</code></dt> 
<dd>Print a summary of available command line arguments with short descriptions and exit.</dd> 
<dt><code>-v</code></dt> 
<dd>Increase logging verbosity. May be used up to three times to also include debug logging output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ezstream/">ezstream</a>(1), <a href="/docs/linux/man/1-ezstream-file-sh/">ezstream-file.sh</a>(1)</p> <h2>AUTHORS</h2>
<p>The <code>ezstream-cfgmigrate</code> program and this manual were written by Moritz Grimm.</p>
