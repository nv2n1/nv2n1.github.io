---
title: "kas-clean(1)"
name: "kas-clean"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-clean/"
description: "kas-clean – kas clean command"
---

<p>kas-clean – kas clean command</p> <h2>SYNOPSIS</h2>
<pre><code>kas clean [-h] [--dry-run] [--isar-privileged | --isar-rootless] [config]</code></pre><h2>DESCRIPTION</h2>
<p>Clean build artifacts, keep sstate cache and downloads.</p>
<p>Clean the build artifacts by removing the build artifacts directory.</p> <h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>config</b></dt> 
<dd>Config file(s), separated by colon. Using .config.yaml in KAS_WORK_DIR if existing and none is specified.</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>--dry-run=False</b></dt> 
<dd>Do not remove anything, just print what would be removed</dd> 
<dt><b>--isar-privileged=False<b>,</b><b> --isar=False</b></b></dt> 
<dd>Use ISAR (privileged) build directory layout</dd> 
<dt><b>--isar-rootless=False</b></dt> 
<dd>Use ISAR (rootless) build directory layout</dd>
</dl><h2>SEE ALSO</h2>
<p><b>kas-plugin-cleanall</b>, <b>kas-plugin-cleansstate</b>, <b>kas-plugin-purge</b></p> <h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
