---
title: "kw-backup(1)"
name: "kw-backup"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-backup/"
description: "kw-backup – Save and restore kw internal data -"
---

<p>kw-backup - Save and restore kw internal data -</p> <h2>SYNOPSIS</h2>
<pre><code>kw backup [&lt;path&gt;]
kw backup (-r | --restore) &lt;path&gt; [(-f | --force)]
kw backup (--verbose)</code></pre><h2>DESCRIPTION</h2> <p>If you provide a path, a tar.gz file will be generated and stored in <i>&lt;path&gt;</i>, containing all the data found in the <b>KW_DATA_DIR</b> folder. If no path is provided, then the backup will be stored in the current directory.</p><h2>OPTIONS</h2> <dl> 
<dt><b>-r, --restore &lt;path&gt;:</b></dt> 
<dd>This option allows you to recover all the data from kw, by extracting a tar.gz file located in <i>&lt;path&gt;</i> and storing it back again in the <b>KW_DATA_DIR</b> folder. If files with the same name are found during the restoration process, then it will by default ask you on how to proceed. To simply replace all files from <b>KW_DATA_DIR</b> with the backup, you may use the <i>--force</i> option.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode is an option that causes the kw program to display debug messages to track its progress. This functionality is very useful during the debugging process, allowing you to identify possible errors more easily.</dd>
</dl><h2>EXAMPLES</h2>
<p>To generate a backup file in your current directory, run:</p> 
<pre>kw backup
</pre>
<p>You can also specify the directory to save the backup. Let's say you want to save it into /documents/backup, then run:</p> 
<pre>kw backup /documents/backup
</pre>
<p>To restore a backup, use the <i>--restore</i> option. Suppose you want to restore the backup stored in /documents/backup/kw-backup-from-yesterday.tar.gz, run:</p> 
<pre>kw backup --restore /documents/backup/kw-backup-from-yesterday.tar.gz
</pre>
