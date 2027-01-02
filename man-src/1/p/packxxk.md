---
title: "packxxk(1)"
name: "packxxk"
section: "1"
letter: "p"
url: "/docs/linux/man/1-packxxk/"
description: "packxxk – pack TI graphing calculator software files"
---

<p>packxxk – pack TI graphing calculator software files</p>
 <h2>SYNOPSIS</h2>
<pre><code>packxxk [ -t type ] [ -d date ] [ -o xxkfile ] appfile ...</code></pre><h2>DESCRIPTION</h2>
<p><b>packxxk</b> is a program to generate Flash Application and OS files for the Texas Instruments TI-73, TI-83 Plus, TI-84 Plus, TI-89, and TI-92 Plus graphing calculators. The files generated are in the ``TIFL'' format used by recent versions of TI's GraphLink and TI-Connect software.</p>
<p>The input file to <b>packxxk</b> must be in TI-Hex or TIFL format to begin with, and (in order for the application to be installed) it must have been digitally signed before being packed. <b>packxxk</b> does not do this, nor does it check for the presence of a signature. You can use <b>rabbitsign</b>(1) to sign applications in several common formats.</p>
<p>If multiple input files are specified, <b>packxxk</b> creates a multi-part TIFL file.</p>
 <h3>OPTIONS</h3>
<dl> 
<dt><b>-t</b> <i>type</i></dt> 
<dd>Specify the type of program (e.g., `8xk' for a TI-83 Plus application, or `73u' for a TI-73 operating system.) The default behavior is to infer the program type from the name of the input file. (If the input file does not have a recognized suffix, the type is guessed based on the contents of the program header.)  </dd> 
<dt><b>-c</b> <i>id</i></dt> 
<dd>Manually specify the calculator device ID (e.g., 0x73 for the TI-83 Plus, or 0x74 for the TI-73.)  </dd> 
<dt><b>-d</b> [ <i>month</i>/<i>day</i>/<i>year</i> | <i>day</i>-<i>month</i>-<i>year</i> ]</dt> 
<dd>Manually specify the date stamp for the application. The default is to use the current date in the local time zone.  </dd> 
<dt><b>-o</b> <i>xxkfile</i></dt> 
<dd>Specify the output file name (default is to write to standard output.)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rabbitsign</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Benjamin Moody &lt;floppusmaximus@users.sf.net&gt;</p>
