---
title: "tkgate(1)"
name: "tkgate"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tkgate/"
description: "tkgate – Tcl/Tk based digital circuit editor and simulator"
---

<p>tkgate – Tcl/Tk based digital circuit editor and simulator</p> <h2>SYNOPSIS</h2>
<pre><code>tkgate [-xqs] [-X script] [-l file] [-p file] [-P printer] [files...]</code></pre><h2>DESCRIPTION</h2>
<p><i>TkGate </i> is a graphical editor and event driven simulator for digital circuits with a tcl/tk-based interface. Supported circuit elements include basic gates (AND, OR, etc.), tri-state gates, adders, multipliers, registers, memories and mos transistors. Hierarchical design is also supported with support for user defined modules. Save files are based on the Verilog netlist format.</p>
<p>TkGate documentation can be found at:</p>
<p>https://bitbucket.org/starling13/tkgate</p>
 <h2>OPTIONS</h2>
<p>The options are as follows:</p>
<dl> 
<dt>-X script</dt> 
<dd>Automatically start the simulator and execute the specified simulation script.</dd> 
<dt>-p file</dt> 
<dd>Print circuit to file without starting GUI.</dd> 
<dt>-P printer</dt> 
<dd>Print circuit to printer without starting GUI.</dd> 
<dt>-l file</dt> 
<dd>Read the specified file as a library.</dd> 
<dt>-x</dt> 
<dd>Automatically start the simulator.</dd> 
<dt>-q</dt> 
<dd>Suppress startup messages.</dd> 
<dt>-s</dt> 
<dd>Excute with a synchronous X server connection. This option is primarily for debugging.</dd> 
<dt>-L lang</dt> 
<dd>Specify a locality to use if tkgate has been configued for Japanese support. The locality should be either &quot;ASCII&quot; for English, or &quot;ja_JP.EUC&quot; for Japanese. This option can also be set via the LANG environment variable.  </dd>
</dl> <h2>HISTORY &amp; CREDITS</h2>
<p>TkGate begin life as an undergraduate project at Carnegie Mellon University (CMU) in 1987. At that time it was called simply 'gate' and ran under the 'wm' window manager, a windowing system developed at CMU before X11 was widely used. In this incarnation it was used by students in the computer architecture course at CMU to develop a simple microprocessor (dubbed &quot;The Bat Computer&quot;). After laying dormant for several years, it was resurrected in 1991 and ported to run under X11 with the Xlib API. In this incarnation it was used several times by students in the introductory digital logic course, but after the author graduated and left CMU, it went into hibernation again. This Tcl/Tk incarnation was begun in 1998. While there is certainly some cruftyness in the implementation in places due to the multiple reincarnations, many new features have been added since the older wm and X11 versions, and the interface has been made much easier to use.</p>
 <h2>SEE ALSO</h2>
<p>gmac(1), verga(1)</p>
 <h2>AUTHOR</h2>
<p>Jeffery Hansen (hansen@tkgate.org)</p>
<p>Andrey V. Skvortsov (starling13@gmail.com)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 1987-2015 by Jeffery Hansen</p>
<p>Copyright (C) 2015-2018 by Andrey V. Skvortsov</p>
