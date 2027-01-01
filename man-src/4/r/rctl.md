---
title: "rctl(4)"
name: "rctl"
section: "4"
letter: "r"
url: "/docs/linux/man/4-rctl/"
description: "rctl – resource limits"
---

<p><code>rctl</code> – resource limits</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in the kernel configuration file:</p><p>options RACCT options RCTL</p><h2>DESCRIPTION</h2>
<p>The <code>rctl</code> subsystem provides a flexible resource limits mechanism, controlled by a set of rules that can be added or removed at runtime using the rctl(8) management utility.</p> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt, or <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>kern.racct.enable:</var> 1</dt> 
<dd>Enable <code>rctl</code>. This defaults to 1, unless <code>options RACCT_DEFAULT_TO_DISABLED</code> is set in the kernel configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>rctl.conf(5), rctl(8)</p> <h2>HISTORY</h2>
<p>The <code>rctl</code> subsystem first appeared in FreeBSD 9.0.</p> <h2>AUTHORS</h2>
<p>The <code>rctl</code> subsystem was developed by Edward Tomasz Napierala &lt;<a href="mailto:trasz@FreeBSD.org">trasz@FreeBSD.org</a>&gt; under sponsorship from the FreeBSD Foundation.</p>
