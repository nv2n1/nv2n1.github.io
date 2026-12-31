---

title: "troff(1)"
name: "troff"
section: "1"
letter: "t"
url: "/docs/linux/man/1-troff/"
description: "troff, nroff – text formatting and typesetting"
---

<p>troff, nroff – text formatting and typesetting</p> <h2>SYNOPSIS</h2>
<p>troff [ option ... ] [ file ... ]</p><p>nroff [ option ... ] [ file ... ]</p><h2>DESCRIPTION</h2>
<p><i>Troff</i> formats text in the named <i>files</i> for printing on a typesetter. <i>Nroff</i> does the same, but produces output suitable for typewriter-like devices.</p>
<p>If no <i>file</i> argument is present, the standard input is read. An argument consisting of a single minus (<b>-</b>) is taken to be a file name corresponding to the standard input. The options are:</p>
<dl> 
<dt><b>-o</b><i>list</i></dt> 
<dd>Print pages in the comma-separated <i>list</i> of numbers and ranges. A range <i>N</i><b>-</b><i>M</i> means <i>N</i> through <i>M</i>; initial <b>-</b><i>M</i> means up to <i>M</i>; final <i>N</i><b>-</b> means from <i>N</i> to the end.</dd> 
<dt><b>-n</b><i>N</i></dt> 
<dd>Number first generated page <i>N</i>.</dd> 
<dt><b>-m</b><i>name</i></dt> 
<dd>Process the macro file <b>/usr/share/9base/troff/tmac/tmac.</b><i>name</i> before the input <i>files</i>.</dd> 
<dt><b>-r</b><i>aN</i></dt> 
<dd>Set register <i>a</i> (one character name) to <i>N</i>.</dd> 
<dt><b>-i</b></dt> 
<dd>Read standard input after the input files are exhausted.</dd> 
<dt><b>-q</b></dt> 
<dd>Invoke the simultaneous input-output mode of the <b>rd</b> request.</dd> 
<dt><b>-N</b></dt> 
<dd>Produce output suitable for typewriter-like devices.</dd>
</dl> <h3>Typesetter devices (not -N) only</h3>
<dl> 
<dt><b>-a</b></dt> 
<dd>Send a printable textual approximation of the results to the standard output.</dd> 
<dt><b>-T</b><i>dest</i></dt> 
<dd>Prepare output for typesetter <i>dest</i>:</dd>
</dl> <dl> 
<dt><b>-Tutf</b></dt> 
<dd>(The default.) PostScript printers with preprocessing to handle Unicode characters encoded in <small>UTF</small></dd> 
<dt><b>-Tpost</b></dt> 
<dd>Regular PostScript printers</dd> 
<dt><b>-T202</b></dt> 
<dd>Mergenthaler Linotron 202</dd>
</dl> <dl> 
<dt><b>-F</b><i>dir</i></dt> 
<dd>Take font information from directory <i>dir</i>.</dd>
</dl> <h3>Typewriter (-N) output only</h3>
<dl> 
<dt><b>-s</b><i>N</i></dt> 
<dd>Halt prior to every <i>N</i> pages (default <i>N</i>=1) to allow paper loading or changing.</dd> 
<dt><b>-T</b><i>name</i></dt> 
<dd>Prepare output for specified terminal. Known <i>names</i> include <b>utf</b> for the normal Plan 9 <small>UTF</small> encoding of the Unicode Standard character set (default), <b>37</b> for the Teletype model 37, <b>lp</b> (`line-printer') for any terminal without half-line capability, <b>450</b> for the DASI-450 (Diablo Hyterm), and <b>think</b> (HP ThinkJet).</dd> 
<dt><b>-e</b></dt> 
<dd>Produce equally-spaced words in adjusted lines, using full terminal resolution.</dd> 
<dt><b>-h</b></dt> 
<dd>Use output tabs during horizontal spacing to speed output and reduce output character count. Tab settings are assumed to be every 8 nominal character widths.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/tmp/trtmp*</b></dt> 
<dd>temporary file</dd> 
<dt><b>/tmac/tmac.*</b></dt> 
<dd>standard macro files</dd> 
<dt><b>/troff/term/*</b></dt> 
<dd>terminal driving tables for <i>nroff</i></dd> 
<dt><b>/troff/font/*</b></dt> 
<dd>font width tables for <i>troff</i></dd>
</dl> <h2>SOURCE</h2>
<p><b>/src/cmd/troff</b></p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-lpr/">lpr</a></i>(1), <i>proof</i>(1), <i>tr2post</i>(1), <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1), <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1), <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1), <i>grap</i>(1), <i>doctype</i>(1), <i>ms</i>(7), <i>image</i>(7), <i><a href="/docs/linux/man/1-tex/">tex</a></i>(1), <i>deroff</i>(1) <br/> J. F. Ossanna and B. W. Kernighan, ``Troff User's Manual'' <br/> B. W. Kernighan, ``A TROFF Tutorial'', <i>Unix Research System Programmer's Manual,</i> Tenth Edition, Volume 2.</p>
