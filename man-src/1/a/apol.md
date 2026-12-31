---

title: "apol(1)"
name: "apol"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apol/"
description: "apol – Graphical SELinux policy analysis tool"
---

<p>apol – Graphical SELinux policy analysis tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>apol [OPTIONS] [POLICY]</code></pre><h2>DESCRIPTION</h2>
<p><b>apol</b> is a graphical tool that allows the user to inspect and analyze aspects of an SELinux policy.</p>
 <h2>POLICY</h2>
<p>A single file containing a binary policy. This file is usually named by version on Linux systems, for example, <i>policy.30</i>. This file is usually named <i>sepolicy</i> on Android systems. If not provided, <b>apol</b> will start with none loaded.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print help information and exit.</dd> 
<dt>--version</dt> 
<dd>Print version information and exit.</dd> 
<dt>-v, --verbose</dt> 
<dd>Print additional informational messages.</dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Chris PeBenito &lt;pebenito@ieee.org&gt;</p>
 <h2>BUGS</h2>
<p>Please report bugs via the SETools bug tracker, https://github.com/SELinuxProject/setools/issues</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sediff/">sediff</a>(1), sedta(1), <a href="/docs/linux/man/1-seinfo/">seinfo</a>(1), seinfoflow(1), <a href="/docs/linux/man/1-sesearch/">sesearch</a>(1)</p>
