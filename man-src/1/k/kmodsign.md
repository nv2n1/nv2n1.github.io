---

title: "kmodsign(1)"
name: "kmodsign"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmodsign/"
description: "kmodsign – Kernel module signing tool"
---

<p>kmodsign – Kernel module signing tool</p> <h2>SYNOPSIS</h2>
<pre><code>kmodsign [-dpkD] &lt;hash algo&gt; &lt;key&gt; &lt;x509&gt; &lt;module&gt; [&lt;dest&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Sign a kernel module image for use with an enforcing kernel.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>save a copy of the p7s signature (.p7s)</dd> 
<dt><b>-d</b></dt> 
<dd>produce a detached signature file (.p7s) only</dd> 
<dt><b>-D</b></dt> 
<dd>produce a full detached signature block (may be cat'd onto the end of a module)</dd> 
<dt><b>-k</b></dt> 
<dd>switch to using keyid for identification</dd>
</dl>
