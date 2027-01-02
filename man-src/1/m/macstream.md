---
title: "macstream(1)"
name: "macstream"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macstream/"
description: "macstream – Convert a series of files to a MacBinary stream"
---

<p>macstream – Convert a series of files to a MacBinary stream</p> <h2>SYNOPSIS</h2>
<pre><code>macstream [ - options ] files</code></pre><h2>DESCRIPTION</h2>
<p><i>macstream</i> takes the files specified in <i>files</i> and combines them to a MacBinary stream on standard output subject to the <i>options</i> specified. If <i>files</i> also specifies directories they are followed recursively, and all files found will be put in the MacBinary stream, together with directory information.</p> <h2>OPTIONS</h2>
<p>In the absence of any options, <i>macstream</i> takes the specified files and silently combines them to a MacBinary stream, writing the result to standard output. Directories named in <i>files</i> are followed recursively, all files found will be put in the MacBinary stream, together with directory information. Files are assumed to be in MacBinary format. However, if the filename ends with .info the file is assumed to be the info fork of a MacIntosh file split amongst more than one file. In that case the files with .data and .rsrc extension are also read (if present). Also, if the info fork is mentioned in the parameter list, the names of data and resource forks can also be mentioned, but those will be ignored (this is to allow wild-card expansion by the shell.) Further, if some form of AppleShare is supported by the installed program, and if the current directory, or one of the directories found during recursive processing, is a directory in the format of the supported version of AppleShare, those files will be handled according to the properties of AppleShare.</p>
<dl> 
<dt><b>-r</b></dt> 
<dd>No intelligent file-processing is performed; all files named are assumed to be plain resource files, and are written as MacIntosh resource files with creator &quot;RSED&quot; and type &quot;RSRC&quot;, unless another creator and/or type are specified.</dd> 
<dt><b>-d</b></dt> 
<dd>No intelligent file-processing is performed; all files named are assumed to be plain data files, and are written as MacIntosh data files with creator &quot;MACA&quot; and type &quot;TEXT&quot;, unless another creator and/or type are specified.</dd> 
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
<dd>Do not output files, give information only (implies -l.)</dd> 
<dt><b>-q</b></dt> 
<dd>Ask the user for every file/directory whether it should be visited (implies -l.)</dd> 
<dt><b>-V</b></dt> 
<dd>Gives the patchlevel of the program, and other information. Other options are ignored and the program quits immediately.</dd> 
<dt><b>-H</b></dt> 
<dd>Give short information about the options. Other options are ignored and the program quits immediately.</dd>
</dl> <h2>BUGS</h2>
<p>As this is a beta release, there may still be some problems.</p> <h2>SEE ALSO</h2>
<p>macutil(1)</p> <h2>AUTHOR</h2>
<p>Dik T. Winter, CWI, Amsterdam, The Netherlands (dik@cwi.nl)</p>
