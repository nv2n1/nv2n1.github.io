---
title: "miio-extract-tokens(1)"
name: "miio-extract-tokens"
section: "1"
letter: "m"
url: "/docs/linux/man/1-miio-extract-tokens/"
description: "miio-extract-tokens – Reads device information out from an sqlite3 DB."
---

<p>miio-extract-tokens – Reads device information out from an sqlite3 DB.</p> <h2>SYNOPSIS</h2>
<pre><code>miio-extract-tokens [OPTIONS] BACKUP</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Reads device information out from an sqlite3 DB.</dd> 
 
<dd>If the given file is an Android backup (.ab), the database will be extracted automatically. If the given file is an iOS backup, the tokens will be extracted (and decrypted if needed) automatically.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--write-to-disk</b> FILENAME</dt> 
<dd>writes sqlite3 db to a file for debugging</dd> 
<dt><b>--password</b> TEXT</dt> 
<dd>password if the android database is encrypted</dd> 
<dt><b>--dump-all</b></dt> 
<dd>dump devices without ip addresses</dd> 
<dt><b>--dump-raw</b></dt> 
<dd>dumps raw rows</dd> 
<dt><b>--help</b></dt> 
<dd>Show this message and exit.</dd>
</dl>
