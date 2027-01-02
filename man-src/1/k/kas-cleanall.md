---
title: "kas-cleanall(1)"
name: "kas-cleanall"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-cleanall/"
description: "kas-cleanall – kas cleanall command"
---

<p>kas-cleanall – kas cleanall command</p> <h2>SYNOPSIS</h2>
<pre><code>kas cleanall [-h] [--dry-run] [--isar-privileged | --isar-rootless] [config]</code></pre><h2>DESCRIPTION</h2>
<p>Clean build artifacts, sstate-cache and downloads.</p>
<p>Removes the build artifacts, empties the sstate cache and the downloads.</p> <h2>OPTIONS</h2>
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
<p><b>kas-plugin-clean</b>, <b>kas-plugin-cleansstate</b>, <b>kas-plugin-purge</b></p> <h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
