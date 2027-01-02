---
title: "summer(1)"
name: "summer"
section: "1"
letter: "s"
url: "/docs/linux/man/1-summer/"
description: "summer – print checksum and system metainformation for files"
---

<p>summer – print checksum and system metainformation for files</p> <h2>SYNOPSIS</h2>
<pre><code>summer -ACDbfqtx [startpoint...]</code></pre><h2>DESCRIPTION</h2>
<p><b>summer</b> prints the MD5 checksum of the contents, and the system metainformation (ownership, permissions, timestamps, etc.), for a file, or recursively for a whole directory tree.</p>
<p>Each command line argument should be a file or directory to be processed; if it is a directory then it will be processed and then its contents will also be processed, recursively. If no <i>startpoint</i>s are specified on the command line then <b>summer</b> will read a list of newline-separated startpoints from standard input.</p>
<p>Since <b>summer</b> correctly handles devices, FIFOs and other non-regular files it is useful for generating and comparing summaries of arbitrary directory trees where md5sum alone would not be.</p> <h2>OUTPUT FORMAT</h2>
<p><b>summer</b> prints one line of information for each filesystem object it processes. Each line has the following columns:</p>
<table> <tr> <td></td> <td>MD5 checksum (in hex) or file type information</td> </tr> <tr> <td></td> <td>Size of file in bytes</td> </tr> <tr> <td></td> <td>File access rights (in octal)</td> </tr> <tr> <td></td> <td>User ID of owner (in decimal)</td> </tr> <tr> <td></td> <td>Group ID of owner (in decimal)</td> </tr> <tr> <td></td> <td>atime (time of last access, decimal time_t)</td> </tr> <tr> <td></td> <td>mtime (time of last modification)</td> </tr> <tr> <td></td> <td>ctime (time of last status change)</td> </tr> <tr> <td></td> <td>Filename</td> </tr>
</table>
<p>For regular files, the first column is the md5sum. For directories, pipes, symlinks and sockets it is the literal string <b>dir</b>, <b>mountpoint</b>, <b>pipe</b>, <b>symlink</b> or <b>socket</b> as appropriate. For devices it begins with <b>c</b> for character or <b>b</b> for block devices, followed by the device number as a single 32 bit hex number and as four separate 8 bit decimal numbers (most significant first).</p>
<p>Note that any bytes in the filename other than printing 7-bit ASCII are escaped using <b>\x</b><i>NN</i> syntax, where <i>NN</i> are two hex digits; backslashes are also escaped in this way. This makes the output unambiguous. Filenames will be relative if the relevant <i>startpoint</i> was relative, and absolute if it was absolute.</p>
<p>For symlinks the filename column is followed by `<b> -&gt; </b>' (note the spaces) and the target of the link, again escaped, as above.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>Do not print the atime (time of last access). The atime column will be omitted.</dd> 
<dt><b>-C</b></dt> 
<dd>Do not print the ctime (time of last status change). The ctime column will be omitted.</dd> 
<dt><b>-M</b></dt> 
<dd>Do not print the mtime (time of last modification). The mtime column will be omitted.</dd> 
<dt><b>-D</b></dt> 
<dd>Do not print directory sizes. The size column for directories will read <b>dir</b>.</dd> 
<dt><b>-b</b></dt> 
<dd>Do not print mtime (time of last modification) for symbolic links. The mtime field for symbolic links will read <b>link</b>.</dd> 
<dt><b>-B</b></dt> 
<dd>Do not print any times for special files, symlinks, sockets, or fifos. The atime, mtime and ctime fields for these objects will read <b>char</b>, <b>block</b>, <b>link</b>, <b>sock</b> or <b>pipe</b> instead.</dd> 
<dt><b>-f</b></dt> 
<dd>Include information about errors encountered (for example, unreadable files) in the output, and continue processing. The default is to print error information to standard error and stop immediately an error is encountered.</dd> 
<dt><b>-x</b></dt> 
<dd>Do not cross mountpoints while recursing into subdirectories. Startpoints which are mountpoints <i>are</i> descended into.</dd> 
<dt><b>-q</b></dt> 
<dd>Suppress the progress information which <b>summer</b> normally prints to standard error.</dd> 
<dt><b>-t</b></dt> 
<dd>Set the field separator between the information and the filename to a tab character (default is space).</dd> 
<dt><b>-f</b></dt> 
<dd>Normally any errors (problems accessing files including nonexistent startpoings, and the like) are fatal; an error message is reported to stderr. <p>With <b>-f</b> errors are nonfatal and the problems are reported inline. The filesystem object with the problem is reported in the normal way except that instead of the checksum, the string <b>\[</b><i>problem</i>[<b>:</b> <i>details</i>]<b>]</b> appears. Fields whose value could not be determined are printed as <b>?</b>.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>Print a brief usage message to stderr (and do nothing else, exiting nonzero).</dd>
</dl> <h2>PARSING THE OUTPUT</h2>
<p>If the first character in the line is <b>\[</b>, then the first (checksum or type) field is everything until the first subsequent <b>]</b>; this may be of variable length and will be followed by one or more spaces. Otherwise the first field has a fixed width: 64 characters, the size of an MD5 checksum represented in hex, and is followed by a single space.</p>
<p>The metadata fields are space-separated but are also space-padded to a minimum width: 10 characters for sizes and times and ids; 4 characters for the mode.</p>
<p>The filename field, and optional link target information, are of variable length, but they are escaped so that they do not contain spaces.</p> <h2>AUTHOR</h2>
<p><b>summer</b> is <br/> Copyright (C) 2003-2007 Ian Jackson &lt;ian@chiark.greenend.org.uk&gt;</p>
<p>This manpage was written by Peter Maydell and subsequently improved by Ian Jackson. It is <br/> Copyright (C) 2006 Peter Maydell &lt;pmaydell@chiark.greenend.org.uk&gt; <br/> Copyright (C) 2007 Ian Jackson &lt;ian@chiark.greenend.org.uk&gt;</p>
<p>This is free software, distributed under the GNU General Public Licence, version 3 or (at your option) any later version; see /usr/share/doc/chiark-utils-bin/copyright or /usr/share/common-licenses/GPL-3 for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
