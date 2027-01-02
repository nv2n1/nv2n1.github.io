---
title: "caprint(1)"
name: "caprint"
section: "1"
letter: "c"
url: "/docs/linux/man/1-caprint/"
description: "caprint – Capability Ambient Print"
---

<p>caprint – Capability Ambient Print</p> <h2>SYNOPSIS</h2>
<pre><code>caprint [ OPTIONS ] [ pid ]</code></pre><h2>DESCRIPTION</h2>
<p><b>caprint</b> shows the ambient capabilities of a running program (whose pid can be specified as an optional parameter, otherwise <b>caprint</b> shows the capabilities of caprint itself).</p>
 <h2>OPTIONS</h2>
<p><i>caprint</i> accepts the following options:</p>
<dl> 
<dt><b>-l</b></dt> 
 
<dt><b>--long</b></dt> 
<dd>run in verbose mode. <b>caprint</b> shows the bitmask for each capability owned by the process and the resulting mask of the capability set.</dd> 
<dt><b>-c</b></dt> 
 
<dt><b>--compact</b></dt> 
<dd>emit a compact output (a single line composed of a comma separated list of the capability short names). This output can be copied as a capability list for the command <b>cado</b>(1).</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--prompt</b></dt> 
<dd>this option has been created to provide users with a suitable shell prompt to warn the users of the extra capabilities granted to that shell (and of the extra danger in case of running wrong commands). As an example, it is possible to set the <b>bash</b> prompt editing the <b>.bashrc</b> in the user's home directory: <pre>      if which caprint &gt;&amp;/dev/null ; then
        ambient=$(caprint -p)
      fi
      PS1='\u@\h:\w\$$ambient'
    </pre> </dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>print a short usage banner and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cado</b>(1), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7),</p>
