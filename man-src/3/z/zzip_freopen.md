---
title: "zzip_freopen(3)"
name: "zzip_freopen"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_freopen/"
description: "zzip_fopen, zzip_freopen – start usage."
---

<p>zzip_fopen, zzip_freopen – start usage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
ZZIP_FILE*
zzip_fopen(zzip_char_t* filename, zzip_char_t* mode)
ZZIP_FILE*
zzip_freopen(zzip_char_t* filename, zzip_char_t* mode, ZZIP_FILE* stream)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_fopen</i> function will <i><a href="/docs/linux/man/3-fopen/">fopen</a>(3)</i> a real/zipped file.</p>
<p> <br/> It has some magic functionality builtin - it will first try to open the given &lt;emphasis&gt;filename&lt;/emphasis&gt; as a normal file. If it does not exist, the given path to the filename (if any) is split into its directory-part and the file-part. A &quot;.zip&quot; extension is then added to the directory-part to create the name of a zip-archive. That zip-archive (if it exists) is being searched for the file-part, and if found a zzip-handle is returned.</p>
<p> <br/> Note that if the file is found in the normal fs-directory the returned structure is mostly empty and the <i>zzip_read</i> call will use the libc <i><a href="/docs/linux/man/2-read/">read</a>(2)</i> to obtain data. Otherwise a <i>zzip_file_open</i> is performed and any error mapped to <i><a href="/docs/linux/man/3-errno/">errno</a>(3)</i>.</p>
<p> <br/> unlike the posix-wrapper <i>zzip_open</i> the mode-argument is a string which allows for more freedom to support the extra zzip modes called ZZIP_CASEINSENSITIVE and ZZIP_IGNOREPATH. Currently, this <i>zzip_fopen</i> call will convert the following characters in the mode-string into their corrsponding mode-bits:</p>
<p> <br/> <i> &quot;r&quot; : O_RDONLY : </i> read-only</p>
<p> <br/> <i> &quot;b&quot; : O_BINARY : </i> binary (win32 specific)</p>
<p> <br/> <i> &quot;f&quot; : O_NOCTTY : </i> no char device (unix)</p>
<p> <br/> <i> &quot;i&quot; : ZZIP_CASELESS : </i> inside zip file</p>
<p> <br/> <i> &quot;*&quot; : ZZIP_NOPATHS : </i> inside zip file only</p>
<p> <br/> all other modes will be ignored for zip-contained entries but they are transferred for compatibility and portability, including these extra sugar bits:</p>
<p> <br/> <i> &quot;x&quot; : O_EXCL :</i> fail if file did exist</p>
<p> <br/> <i> &quot;s&quot; : O_SYNC :</i> synchronized access</p>
<p> <br/> <i> &quot;n&quot; : O_NONBLOCK :</i> nonblocking access</p>
<p> <br/> <i> &quot;z#&quot; : compression level :</i> for zlib</p>
<p> <br/> <i> &quot;g#&quot; : group access :</i> unix access bits</p>
<p> <br/> <i> &quot;u#&quot; : owner access :</i> unix access bits</p>
<p> <br/> <i> &quot;o#&quot; : world access :</i> unix access bits</p>
<p> <br/> ... the access bits are in traditional unix bit format with 7 = read/write/execute, 6 = read/write, 4 = read-only.</p>
<p> <br/> The default access mode is 0664, and the compression level is ignored since the lib can not yet write zip files, otherwise it would be the initialisation value for the zlib deflateInit where 0 = no-compression, 1 = best-speed, 9 = best-compression.</p>
<p> <br/> The <i>zzip_fopen</i> function returns a new zzip-handle (use <i>zzip_close</i> to return it). On error the <i>zzip_fopen</i> function will return null setting <i><a href="/docs/linux/man/3-errno/">errno</a>(3)</i>.</p>
<p> <br/> The <i>zzip_freopen</i> function receives an additional argument pointing to a ZZIP_FILE* being already in use. If this extra argument is null then the <i>zzip_freopen</i> function is identical with calling <i>zzip_fopen</i></p>
<p> <br/> Per default, the old file stream is closed and only the internal structures associated with it are kept. These internal structures may be reused for the return value, and this is a lot quicker when the filename matches a zipped file that is incidentally in the very same zip arch as the old filename wrapped in the stream struct.</p>
<p> <br/> That's simply because the zip arch's central directory does not need to be read again. As an extension for the <i>zzip_freopen</i> function, if the mode-string contains a &quot;q&quot; then the old stream is not closed but left untouched, instead it is only given as a hint that a new file handle may share/copy the zip arch structures of the old file handle if that is possible, i.e when they are in the same zip arch.</p>
<p> <br/> The <i>zzip_freopen</i> function returns a new zzip-handle (use <i>zzip_close</i> to return it). On error the <i>zzip_freopen</i> function will return null setting <i><a href="/docs/linux/man/3-errno/">errno</a>(3)</i>.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>

 <h2>SEE ALSO</h2><p> fopen(2)</p>
