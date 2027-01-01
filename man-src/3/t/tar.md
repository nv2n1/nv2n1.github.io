---
title: "tar(3)"
name: "tar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tar/"
description: "tar – Tar file creation, extraction & manipulation"
---

<p>tar – Tar file creation, extraction &amp; manipulation</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require tar ?0.13?</p><p>::tar::contents tarball ?-chan? ?-gzip?</p><p>::tar::stat tarball ?file? ?-chan? ?-gzip?</p><p>::tar::untar tarball args</p><p>::tar::get tarball fileName ?-chan? ?-gzip?</p><p>::tar::create tarball files args</p><p>::tar::add tarball files args</p><p>::tar::remove tarball files</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><i>Note</i>: Starting with version 0.8 the tar reader commands (contents, stats, get, untar) support the GNU LongName extension (header type ´L') for large paths.</p> <h2>BEWARE</h2>
<p>For all commands, when using <b>-chan</b> ...</p>
<dl> 
<dt>[1]</dt> 
<dd>It is assumed that the channel was opened for reading, and configured for binary input.</dd> 
<dt>[2]</dt> 
<dd>It is assumed that the channel position is at the beginning of a legal tar file.</dd> 
<dt>[3]</dt> 
<dd>The commands will <i>modify</i> the channel position as they perform their task.</dd> 
<dt>[4]</dt> 
<dd>The commands will <i>not</i> close the channel.</dd> 
<dt>[5]</dt> 
<dd>In other words, the commands leave the channel in a state very likely unsuitable for use by further <b>tar</b> commands. Still doing so will very likely results in errors, bad data, etc. pp.</dd> 
<dt>[6]</dt> 
<dd>It is the responsibility of the user to seek the channel back to a suitable position.</dd> 
<dt>[7]</dt> 
<dd>When using a channel transformation which is not generally seekable, for example <b>gunzip</b>, then it is the responsibility of the user to (a) unstack the transformation before seeking the channel back to a suitable position, and (b) for restacking it after.</dd>
</dl>
<p>Regarding support for gzip compression:</p>
<dl> 
<dt>[1]</dt> 
<dd>Errors are thrown when attempting to read from compressed tar archives while compression support (i.e. <b>::zlib</b>) is not available.</dd> 
<dt>[2]</dt> 
<dd>Errors are thrown when attempting to read an uncompressed tar archive when compression is requested by the user (<b>-gzip</b>). <p>No errors are thrown when attempting to read a compressed tar archive when compression was not requested, and is supported. In that case the commands automatically activate the code handling the compression.</p> </dd> 
<dt>[3]</dt> 
<dd>Errors are thrown when attempting to edit compressed tar archives. See the commands <b>tar::add</b>, and <b>tar::remove</b>. This is not supported.</dd> 
<dt>[4]</dt> 
<dd>Creation of compressed tar archives however is supported, as this sequentially writes the archive, allowing for streaming compression.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>::tar::contents</b> <i>tarball</i> ?<b>-chan</b>? ?<b>-gzip</b>?</dt> 
<dd>Returns a list of the files contained in <i>tarball</i>. The order is not sorted and depends on the order files were stored in the archive. <p>If the option <b>-chan</b> is present <i>tarball</i> is interpreted as an open channel. It is assumed that the channel was opened for reading, and configured for binary input. The command will <i>not</i> close the channel.</p> </dd> 
<dt><b>::tar::stat</b> <i>tarball</i> ?file? ?<b>-chan</b>? ?<b>-gzip</b>?</dt> 
<dd>Returns a nested dict containing information on the named ?file? in <i>tarball</i>, or all files if none is specified. The top level are pairs of filename and info. The info is a dict with the keys &quot;<b>mode</b> <b>uid</b> <b>gid</b> <b>size</b> <b>mtime</b> <b>type</b> <b>linkname</b> <b>uname</b> <b>gname</b> <b>devmajor</b> <b>devminor</b>&quot;</dd>
</dl> <pre>% ::tar::stat tarball.tar
foo.jpg {mode 0644 uid 1000 gid 0 size 7580 mtime 811903867 type file linkname {} uname user gname wheel devmajor 0 devminor 0}
</pre> <p>If the option <b>-chan</b> is present <i>tarball</i> is interpreted as an open channel. It is assumed that the channel was opened for reading, and configured for binary input. The command will <i>not</i> close the channel.</p>
<dl> 
<dt><b>::tar::untar</b> <i>tarball</i> <i>args</i></dt> 
<dd>Extracts <i>tarball</i>. <i>-file</i> and <i>-glob</i> limit the extraction to files which exactly match or pattern match the given argument. No error is thrown if no files match. Returns a list of filenames extracted and the file size. The size will be null for non regular files. Leading path seperators are stripped so paths will always be relative.</dd>
</dl> <dl> 
<dt><b>-dir</b> dirName</dt> 
<dd>Directory to extract to. Uses <b>pwd</b> if none is specified</dd> 
<dt><b>-file</b> fileName</dt> 
<dd>Only extract the file with this name. The name is matched against the complete path stored in the archive including directories.</dd> 
<dt><b>-glob</b> pattern</dt> 
<dd>Only extract files patching this glob style pattern. The pattern is matched against the complete path stored in the archive.</dd> 
<dt><b>-nooverwrite</b></dt> 
<dd>Dont overwrite files that already exist</dd> 
<dt><b>-nomtime</b></dt> 
<dd>Leave the file modification time as the current time instead of setting it to the value in the archive.</dd> 
<dt><b>-noperms</b></dt> 
<dd>In Unix, leave the file permissions as the current umask instead of setting them to the values in the archive.</dd> 
<dt><b>-chan</b></dt> 
<dd>If this option is present <i>tarball</i> is interpreted as an open channel. It is assumed that the channel was opened for reading, and configured for binary input. The command will <i>not</i> close the channel.</dd>
</dl>  <pre>% foreach {file size} [::tar::untar tarball.tar -glob *.jpg] {
puts &quot;Extracted $file ($size bytes)&quot;
}
</pre> <dl> 
<dt><b>::tar::get</b> <i>tarball</i> <i>fileName</i> ?<b>-chan</b>? ?<b>-gzip</b>?</dt> 
<dd>Returns the contents of <i>fileName</i> from the <i>tarball</i>.  </dd>
</dl> <pre>% set readme [::tar::get tarball.tar doc/README] {
% puts $readme
}
</pre> <p>If the option <b>-chan</b> is present <i>tarball</i> is interpreted as an open channel. It is assumed that the channel was opened for reading, and configured for binary input. The command will <i>not</i> close the channel.</p>
<p>An error is thrown when <i>fileName</i> is not found in the tar archive.</p>
<dl> 
<dt><b>::tar::create</b> <i>tarball</i> <i>files</i> <i>args</i></dt> 
<dd>Creates a new tar file containing the <i>files</i>. <i>files</i> must be specified as a single argument which is a proper list of filenames.</dd>
</dl> <dl> 
<dt><b>-dereference</b></dt> 
<dd>Normally <b>create</b> will store links as an actual link pointing at a file that may or may not exist in the archive. Specifying this option will cause the actual file point to by the link to be stored instead.</dd> 
<dt><b>-chan</b></dt> 
<dd>If this option is present <i>tarball</i> is interpreted as an open channel. It is assumed that the channel was opened for writing, and configured for binary output. The command will <i>not</i> close the channel.</dd>
</dl>  <pre>% ::tar::create new.tar [glob -nocomplain file*]
% ::tar::contents new.tar
file1 file2 file3
</pre> <dl> 
<dt><b>::tar::add</b> <i>tarball</i> <i>files</i> <i>args</i></dt> 
<dd>Appends <i>files</i> to the end of the existing <i>tarball</i>. <i>files</i> must be specified as a single argument which is a proper list of filenames.</dd>
</dl> <dl> 
<dt><b>-dereference</b></dt> 
<dd>Normally <b>add</b> will store links as an actual link pointing at a file that may or may not exist in the archive. Specifying this option will cause the actual file point to by the link to be stored instead.</dd> 
<dt><b>-prefix</b> string</dt> 
<dd>Normally <b>add</b> will store files under exactly the name specified as argument. Specifying a ?-prefix? causes the <i>string</i> to be prepended to every name.</dd> 
<dt><b>-quick</b></dt> 
<dd>The only sure way to find the position in the <i>tarball</i> where new files can be added is to read it from start, but if <i>tarball</i> was written with a &quot;blocksize&quot; of 1 (as this package does) then one can alternatively find this position by seeking from the end. The ?-quick? option tells <b>add</b> to do the latter.</dd>
</dl> 
<dl> 
<dt><b>::tar::remove</b> <i>tarball</i> <i>files</i></dt> 
<dd>Removes <i>files</i> from the <i>tarball</i>. No error will result if the file does not exist in the tarball. Directory write permission and free disk space equivalent to at least the size of the tarball will be needed.</dd>
</dl> <pre>% ::tar::remove new.tar {file2 file3}
% ::tar::contents new.tar
file3
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tar</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>archive, tape archive, tar</p> <h2>CATEGORY</h2>
<p>File formats</p>
