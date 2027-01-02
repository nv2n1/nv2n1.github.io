---
title: "bf_copy-sqlite(1)"
name: "bf_copy-sqlite"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bf_copy-sqlite/"
description: "bf_copy – shell script to copy a bogofilter working directory"
---

<p>bf_copy – shell script to copy a bogofilter working directory</p> <h2>SYNOPSIS</h2>
<pre><code>bf_copy [-c] source_dir destination_dir</code></pre><h2>DESCRIPTION</h2>
<p><b>bf_copy</b> copies a bogofilter working directory to another directory. Currently it copies the database files (*.db), related files (log.*), and DB_CONFIG (if present).</p> <h2>OPTIONS</h2>
<p>The <b>-c</b> option causes only active log files to be copied, not all. The default is to copy all log files.</p> <h2>EXIT STATUS</h2>
<p>The script exits with status code 0 if everything went well, and nonzero if it encountered trouble.</p> <h2>BUGS</h2>
<p>This script assumes all *.db files in the source directory are relevant and copies them. This may not match your actual configuration.</p> <h2>NOTES</h2>
<p>This script is meant for use with Berkeley DB and SQLite based bogofilter versions.</p>
<p>This script expects a SUSv2 compliant shell. Solaris systems should have the SUNWxcu4 package installed (when bogofilter is configured) so that /usr/xpg4/bin/sh can be used.</p> <h2>AUTHORS</h2>
<p>Matthias Andree</p>
