---
title: "chdosattr(1)"
name: "chdosattr"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chdosattr/"
description: "chdosattr – change DOS file attributes"
---

<p>chdosattr – change DOS file attributes</p> <h2>SYNOPSIS</h2>
<pre><code>chdosattr [ -RVH ] ATTR FILES...</code></pre><h2>DESCRIPTION</h2>
<p><b>chdosattr</b> changes the following DOS attributes of files:</p>
<dl> 
 
<dd><b>r</b> (READONLY)</dd> 
 
<dd><b>h</b> (HIDDEN)</dd> 
 
<dd><b>s</b> (SYSTEM)</dd> 
 
<dd><b>a</b> (ARCHIVED)</dd>
</dl>
<p>The format of <i>ATTR</i> is in two parts, in the format of [<b>+-=</b>][<b>ahrs</b>], where the first part is the operator spec the second part the DOS attributes. The operator <b>+</b> causes the specified DOS attributes to be added the existing DOS attribute set; <b>-</b> causes them to be removed; and <b>=</b> causes them to be added and causes unmentioned DOS attributes to be removed. If the operator part is omitted, <b>=</b> is assumed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-R</b></dt> 
<dd>Change files and directories recursively</dd> 
<dt><b>-V</b></dt> 
<dd>Show version</dd> 
<dt><b>-H</b></dt> 
<dd>Show help  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success</dd> 
<dt><b>1</b></dt> 
<dd>when no file could modified</dd> 
<dt><b>2</b></dt> 
<dd>on usage error</dd> 
<dt><b>3</b></dt> 
<dd>when an error occurred but at least one file has been successfully modified  </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>The modification of the DOS attribute <b>s</b>(SYSTEM) requires <b>CAP_LINUX_IMMUTABLE</b>(see <a href="/docs/linux/man/7-capabilities/">capabilities</a>(7)).</p>

<p>For obvious reasons, the DOS attributes <b>s</b>(DIRECTORY) and <b>v</b>(VOLUME) cannot be altered.</p>
 <h2>NOTE</h2>
<p>In vFAT, exFAT and NTFS, only the READONLY attribute is controlled through owner write permission bit. Linux kernel always sets ARCHIVE on files it creates and modifies. HIDDEN and SYSTEM can only be controlled through <b> ioctl_fat</b>(2). <b>lsdosattr</b>(1) and <b>chdosattr</b>(1) are the wrappers for the ioctl.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1), <b><a href="/docs/linux/man/2-ioctl_fat/">ioctl_fat</a></b>(2) and the documentation on <b>ATTRIB</b> command in Microsoft Windows and various DOS.</p>
