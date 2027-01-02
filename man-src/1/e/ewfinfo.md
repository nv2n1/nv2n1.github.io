---
title: "ewfinfo(1)"
name: "ewfinfo"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewfinfo/"
description: "ewfinfo – show meta data stored in EWF files"
---

<p><code>ewfinfo</code> – show meta data stored in EWF files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ewfinfo</code></td> <td>[<code>-A</code> <var>codepage</var>] [<code>-d</code> <var>date_format</var>] [<code>-f</code> <var>format</var>] [<code>-ehimvV</code>] <var>ewf_files</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ewfinfo</code> is a utility to show meta data stored in EWF files.</p>
<p><code>ewfinfo</code> is part of the <code>libewf</code> package. <code>libewf</code> is a library to access the Expert Witness Compression Format (EWF).</p>
<p><var>ewf_files</var> the first or the entire set of EWF segment files</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-A</code> <var>codepage</var></dt> 
<dd>the codepage of header section, options: ascii (default), windows-874, windows-932, windows-936, windows-949, windows-950, windows-1250, windows-1251, windows-1252, windows-1253, windows-1254, windows-1255, windows-1256, windows-1257 or windows-1258</dd> 
<dt><code>-d</code> <var>date_format</var></dt> 
<dd>the date format, options: ctime (default), dm (day/month), md (month/day), iso8601</dd> 
<dt><code>-e</code></dt> 
<dd>only show EWF read error information</dd> 
<dt><code>-f</code> <var>format</var></dt> 
<dd>specify the output format, options: text (default), dfxml</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-i</code></dt> 
<dd>only show EWF acquiry information</dd> 
<dt><code>-m</code></dt> 
<dd>only show EWF media information</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># ewfinfo -d dm floppy.E01
ewfinfo 20120805

Acquiry information
        Case number:            1
        Description:            Floppy
        Examiner name:          John D.
        Evidence number:        1.1
        Notes:                  Just a floppy in my system
        Acquiry date:           09/12/2006 10:00:12
        System date:            09/12/2006 10:00:12
        Operating system used:  Linux
        Software version used:  20061209
        Password:               N/A

EWF information
	File format:		EnCase 5
	Sectors per chunk:	64
	Error granularity:	64
	Compression method:	deflate
	Compression level:	no compression
	Set identifier:		869910fc-e143-4908-9328-afedf4a7be1e

Media information
        Media type:             removable disk
        Is physical:		no
        Bytes per sector:       512
        Number of sectors:      2880
        Media size:             1.4 MiB (1474560 bytes)

Digest hash information
        MD5:                    ae1ce8f5ac079d3ee93f97fe3792bda3

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind on the project issue tracker: https://github.com/libyal/libewf-legacy/issues</p> <h2>AUTHOR</h2>
<p>These man pages were written by Kees Mastwijk.</p>
<p>Alterations for distribution have been made by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2014, Joachim Metz &lt;joachim.metz@gmail.com&gt;.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>ewfacquire(1), ewfacquirestream(1), ewfexport(1), ewfmount(1), ewfrecover(1), ewfverify(1)</p>
