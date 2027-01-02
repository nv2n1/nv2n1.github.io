---
title: "tomac(1)"
name: "tomac"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tomac/"
description: "tomac – Transmit files to the Mac"
---

<p>tomac – Transmit files to the Mac</p> <h2>SYNOPSIS</h2>
<pre><code>tomac [ - options ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><i>tomac</i> takes the files specified in <i>tomac</i> and transmits them to the Mac subject to the <i>options</i> specified. If <i>files</i> also specifies directories they are followed recursively, and all files found will be transmitted. If no <i>files</i> parameter is specified, binhex reads a MacBinary stream from standard input and transmits the files found; folder information is lost.</p> <h2>OPTIONS</h2>
<p>In the absence of any options, <i>tomac</i> takes the specified files and transmits them to to the Mac using the XMODEM protocol. Directories named in <i>files</i> are followed recursively, all files found will be transmitted. Files are assumed to be in MacBinary format. However, if the filename ends with .info the file is assumed to be the info fork of a MacIntosh file split amongst more than one file. In that case the files with .data and .rsrc extensions are also read (if present). Also, if the info fork is mentioned in the parameter list, the names of data and resource forks can also be mentioned, but those will be ignored (this is to allow wild-card expansion by the shell.) Further, if some form of AppleShare is supported by the installed program, and if the current directory, or one of the directories found during recursive processing, is a directory in the format of the supported version of AppleShare, those files will be handled according to the properties of AppleShare.</p>
<dl> 
<dt><b>-r</b></dt> 
<dd>No intelligent file-processing is performed; all files named are assumed to be plain resource files, and are transmitted as if they were MacIntosh resource files with creator &quot;RSED&quot; and type &quot;RSRC&quot;, unless another creator and/or type are specified.</dd> 
<dt><b>-d</b></dt> 
<dd>No intelligent file-processing is performed; all files named are assumed to be plain data files, and are transmitted as if they were MacIntosh data files with creator &quot;MACA&quot; and type &quot;TEXT&quot;, unless another creator and/or type are specified.</dd> 
<dt><b>-u</b></dt> 
<dd>As -d, but the codes for CR and LF are interchanged.</dd> 
<dt><b>-U</b></dt> 
<dd>Is a synonym for -u.</dd> 
<dt><b>-c creator</b></dt> 
<dd>Defines the creator name to be used if one of the previous options is specified.</dd> 
<dt><b>-t type</b></dt> 
<dd>Defines the type name to be used if one of the previous options is specified.</dd> 
<dt><b>-l</b></dt> 
<dd>List every file and directory processed.</dd> 
<dt><b>-i</b></dt> 
<dd>Do not transmit files, give information only (implies -l.)</dd> 
<dt><b>-q</b></dt> 
<dd>Ask the user for every file/directory whether it should be visited (implies -l.)</dd> 
<dt><b>-x</b></dt> 
<dd>Use the XMODEM protocol for transmission.</dd> 
<dt><b>-y</b></dt> 
<dd>Use the YMODEM protocol for transmission (not yet supported.)</dd> 
<dt><b>-z</b></dt> 
<dd>Use the ZMODEM protocol for transmission (not yet supported.)</dd> 
<dt><b>-o</b></dt> 
<dd>Use the pre-beta version of XMODEM.</dd> 
<dt><b>-T</b></dt> 
<dd>Allow for time-out detection during the protocol. Normally you will not need this option because on occasion, when network delays do occur, time-out detection interferes with a good transmission. Also, when for some reason the connection is broken the program will normally receive a hang-up signal and terminate. However, in some situations it might be necessary to early detect time-outs (because of communication loss or whatever, without loss of connection). You should check whether use of this option has profits in your situation or not.</dd> 
<dt><b>-V</b></dt> 
<dd>Gives the patchlevel of the program, and other information. Other options are ignored and the program quits immediately.</dd> 
<dt><b>-H</b></dt> 
<dd>Give short information about the options. Other options are ignored and the program quits immediately.</dd>
</dl> <h2>BUGS</h2>
<p>As this is a beta release, there may still be some problems.</p> <h2>SEE ALSO</h2>
<p>macutil(1)</p> <h2>AUTHOR</h2>
<p>Dik T. Winter, CWI, Amsterdam, The Netherlands (dik@cwi.nl)</p>
<p>Parts of the code are based on codes from: Dave Johnson.</p>
