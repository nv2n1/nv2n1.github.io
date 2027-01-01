---
title: "xrdmapc(1)"
name: "xrdmapc"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xrdmapc/"
description: "xrdmapc – query XRootD redirector (status/subscribers/paths)"
---

<p>xrdmapc – query XRootD redirector (status/subscribers/paths)</p> <h2>SYNOPSIS</h2>
<pre><code>xrdmapc [options] host:port [path]
options: [--format fmt] [--help] [--list args] [--quiet] [--verify]  </code></pre><h2>DESCRIPTION</h2>
<p>The <b>xrdmapc</b> utility queries the XRootD redirector (status/subscribers/paths). <i>path</i> when specified, uses &lt;host&gt;:&lt;port&gt; to determine the locations of path and does optional verification.</p>
 <h2>OPTIONS</h2>
<p><b>-f</b> | <b>--format</b> [<b></b><i>text</i>|<i>json</i>]</p>
<p>'text' prints human-readable output (default), 'json' prints a JSON representation of the cluster topology.</p><p><b>-l</b> | <b>--list</b> [<b></b><i>all</i>|<i>m</i>|<i>s</i>]</p><p>'all' lists managers and servers (default), 'm' lists only managers and 's' lists only servers.</p><p><b>-q</b> | <b>--quiet</b></p><p>Does not print error messages to cerr; errors appear inline.</p><p><b>-r</b> | <b>--refresh</b></p><p>Does not use cached information but will refresh the cache.</p><p><b>-v</b> | <b>--verify</b></p><p>Verifies &lt;path&gt; existence status at each server.</p>
 <h2>NOTES</h2>
<p>Documentation for all components associated with <b>xrdcp</b> can be found at https://xrootd.org/docs.html</p>
 <h2>DIAGNOSTICS</h2>
<p>Errors yield an error message and a non-zero exit status.</p>
 <h2>LICENSE</h2>
<p>LGPL</p>
 <h2>SUPPORT LEVEL</h2>
<p>The <b>xrdmapc</b> command is supported by the xrootd collaboration. Contact information can be found at:</p>
<p> <br/> https://xrootd.org/contact.html <br/>
</p>
