---
title: "mkc_check_version(1)"
name: "mkc_check_version"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkc_check_version/"
description: "compare two versions"
---

<p>compare two versions</p> <h2>SYNOPSIS</h2>
<pre><code>mkc_check_version reqdVer actVer</code></pre><h2>DESCRIPTION</h2>
<p><b>mkc_check_version</b> compares <i>reqdVer</i> and <i>actVer</i> and prints &quot;1&quot; to stdout is <i>reqdVer</i> is less than or equal to <i>actVer.</i> Otherwise, &quot;0&quot; is output.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>if arguments are correct</dd> 
<dt><b>1</b></dt> 
<dd>otherwise</dd>
</dl> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>
