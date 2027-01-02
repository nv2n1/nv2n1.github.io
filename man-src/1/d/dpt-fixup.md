---
title: "dpt-fixup(1)"
name: "dpt-fixup"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-fixup/"
description: "dpt-fixup – apply some automatic fixes to packaging"
---

<p>dpt-fixup – apply some automatic fixes to packaging</p> <h2>SYNOPSIS</h2>
<pre><code>dpt fixup</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt fixup</b> does some automatic cleanups and fixups for the packaging, with a focus on but not limited to Debian Perl Group packages. It is basically a wrapper around <b>cme</b>(1) and other tools.</p> <h2>CONFIGURATION</h2>
<p>Some of the changes done by tools called by <b>dpt fixup</b> need human double-checking. These fixes are only run if the &quot;DPT_FIXUP_DOUBLECHECK&quot; environment variable is set.</p>
<p>If you set this variable, please do double-check the changes made in the steps denoted by '(!)' in the output.</p>
<p>See <b>dpt-config</b>(5) for details.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright 2022-2026 gregor herrmann gregoa@debian.org</dt> 

</dl>
<p>This program is free software, licensed under the same terms as perl.</p>
