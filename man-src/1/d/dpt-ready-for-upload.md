---
title: "dpt-ready-for-upload(1)"
name: "dpt-ready-for-upload"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-ready-for-upload/"
description: "dpt-ready-for-upload – list packages in Git which need an upload"
---

<p>dpt-ready-for-upload – list packages in Git which need an upload</p> <h2>SYNOPSIS</h2>
<pre><code>dpt ready-for-upload [--help|-h] [--man|-m]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt ready-for-upload</b> queries UDD's DMD for packages which are considered &quot;ready for upload&quot;, i.e. where the version in Git is newer than the latest version in the archive. If this reminds you of PET -- you're not wrong to assume that there was some inspiration taken from there.</p>
<p>/*</p>
<dl> 
<dt>UDD: Ultimate Debian Database</dt> 
 
<dt>DMD: Debian Maintainer Dashboard</dt> 
 
<dt>PET: Package Entropy Tracker</dt> 

</dl>
<p>*/</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help|-h</b></dt> 
<dd>Show this help.</dd> 
<dt><b>--man|-m</b></dt> 
<dd>Show full manpage.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>dpt ready-for-upload</b> uses the &quot;DPT_PACKAGES&quot; environment variable.</p>
<p>See <b>dpt-config</b>(5) for details.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2023-2025, gregor herrmann &lt;gregoa@debian.org&gt;</p>
<p>Released under the same terms as Perl itself, i.e. Artistic or GPL-1+.</p>
