---
title: "xymoncfg(1)"
name: "xymoncfg"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xymoncfg/"
description: "xymoncfg – output the full hosts.cfg file"
---

<p>xymoncfg – output the full hosts.cfg file</p> <h2>SYNOPSIS</h2>
<pre><code>xymoncfg [--web] [--net] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><i>xymoncfg(1)</i> dumps the full hosts.cfg file to stdout. It follows &quot;include&quot; tags in the hosts.cfg files, and prints the full contents as seen by the <i>xymongen(1)</i> and <i>xymonnet(1)</i> utilities.</p>
<p>If no filename is given, xymoncfg displays the file pointed to by the HOSTSCFG environment variable.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--web</dt> 
<dd>Show the hosts.cfg file following include statements as a Xymon web-server would.  </dd> 
<dt>--net</dt> 
<dd>Show the hosts.cfg file following include statements as done when running xymonnet.  </dd> 
<dt>-s</dt> 
<dd>Output only the lines that look like environment variable definitions, in a format suitable for use with Bourne-style shells (e.g. bash, ksh). You will probably not use this with the default hosts.cfg input file, but e.g. xymonserver.cfg. To define all the variables in xymonserver.cfg inside your shell script, you can use <br/> <br/> eval `xymoncfg -s /etc/xymon/xymonserver.cfg`  </dd> 
<dt>-c</dt> 
<dd>Similar to &quot;-s&quot;, but for C-shell.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>HOSTSCFG</dt> 
<dd>Filename for the <i>hosts.cfg(5)</i> file.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>hosts.cfg(5), xymonserver.cfg(5)</p>
