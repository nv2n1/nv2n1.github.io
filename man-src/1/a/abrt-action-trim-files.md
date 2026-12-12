---

title: "abrt-action-trim-files(1)"
name: "abrt-action-trim-files"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abrt-action-trim-files/"
description: "abrt-action-trim-files - Deletes old problem directories or files in specified directories until they are smaller than specified size."
---

abrt-action-trim-files - Deletes old problem directories or files in specified directories until they are smaller than specified size. 

<h2>SYNOPSIS</h2>

 

 <i>abrt-action-trim-files</i> [-v] [-d SIZE:DIR]... [-f SIZE:DIR]... [-p DIR] [FILE]...

<h2>OPTIONS</h2>

 

 -v
<dl>
<dd> Be more verbose. Can be given multiple times.</dd></dl>
 

 -d SIZE:DIR
<dl>
<dd> Delete problem directories in DIR. SIZE can be suffixed by k,m,g,t to specify kilo,mega,giga,terabytes.</dd></dl>
 

 -f SIZE:DIR
<dl>
<dd> Delete files in DIR</dd></dl>
 

 -p DIR
<dl>
<dd> Preserve DIR (never consider it for deletion)</dd></dl>
 

 FILE
<dl>
<dd> Preserve FILE (never consider it for deletion)</dd></dl>

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>
