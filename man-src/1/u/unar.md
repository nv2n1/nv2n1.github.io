---

title: "unar(1)"
name: "unar"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unar/"
description: "unar – extract archive file contents"
---

<p>unar – extract archive file contents</p> <h2>SYNOPSIS</h2>
<pre><code>unar [OPTION]... ARCHIVE [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Extract <i>FILE</i>s or the contents of <i>ARCHIVE</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>-output-directory</b> <i>DIRECTORY</i></dt> 
<dd>The directory to write the contents of the archive to. Defaults to the current directory.</dd> 
<dt><b>-f</b>, <b>-force-overwrite</b></dt> 
<dd>Always overwrite files when a file to be unpacked already exists on disk. By default, the program asks the user if possible, otherwise skips the file.</dd> 
<dt><b>-r</b>, <b>-force-rename</b></dt> 
<dd>Always rename files when a file to be unpacked already exists on disk.</dd> 
<dt><b>-s</b>, <b>-force-skip</b></dt> 
<dd>Always skip files when a file to be unpacked already exists on disk.</dd> 
<dt><b>-d</b>, <b>-force-directory</b></dt> 
<dd>Always create a containing directory for the contents of the unpacked archive. By default, a directory is created if there is more than one top-level file or folder.</dd> 
<dt><b>-D</b>, <b>-no-directory</b></dt> 
<dd>Never create a containing directory for the contents of the unpacked archive.</dd> 
<dt><b>-p</b>, <b>-password</b> <i>PASSWORD</i></dt> 
<dd>The password to use for decrypting protected archives.</dd> 
<dt><b>-e</b>, <b>-encoding</b> <i>ENCODING</i></dt> 
<dd>The encoding to use for filenames in the archive, when it is not known. If not specified, the program attempts to auto-detect the encoding used. Use &quot;help&quot; or &quot;list&quot; as the argument to give a listing of all supported encodings.</dd> 
<dt><b>-E</b>, <b>-password-encoding</b> <i>ENCODING</i></dt> 
<dd>The encoding to use for the password for the archive, when it is not known. If not specified, then either the encoding given by the -encoding option or the auto-detected encoding is used.</dd> 
<dt><b>-i</b>, <b>-indexes</b></dt> 
<dd>Instead of specifying the files to list as filenames or wildcard patterns, specify them as indexes, as output by lsar.</dd> 
<dt><b>-nr</b>, <b>-no-recursion</b></dt> 
<dd>Do not attempt to extract archives contained in other archives. For instance, when unpacking a .tar.gz file, only unpack the .tar file and not its contents.</dd> 
<dt><b>-t</b>, <b>-copy-time</b></dt> 
<dd>Copy the file modification time from the archive file to the containing directory, if one is created.</dd> 
<dt><b>-k</b>, <b>-forks visible</b>|<b>hidden</b>|<b>skip</b></dt> 
<dd>How to handle Mac OS resource forks. <b>visible</b> creates AppleDouble files with the extension &quot;.rsrc&quot;, <b>hidden</b> creates AppleDouble files with the prefix &quot;._&quot;, and <b>skip</b> discards all resource forks. Defaults to <b>visible</b>.</dd> 
<dt><b>-q</b>, <b>-quiet</b></dt> 
<dd>Run in quiet mode.</dd> 
<dt><b>-v</b>, <b>-version</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b>-h</b>, <b>-help</b></dt> 
<dd>Display help information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lsar/">lsar</a></b>(1)</p>
