---

title: "guilt-refresh(1)"
name: "guilt-refresh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-refresh/"
description: "guilt-refresh – Refresh topmost applied patch"
---

<p>guilt-refresh – Refresh topmost applied patch</p> <h2>SYNOPSIS</h2>
<pre><code>guilt refresh [--git] [--diffstat]</code></pre><h2>DESCRIPTION</h2>
<p>Refresh topmost applied patch with changes in the working copy.</p> <h2>OPTIONS</h2>
<p>--git</p>
<p>Generate a patch which uses all the features offered by the git diff format (e.g., rename and copy detection).</p>
<p>--diffstat</p>
<p>Include a diffstat output in the patch file. Useful for cases where patches will be submitted with other tools.</p><p>If the command line option is omitted, the corresponding <a href="/docs/linux/man/1-git-config/">git-config</a>(1) option &quot;guilt.diffstat&quot; will be queried. So this would enable diffstat output by default:</p>

 <pre>git config --global guilt.diffstat true</pre> <h2>AUTHOR</h2>
<p>Written by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jeffpc@josefsipek.net</dd>
</dl>
<p>mailto:jeffpc@josefsipek.net</p>
