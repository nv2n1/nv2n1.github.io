---

title: "lsar(1)"
name: "lsar"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsar/"
description: "lsar – list archive file contents"
---

<p>lsar – list archive file contents</p> <h2>SYNOPSIS</h2>
<pre><code>lsar [OPTION]... ARCHIVE...</code></pre><h2>DESCRIPTION</h2>
<p>List the contents of <i>ARCHIVE</i>s.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>-long</b></dt> 
<dd>Print more information about each file in the archive.</dd> 
<dt><b>-L</b>, <b>-verylong</b></dt> 
<dd>Print all available information about each file in the archive.</dd> 
<dt><b>-t</b>, <b>-test</b></dt> 
<dd>Test the integrity of the files in the archive, if possible.</dd> 
<dt><b>-p</b>, <b>-password</b> <i>PASSWORD</i></dt> 
<dd>The password to use for decrypting protected archives.</dd> 
<dt><b>-e</b>, <b>-encoding</b> <i>ENCODING</i></dt> 
<dd>The encoding to use for filenames in the archive, when it is not known. If not specified, the program attempts to auto-detect the encoding used. Use &quot;help&quot; or &quot;list&quot; as the argument to give a listing of all supported encodings.</dd> 
<dt><b>-E</b>, <b>-password-encoding</b> <i>ENCODING</i></dt> 
<dd>The encoding to use for the password for the archive, when it is not known. If not specified, then either the encoding given by the -encoding option or the auto-detected encoding is used.</dd> 
<dt><b>-pe</b>, <b>-print-encoding</b></dt> 
<dd>Print the auto-detected encoding and the confidence factor after the file list.</dd> 
<dt><b>-i</b>, <b>-indexes</b></dt> 
<dd>Instead of specifying the files to list as filenames or wildcard patterns, specify them as indexes.</dd> 
<dt><b>-j</b>, <b>-json</b></dt> 
<dd>Print the listing in JSON format.</dd> 
<dt><b>-ja</b>, <b>-json-ascii</b></dt> 
<dd>Print the listing in JSON format, encoded as pure ASCII text.</dd> 
<dt><b>-nr</b>, <b>-no-recursion</b></dt> 
<dd>Do not attempt to list the contents of archives contained in other archives. For instance, when listing a .tar.gz file, only list the .tar file and not its contents.</dd> 
<dt><b>-h</b>, <b>-help</b></dt> 
<dd>Display help information.</dd> 
<dt><b>-v</b>, <b>-version</b></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-unar/">unar</a></b>(1)</p>
