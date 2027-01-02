---
title: "Rex::Commands::Kernel(3)"
name: "rex-commands-kernel"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-kernel/"
description: "Rex::Commands::Kernel – Load/Unload Kernel Modules"
---

<p>Rex::Commands::Kernel – Load/Unload Kernel Modules</p> <h2>DESCRIPTION</h2>
<p>With this module you can load and unload kernel modules.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p>
<p>All these functions are not idempotent.</p> <h2>SYNOPSIS</h2>
<pre><code> kmod load =&gt; "ipmi_si";
 kmod unload =&gt; "ipmi_si";</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>kmod($action =&gt; $module)</h3>
<p>This function loads or unloads a kernel module.</p>

<pre> task &quot;load&quot;, sub {
   kmod load =&gt; &quot;ipmi_si&quot;;
 };
 task &quot;unload&quot;, sub {
   kmod unload =&gt; &quot;ipmi_si&quot;;
 };
</pre>
<p>If you're using NetBSD or OpenBSD you have to specify the complete path and, if needed the entry function.</p>

<pre> task &quot;load&quot;, sub {
   kmod load =&gt; &quot;/usr/lkm/ntfs.o&quot;;
   kmod load =&gt; &quot;/path/to/module.o&quot;, entry =&gt; &quot;entry_function&quot;;
 };
</pre>
