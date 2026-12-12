---

title: "abrt-merge-pstoreoops(1)"
name: "abrt-merge-pstoreoops"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abrt-merge-pstoreoops/"
description: "abrt-merge-pstoreoops - Scans files for split oops message. Can print and/or delete them."
---

abrt-merge-pstoreoops - Scans files for split oops message. Can print and/or delete them. 

<h2>SYNOPSIS</h2>

 

 <i>abrt-merge-pstoreoops</i> [-v] [-od] FILE...

<h2>DESCRIPTION</h2>

 

 This tool takes list of files, reads all of the files, scans them for split oops messages and join oops parts to original oops message.

<h2>OPTIONS</h2>

 

 -o
<dl>
<dd> Print found oopses</dd></dl>
 

 -d
<dl>
<dd> Delete files with found oopses</dd></dl>
 

 -v, --verbose
<dl>
<dd> Be more verbose. Can be given multiple times.</dd></dl>

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>
