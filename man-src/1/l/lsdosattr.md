---
title: "lsdosattr(1)"
name: "lsdosattr"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsdosattr/"
description: "lsdosattr – list DOS file attributes"
---

<p>lsdosattr – list DOS file attributes</p> <h2>SYNOPSIS</h2>
<pre><code>lsdosattr [ -RadlVh ] [ FILES... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lsdosattr</b> lists the DOS attributes, size and VDL(valid data length) of files. The DOS attributes are</p>
<dl> 
 
<dd><b>r</b> (READONLY)</dd> 
 
<dd><b>h</b> (HIDDEN)</dd> 
 
<dd><b>s</b> (SYSTEM)</dd> 
 
<dd><b>v</b> (VOLUME)</dd> 
 
<dd><b>s</b> (DIRECTORY)</dd> 
 
<dd><b>a</b> (ARCHIVED)</dd>
</dl>
<p>Each file is shown in 4 columns that represent the attributes, size, VDL of the file. When the option <b>-l</b> is used, the columns are shown in the order of file name, size, VDL and long attributes.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-R</b></dt> 
<dd>List subdirectories recursively</dd> 
<dt><b>-a</b></dt> 
<dd>Do not ignore entries starting with a dot('.')</dd> 
<dt><b>-d</b></dt> 
<dd>List directories themselves, not their contents</dd> 
<dt><b>-l</b></dt> 
<dd>Use long attribute names instead of single character abbreviations</dd> 
<dt><b>-V</b></dt> 
<dd>Show version</dd> 
<dt><b>-h</b></dt> 
<dd>Show help  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success</dd> 
<dt><b>1</b></dt> 
<dd>when no file could be listed</dd> 
<dt><b>2</b></dt> 
<dd>on usage error</dd> 
<dt><b>3</b></dt> 
<dd>when an error occurred but at least one file was successfully listed  </dd>
</dl> <h2>NOTE</h2>
<p>Linux kernel does not provide a special interface for reading the VDL(valid data length). If the in-kernel exFAT implementation is &quot;VDL-aware&quot;, the VDL offset is treated as the start of the &quot;hole&quot;(<b>SEEK_HOLE</b>) that ranges to EOF. Therefore, the approximate VDL can be inferred from <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) and this is why <b>lsdosattr</b> merely prints the first hole it encounters as the VDL.</p>

<p>In vFAT, exFAT and NTFS, only the READONLY attribute is controlled through owner write permission bit. Linux kernel always sets ARCHIVE on files it creates and modifies. HIDDEN and SYSTEM can only be controlled through <b> ioctl_fat</b>(2). <b>lsdosattr</b>(1) and <b>chdosattr</b>(1) are the wrappers for the ioctl.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lsattr/">lsattr</a></b>(1), <b><a href="/docs/linux/man/2-ioctl_fat/">ioctl_fat</a></b>(2) and the documentation on <b>ATTRIB</b> command in Microsoft Windows and various DOS.</p>
