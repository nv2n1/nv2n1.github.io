---
title: "kas-purge(1)"
name: "kas-purge"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-purge/"
description: "kas-purge – kas purge command"
---

<p>kas-purge – kas purge command</p> <h2>SYNOPSIS</h2>
<pre><code>kas purge [-h] [--dry-run] [--isar-privileged | --isar-rootless]
          [--preserve-repo-refs]
          [config]</code></pre><h2>DESCRIPTION</h2>
<p>Purge all data managed by kas, including managed repos.</p>
<p>Clears the contents of the build directory, sstate-cache, downloads and the repos managed by kas (including referenced repos in <b>KAS_REPO_REF_DIR</b>, if set). In <b>KAS_WORK_DIR</b> it will remove the default configuration file and the <b>KAS_BUILD_DIR</b> (if present). To preserve the reference repositories, run with <b>--preserve-repo-refs</b>. This command requires a configuration file to locate the managed repos.</p>
<p><b>Note:</b></p> <p>Before purging, kas needs to checkout and resolve all repos to locate the repos managed by kas.</p><h2>OPTIONS</h2>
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
<dt><b>--preserve-repo-refs=False</b></dt> 
<dd>Do not remove the reference repositories</dd>
</dl><h2>SEE ALSO</h2>
<p><b>kas-plugin-clean</b>, <b>kas-plugin-cleanall</b>, <b>kas-plugin-cleansstate</b></p> <h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
