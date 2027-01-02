---
title: "aft-mtp-cli(1)"
name: "aft-mtp-cli"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aft-mtp-cli/"
description: "aft-mtp-cli – reliable MTP client with minimalistic UI"
---

<p>aft-mtp-cli – reliable MTP client with minimalistic UI</p> <h2>SYNOPSIS</h2>
<pre><code>aft-mtp-cli [options]</code></pre><h2>DESCRIPTION</h2>
<p>Android-File-Transfer is a reliable MTP client with minimalistic UI. Its features are: 1. Simple Qt UI with progress dialogs. 2. FUSE wrapper, supporting partial read/writes, allowing instant access to your files. 3. No file size limits. 4. Automatically renames album cover to make it visible from media player. 5. USB ‘Zerocopy’ support found in recent Linux kernel (no user/kernel data copying). 6. No extra dependencies (e.g. libptp/libmtp). 7. Available as static/shared library. 8. Command line tool (aft-mtp-cli).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Show debug output</dd> 
<dt><b>-i, --interactive</b></dt> 
<dd>Force interactive mode</dd> 
<dt><b>-b, --batch</b></dt> 
<dd>Batch command processing</dd> 
<dt><b>-e, --events</b></dt> 
<dd>Allow event processing</dd> 
<dt><b>-f, --input-file</b></dt> 
<dd>Use file to read input commands</dd> 
<dt><b>-C, --no-claim</b></dt> 
<dd>No usb interface claim</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version information</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>https://whoozle.github.io/android-file-transfer-linux/</b></p> <h2>AUTHOR</h2>
<p>android-file-transfer was written by Vladimir Menshakov.</p>
