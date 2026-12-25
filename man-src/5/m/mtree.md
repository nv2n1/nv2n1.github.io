---
title: "mtree(5)"
name: "mtree"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mtree/"
description: "mtree – format of mtree dir hierarchy files"
---

<p><code>mtree</code> – format of mtree dir hierarchy files</p> <h2>DESCRIPTION</h2>
<p>The <code>mtree</code> format is a textual format that describes a collection of filesystem objects. Such files are typically used to create or verify directory hierarchies.</p> <h3>General Format</h3>
<p>An <code>mtree</code> file consists of a series of lines, each providing information about a single filesystem object. Leading whitespace is always ignored.</p>
<p>When encoding file or pathnames, any backslash character or character outside of the 95 printable ASCII characters must be encoded as a backslash followed by three octal digits. When reading mtree files, any appearance of a backslash followed by three octal digits should be converted into the corresponding character.</p>
<p>Each line is interpreted independently as one of the following types:</p>
<dl> 
<dt>Blank</dt> 
<dd>Blank lines are ignored.</dd> 
<dt>Comment</dt> 
<dd>Lines beginning with <code>#</code> are ignored.</dd> 
<dt>Special</dt> 
<dd>Lines beginning with <code>/</code> are special commands that influence the interpretation of later lines.</dd> 
<dt>Relative</dt> 
<dd>If the first whitespace-delimited word has no <code>/</code> characters, it is the name of a file in the current directory. Any relative entry that describes a directory changes the current directory.</dd> 
<dt>dot-dot</dt> 
<dd>As a special case, a relative entry with the filename .. changes the current directory to the parent directory. Options on dot-dot entries are always ignored.</dd> 
<dt>Full</dt> 
<dd>If the first whitespace-delimited word has a <code>/</code> character after the first character, it is the pathname of a file relative to the starting directory. There can be multiple full entries describing the same file.</dd>
</dl>
<p>Some tools that process <code>mtree</code> files may require that multiple lines describing the same file occur consecutively. It is not permitted for the same file to be mentioned using both a relative and a full file specification.</p> <h3>Special commands</h3>
<p>Two special commands are currently defined:</p>
<dl> 
<dt><code>/set</code></dt> 
<dd>This command defines default values for one or more keywords. It is followed on the same line by one or more whitespace-separated keyword definitions. These definitions apply to all following files that do not specify a value for that keyword.</dd> 
<dt><code>/unset</code></dt> 
<dd>This command removes any default value set by a previous <code>/set</code> command. It is followed on the same line by one or more keywords separated by whitespace.</dd>
</dl> <h3>Keywords</h3>
<p>After the filename, a full or relative entry consists of zero or more whitespace-separated keyword definitions. Each such definition consists of a key from the following list immediately followed by an '=' sign and a value. Software programs reading mtree files should warn about unrecognized keywords.</p>
<p>Currently supported keywords are as follows:</p>
<dl> 
<dt><code>cksum</code></dt> 
<dd>The checksum of the file using the default algorithm specified by the <a href="/docs/linux/man/1-cksum/">cksum</a>(1) utility.</dd> 
<dt><code>device</code></dt> 
<dd>The device number for <b>block</b> or <b>char</b> file types. The value must be one of the following forms: <dl> 
<dt><var>format</var>,<var>major</var>,<var>minor</var>[,<var>subunit</var>]</dt> 
<dd>A device with <var>major</var>, <var>minor</var> and optional <var>subunit</var> fields. Their meaning is specified by the operating's system <var>format</var>. See below for valid formats.</dd> 
<dt><var>number</var></dt> 
<dd>Opaque number (as stored on the file system).</dd> </dl> <p>The following values for <var>format</var> are recognized: <b>native</b>, <b>386bsd</b>, <b>4bsd</b>, <b>bsdos</b>, <b>freebsd</b>, <b>hpux</b>, <b>isc</b>, <b>linux</b>, <b>netbsd</b>, <b>osf1</b>, <b>sco</b>, <b>solaris</b>, <b>sunos</b>, <b>svr3</b>, <b>svr4</b>, and <b>ultrix</b>.</p> <p>See mknod(8) for more details.</p> </dd> 
<dt><code>contents</code></dt> 
<dd>The full pathname of a file that holds the contents of this file.</dd> 
<dt><code>flags</code></dt> 
<dd>The file flags as a symbolic name. See chflags(1) for information on these names. If no flags are to be set the string “none” may be used to override the current default.</dd> 
<dt><code>gid</code></dt> 
<dd>The file group as a numeric value.</dd> 
<dt><code>gname</code></dt> 
<dd>The file group as a symbolic name.</dd> 
<dt><code>ignore</code></dt> 
<dd>Ignore any file hierarchy below this file.</dd> 
<dt><code>inode</code></dt> 
<dd>The inode number.</dd> 
<dt><code>link</code></dt> 
<dd>The target of the symbolic link when type=link.</dd> 
<dt><code>md5</code></dt> 
<dd>The MD5 message digest of the file.</dd> 
<dt><code>md5digest</code></dt> 
<dd>A synonym for <code>md5</code>.</dd> 
<dt><code>mode</code></dt> 
<dd>The current file's permissions as a numeric (octal) or symbolic value.</dd> 
<dt><code>nlink</code></dt> 
<dd>The number of hard links the file is expected to have.</dd> 
<dt><code>nochange</code></dt> 
<dd>Make sure this file or directory exists but otherwise ignore all attributes.</dd> 
<dt><code>optional</code></dt> 
<dd>The file is optional; do not complain about the file if it is not in the file hierarchy.</dd> 
<dt><code>resdevice</code></dt> 
<dd>The “resident” device number of the file, e.g. the ID of the device that contains the file. Its format is the same as the one for <code>device</code>.</dd> 
<dt><code>ripemd160digest</code></dt> 
<dd>The RIPEMD160 message digest of the file.</dd> 
<dt><code>rmd160</code></dt> 
<dd>A synonym for <code>ripemd160digest</code>.</dd> 
<dt><code>rmd160digest</code></dt> 
<dd>A synonym for <code>ripemd160digest</code>.</dd> 
<dt><code>sha1</code></dt> 
<dd>The FIPS 160-1 (“SHA-1”) message digest of the file.</dd> 
<dt><code>sha1digest</code></dt> 
<dd>A synonym for <code>sha1</code>.</dd> 
<dt><code>sha256</code></dt> 
<dd>The FIPS 180-2 (“SHA-256”) message digest of the file.</dd> 
<dt><code>sha256digest</code></dt> 
<dd>A synonym for <code>sha256</code>.</dd> 
<dt><code>sha384</code></dt> 
<dd>The FIPS 180-2 (“SHA-384”) message digest of the file.</dd> 
<dt><code>sha384digest</code></dt> 
<dd>A synonym for <code>sha384</code>.</dd> 
<dt><code>sha512</code></dt> 
<dd>The FIPS 180-2 (“SHA-512”) message digest of the file.</dd> 
<dt><code>sha512digest</code></dt> 
<dd>A synonym for <code>sha512</code>.</dd> 
<dt><code>size</code></dt> 
<dd>The size, in bytes, of the file.</dd> 
<dt><code>time</code></dt> 
<dd>The last modification time of the file.</dd> 
<dt><code>type</code></dt> 
<dd>The type of the file; may be set to any one of the following:  <dl> 
<dt><code>block</code></dt> 
<dd>block special device</dd> 
<dt><code>char</code></dt> 
<dd>character special device</dd> 
<dt><code>dir</code></dt> 
<dd>directory</dd> 
<dt><code>fifo</code></dt> 
<dd>fifo</dd> 
<dt><code>file</code></dt> 
<dd>regular file</dd> 
<dt><code>link</code></dt> 
<dd>symbolic link</dd> 
<dt><code>socket</code></dt> 
<dd>socket</dd> </dl> </dd> 
<dt><code>uid</code></dt> 
<dd>The file owner as a numeric value.</dd> 
<dt><code>uname</code></dt> 
<dd>The file owner as a symbolic name.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cksum/">cksum</a>(1), <a href="/docs/linux/man/1-find/">find</a>(1), mtree(8)</p> <h2>HISTORY</h2>
<p>The <code>mtree</code> utility appeared in 4.3BSD-Reno. The MD5 digest capability was added in FreeBSD 2.1, in response to the widespread use of programs which can spoof <a href="/docs/linux/man/1-cksum/">cksum</a>(1). The SHA-1 and RIPEMD160 digests were added in FreeBSD 4.0, as new attacks have demonstrated weaknesses in MD5. The SHA-256 digest was added in FreeBSD 6.0. Support for file flags was added in FreeBSD 4.0, and mostly comes from NetBSD. The “full” entry format was added by NetBSD.</p>
