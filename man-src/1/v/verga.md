---
title: "verga(1)"
name: "verga"
section: "1"
letter: "v"
url: "/docs/linux/man/1-verga/"
description: "verga – VERrilog simulator for tkGAte"
---

<p>verga – VERrilog simulator for tkGAte</p> <h2>SYNOPSIS</h2>
<pre><code>verga [-eslqi] [-d dtype] [-S script] [-P mods] [-t mod] [-B dir] [-D hash] [-W wmode] [files...]</code></pre><h2>DESCRIPTION</h2>
<p><i>Verga </i> is a verilog simulator designed to be used with tkgate, but it can also be used as a stand-alone simulator.</p>
<p>Verga documentation can be found at:</p>
<p>https://bitbucket.org/starling13/tkgate</p>
 <h2>OPTIONS</h2>
<p>The options are as follows:</p>
<dl> 
<dt>-e</dt> 
<dd>Dump the list of error codes and associated messages that can be produced by verga. This option is primarily for developer purposes.</dd> 
<dt>-s</dt> 
<dd>Scan a Verilog file and output information about its modules and nets. This option is primarily used internally by tkgate.</dd> 
<dt>-l</dt> 
<dd>Show the verga license.</dd> 
<dt>-q</dt> 
<dd>Run in 'quiet' mode, suppressing extraneous messages.</dd> 
<dt>-i</dt> 
<dd>Run in 'interactive' mode. This mode is intended primarily for use when verga is being invoked by tkgate.</dd> 
<dt>-d dtype</dt> 
<dd>Type of delays to use. Can be 'min', 'max' or 'typical'.</dd> 
<dt>-S script</dt> 
<dd>Load simulation scripts for each '-S' switch.</dd> 
<dt>-P mod</dt> 
<dd>Print the named module from the parsed structure for each '-P' specified.</dd> 
<dt>-t mod</dt> 
<dd>Override the default and designate 'mod' as the top-level module.</dd> 
<dt>-B dir</dt> 
<dd>Directory to use as base directory when loading files</dd> 
<dt>-D hash</dt> 
<dd>Delete the input files after loading if 'hash' exactly matches a hash code computed on the file name. This option should only be used by tkgate which writes the file to simulate to a temporary file before invoking the simulator.</dd> 
<dt>-W wmode</dt> 
<dd>Mode for warning message handling. Can be 1 for &quot;ignore warnings&quot;, 2 for &quot;report warnings only if there were errors&quot;, 3 for &quot;always report warnings&quot; or 4 for &quot;always report warnings and stop simulator even if only warnings&quot;.  </dd>
</dl> <h2>HISTORY &amp; CREDITS</h2>
<p>TkGate begin life as an undergraduate project at Carnegie Mellon University (CMU) in 1987. At that time it was called simply 'gate' and ran under the 'wm' window manager, a windowing system developed at CMU before X11 was widely used. In this incarnation it was used by students in the computer architecture course at CMU to develop a simple microprocessor (dubbed &quot;The Bat Computer&quot;). After laying dormant for several years, it was resurrected in 1991 and ported to run under X11 with the Xlib API. In this incarnation it was used several times by students in the introductory digital logic course, but after the author graduated and left CMU, it went into hibernation again. This Tcl/Tk incarnation was begun in 1998. While there is certainly some cruftyness in the implementation in places due to the multiple reincarnations, many new features have been added since the older wm and X11 versions, and the interface has been made much easier to use.</p>
 <h2>SEE ALSO</h2>
<p>gmac(1), tkgate(1)</p>
 <h2>AUTHOR</h2>
<p>Jeffery Hansen (hansen@tkgate.org)</p>
<p>Andrey V. Skvortsov (starling13@gmail.com)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 1987-2015 by Jeffery Hansen</p>
<p>Copyright (C) 2015-2018 by Andrey V. Skvortsov</p>
