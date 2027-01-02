---
title: "lp-shell(1)"
name: "lp-shell"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp-shell/"
description: "lp-shell – Open an interactive launchpadlib shell."
---

<p>lp-shell – Open an interactive launchpadlib shell.</p>
 <h2>SYNOPSIS</h2>
<pre><code>lp-shell [-a] [-cPROGRAM] [--python] [--ipython] [service] [LP API version]</code></pre><h2>DESCRIPTION</h2>
<p><b>lp-shell</b> opens an interactive Python shell with a launchpadlib.Launchpad object &quot;lp&quot; which is ready for use.</p>
<p>It authenticates against Launchpad with the consumer name &quot;udt-lp-shell&quot;. When using <b>lp-shell</b> with the <b>-a</b> option it will use the anonymous login from launchpadlib.Launchpad.</p>
<p>By default <b>lp-shell</b> connects to the &quot;<i>production</i>&quot; Launchpad service using the &quot;<i>1.0</i>&quot; LP API version.</p>
<p>If you want to connect to another Launchpad service, call <b>lp-shell</b> with the service name as the second argument. <b>lp-shell</b> supports all services known by launchpadlib Python module. Currently known are (list can be incomplete or outdated): &quot;production&quot;, &quot;staging&quot;, &quot;dogfood&quot;.</p>
<p>A different LP API version can be selected by passing the API version to use as the third argument. Current supported are: &quot;beta&quot;, &quot;1.0&quot; and &quot;devel&quot;.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Login anonymously into Launchpad.  </dd> 
<dt><b>-c PROGRAM</b></dt> 
<dd>Don't enter a shell but only run the specified Python program and exit.  </dd> 
<dt><b>--ipython</b></dt> 
<dd>Use an ipython shell if available (default).  </dd> 
<dt><b>--python</b></dt> 
<dd>Use a regular python shell.  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>lp-shell</b> was written by Martin Pitt &lt;martin.pitt@ubuntu.com&gt;.</p>
<p>It is released under the terms of the GNU General Public License, version 2 or (at your option) any later version.</p>
