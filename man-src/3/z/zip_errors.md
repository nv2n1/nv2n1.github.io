---
title: "zip_errors(3)"
name: "zip_errors"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_errors/"
description: "zip_errors – list of all libzip error codes"
---

<p><code>zip_errors</code> – list of all libzip error codes</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The following error codes are used by libzip:</p>
<dl> 
<dt>[<code>ZIP_ER_CANCELLED</code>]</dt> 
<dd>Operation cancelled.</dd> 
<dt>[<code>ZIP_ER_CHANGED</code>]</dt> 
<dd>Entry has been changed.</dd> 
<dt>[<code>ZIP_ER_CLOSE</code>]</dt> 
<dd>Closing zip archive failed.</dd> 
<dt>[<code>ZIP_ER_COMPNOTSUPP</code>]</dt> 
<dd>Compression method not supported.</dd> 
<dt>[<code>ZIP_ER_COMPRESSED_DATA</code>]</dt> 
<dd>Compressed data invalid.</dd> 
<dt>[<code>ZIP_ER_CRC</code>]</dt> 
<dd>CRC error.</dd> 
<dt>[<code>ZIP_ER_DATA_LENGTH</code>]</dt> 
<dd>Unexpected length of data.</dd> 
<dt>[<code>ZIP_ER_DELETED</code>]</dt> 
<dd>Entry has been deleted.</dd> 
<dt>[<code>ZIP_ER_ENCRNOTSUPP</code>]</dt> 
<dd>Encryption method not supported.</dd> 
<dt>[<code>ZIP_ER_EOF</code>]</dt> 
<dd>Premature end of file.</dd> 
<dt>[<code>ZIP_ER_EXISTS</code>]</dt> 
<dd>File already exists.</dd> 
<dt>[<code>ZIP_ER_INCONS</code>]</dt> 
<dd>Zip archive inconsistent.</dd> 
<dt>[<code>ZIP_ER_INTERNAL</code>]</dt> 
<dd>Internal error.</dd> 
<dt>[<code>ZIP_ER_INUSE</code>]</dt> 
<dd>Resource still in use.</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd>Invalid argument.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Malloc failure.</dd> 
<dt>[<code>ZIP_ER_MULTIDISK</code>]</dt> 
<dd>Multi-disk zip archives not supported.</dd> 
<dt>[<code>ZIP_ER_NOENT</code>]</dt> 
<dd>No such file.</dd> 
<dt>[<code>ZIP_ER_NOPASSWD</code>]</dt> 
<dd>No password provided.</dd> 
<dt>[<code>ZIP_ER_NOT_ALLOWED</code>]</dt> 
<dd>Not allowed in torrentzip.</dd> 
<dt>[<code>ZIP_ER_NOZIP</code>]</dt> 
<dd>Not a zip archive.</dd> 
<dt>[<code>ZIP_ER_OK</code>]</dt> 
<dd>No error.</dd> 
<dt>[<code>ZIP_ER_OPEN</code>]</dt> 
<dd>Can't open file.</dd> 
<dt>[<code>ZIP_ER_OPNOTSUPP</code>]</dt> 
<dd>Operation not supported.</dd> 
<dt>[<code>ZIP_ER_RDONLY</code>]</dt> 
<dd>Read-only archive.</dd> 
<dt>[<code>ZIP_ER_READ</code>]</dt> 
<dd>Read error.</dd> 
<dt>[<code>ZIP_ER_REMOVE</code>]</dt> 
<dd>Can't remove file.</dd> 
<dt>[<code>ZIP_ER_RENAME</code>]</dt> 
<dd>Renaming temporary file failed.</dd> 
<dt>[<code>ZIP_ER_SEEK</code>]</dt> 
<dd>Seek error.</dd> 
<dt>[<code>ZIP_ER_TELL</code>]</dt> 
<dd>Tell error.</dd> 
<dt>[<code>ZIP_ER_TMPOPEN</code>]</dt> 
<dd>Failure to create temporary file.</dd> 
<dt>[<code>ZIP_ER_TRUNCATED_ZIP</code>]</dt> 
<dd>Possibly truncated or corrupted zip archive.</dd> 
<dt>[<code>ZIP_ER_WRITE</code>]</dt> 
<dd>Write error.</dd> 
<dt>[<code>ZIP_ER_WRONGPASSWD</code>]</dt> 
<dd>Wrong password provided.</dd> 
<dt>[<code>ZIP_ER_ZIPCLOSED</code>]</dt> 
<dd>Containing zip archive was closed.</dd> 
<dt>[<code>ZIP_ER_ZLIB</code>]</dt> 
<dd>Zlib error.</dd>
</dl> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
