---
title: "textpack(1)"
name: "textpack"
section: "1"
letter: "t"
url: "/docs/linux/man/1-textpack/"
description: "textpack – Pack and unpack Flex files containing text"
---

<p>textpack – Pack and unpack Flex files containing text</p>
 <h2>SYNOPSIS</h2>
<p>textpack -c FLEXFILE [TEXTFILE]</p><p>textpack -x FLEXFILE [TEXTFILE]</p><h2>DESCRIPTION</h2>
<p>Text Flex files are used for the storage of strings by the games <i>Exult</i> supports. While <b>expack</b>(1) can operate on such files, using <b>textpack</b> to pack and unpack them is more comfortable.</p>
<p>The first parameter determines the mode of operation, <b>-c</b> stands for creation, <b>-x</b> for extraction.</p>
 <h3>Creation</h3>
<p><i>TEXTFILE</i> (or stdin if it is missing) is read and must conform to the file format (see below). <i>FLEXFILE</i> will be created containing the strings from this input.</p>
 <h3>Extraction</h3>
<p>The strings contained in <i>FLEXFILE</i> are extracted and written to <i>TEXTFILE</i> (if given, stdout otherwise) in the file format documented below.</p>
 <h3>File Format</h3>
<p>Empty lines, and lines starting with a pound sign (<b>#</b>) are ignored. Other lines must begin with a number, followed by a colon (<b>:</b>). The number is the index of the string and may be given either in decimal, in octal prefixed with <b>0</b>; or in hexadecimal prefixed with <b>0x</b>. Anything following the colon belongs to the string and gets stored in the Flex verbatim. Lines are limited in length to 1024 characters.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>textpack -x text.flx</b></dt> 
<dd>Writes all the strings contained in <b>text.flx</b> to stdout in the format discussed above.  </dd> 
<dt><b>textpack -c text.flx strings.list</b></dt> 
<dd>Reads <b>strings.list</b> and puts its contents into the Flex file <b>text.flx</b>  </dd>
</dl> <h3>Example text file</h3>
<p># An example <br/> 0:the zeroth string <br/> # strings may be empty <br/> 1: <br/> # holes are allowed, strings 2 to 16 will be empty <br/> 17:string seventeen <br/> # 13 hexadecimal == 19 decimal, 24 octal == 20 decimal <br/> 0x13:nineteen <br/> 024:twenty <br/> # numbers need not go up <br/> 18:eighteen <br/> # this will overwrite the definition from above <br/> 19:overwritten</p>
 <h2>AUTHOR</h2>
<p>This manpage was written by Robert Bihlmeyer. It may be freely redistributed and modified under the terms of the GNU General Public License version 2 or higher.</p>
 <h2>SEE ALSO</h2>
<p><b>expack</b>(1), <b>exult</b>(6)</p>
