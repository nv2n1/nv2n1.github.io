---
title: "frommac(1)"
name: "frommac"
section: "1"
letter: "f"
url: "/docs/linux/man/1-frommac/"
description: "frommac – Receive files from the Macintosh"
---

<p>frommac – Receive files from the Macintosh</p> <h2>SYNOPSIS</h2>
<pre><code>frommac [ - options ]</code></pre><h2>DESCRIPTION</h2>
<p><i>frommac</i> receives files from the Macintosh and processes them subject to the <i>options</i> specified.</p> <h2>OPTIONS</h2>
<p>In the absence of any options, <i>frommac</i> receives a single file and stores it in MacBinary format, giving the output file &quot;.bin&quot; extensions and placing it in the current working directory.</p>
<dl> 
<dt><b>-3</b></dt> 
<dd>Write files in fork format (.info, .data and .rsrc files.)</dd> 
<dt><b>-f</b></dt> 
<dd>As -3, but empty data and rsrc files are not created.</dd> 
<dt><b>-r</b></dt> 
<dd>Write resource forks only (.rsrc files.)</dd> 
<dt><b>-d</b></dt> 
<dd>Write data forks only (.data files.)</dd> 
<dt><b>-u</b></dt> 
<dd>As -d, but the codes for CR and LF are interchanged, the filename extension is .text.</dd> 
<dt><b>-U</b></dt> 
<dd>As -u, but there is no filename extension.</dd> 
<dt><b>-a</b></dt> 
<dd>Write files in AppleShare format. This option is only valid if the program is compiled with support for some form of AppleShare. The current directory must be a valid AppleShare folder.</dd> 
<dt><b>-s</b></dt> 
<dd>Write received files to standard output in MacBinary format.</dd> 
<dt><b>-l</b></dt> 
<dd>List every file received.</dd> 
<dt><b>-m</b></dt> 
<dd>Receive multiple files. Entering ^X (CNTRL-X) after the last file will terminate the program.</dd> 
<dt><b>-x</b></dt> 
<dd>Use the XMODEM protocol for transmission.</dd> 
<dt><b>-y</b></dt> 
<dd>Use the YMODEM protocol for transmission (not yet supported.)</dd> 
<dt><b>-z</b></dt> 
<dd>Use the ZMODEM protocol for transmission (not yet supported.)</dd> 
<dt><b>-o</b></dt> 
<dd>Use the pre-beta version of XMODEM.</dd> 
<dt><b>-T</b></dt> 
<dd>Allow for time-out detection during the protocol. Normally you will not need this option because on occasion, when network delays do occur, time-out detection interferes with a good transmission. Also, when for some reason the connection is broken the program will normally receive a hang-up signal and terminate. However, in some situations it might be necessary to early detect time-outs (because of communication loss or whatever, without loss of connection). You should check whether use of this option has profits in your situation or not. Normally when transmission errors did occur entering a number of times ^X (CNTRL-X) will gracefully terminate the program.</dd> 
<dt><b>-V</b></dt> 
<dd>Gives the patchlevel of the program, and other information. Other options are ignored and the program quits immediately.</dd> 
<dt><b>-H</b></dt> 
<dd>Give short information about the options. Other options are ignored and the program quits immediately.</dd>
</dl> <h2>BUGS</h2>
<p>As this is a beta release, there may still be some problems.</p> <h2>SEE ALSO</h2>
<p>macutil(1)</p> <h2>AUTHOR</h2>
<p>Dik T. Winter, CWI, Amsterdam, The Netherlands (dik@cwi.nl)</p>
<p>Parts of the code are based on codes from: Dave Johnson.</p>
