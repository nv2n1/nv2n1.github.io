---
title: "dpt-never-uploaded(1)"
name: "dpt-never-uploaded"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-never-uploaded/"
description: "dpt-never-uploaded – list packages in Git which are not in the archive"
---

<p>dpt-never-uploaded – list packages in Git which are not in the archive</p> <h2>SYNOPSIS</h2>
<pre><code>dpt never-uploaded [--help|-h] [--man|-m]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt never-uploaded</b> compares the local Git repositories of packages with the contents of the Sources files in the archive where the Debian Perl Group is the maintainer, and outputs a list of packages not found in unstable. These are candidates for either uploading or removing or updating the maintainer field, unless they are in the NEW queue or only in experimental.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help|-h</b></dt> 
<dd>Show this help.</dd> 
<dt><b>--man|-m</b></dt> 
<dd>Show full manpage.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>dpt never-uploaded</b> uses the &quot;DPT_PACKAGES&quot; environment variable.</p>
<p>See <b>dpt-config</b>(5) for details.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2023-2024, gregor herrmann &lt;gregoa@debian.org&gt;</p>
<p>Released under the same terms as Perl itself, i.e. Artistic or GPL-1+.</p>
