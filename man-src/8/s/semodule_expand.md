---
title: "semodule_expand(8)"
name: "semodule_expand"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semodule_expand/"
description: "semodule_expand – Expand a SELinux policy module package."
---

<p>semodule_expand – Expand a SELinux policy module package.</p>
 <h2>SYNOPSIS</h2>
<pre><code>semodule_expand [-ahV] [ -c [version]] basemodpkg outputfile</code></pre><h2>DESCRIPTION</h2>
<p>semodule_expand is a developer tool for manually expanding a base policy module package into a kernel binary policy file. This tool is not necessary for normal operation of SELinux. In normal operation, such expanding is performed internally by libsemanage in response to semodule commands. Base policy module packages can be created directly by semodule_package or by semodule_link (when linking together a set of packages into a single package).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>show help</dd> 
<dt><b>-V</b></dt> 
<dd>show version</dd> 
<dt><b>-c [version]</b></dt> 
<dd>policy version to create</dd> 
<dt><b>-a</b></dt> 
<dd>Do not check assertions. This will cause the policy to not check any neverallow rules.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-checkmodule/">checkmodule</a>(8), <a href="/docs/linux/man/8-semodule_package/">semodule_package</a>(8), <a href="/docs/linux/man/8-semodule/">semodule</a>(8), <a href="/docs/linux/man/8-semodule_link/">semodule_link</a>(8)</b> (8),</p> <h2>AUTHORS</h2>
<pre>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.
The program was written by Karl MacMillan &lt;kmacmillan@tresys.com&gt;, Joshua Brindle &lt;jbrindle@tresys.com&gt;</pre>
