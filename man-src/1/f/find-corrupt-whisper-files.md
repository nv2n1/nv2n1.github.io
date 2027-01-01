---
title: "find-corrupt-whisper-files(1)"
name: "find-corrupt-whisper-files"
section: "1"
letter: "f"
url: "/docs/linux/man/1-find-corrupt-whisper-files/"
description: "find-corrupt-whisper-files – Find and (optionally) delete corrupt Whisper data files"
---

<p>find-corrupt-whisper-files – Find and (optionally) delete corrupt Whisper data files</p> <h2>SYNOPSIS</h2>
<pre><code>find-corrupt-whisper-files [-h] [--delete-corrupt] [--verbose] WHISPER_DIR [WHISPER_DIR ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command searches for corrupted whisper files in supplied directories.</p>
<p>The options are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--delete-corrupt</b></dt> 
<dd>Delete reported files.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Display progress info.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the embedded help.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>whisper</b> is a fixed size database, created by Chris Davis.</p>
<p>This manual page was written by Alexandre Rossi &lt;niol@zincube.net&gt;, for the Debian project (but may be used by others).</p>
