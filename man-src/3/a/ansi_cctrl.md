---
title: "ansi_cctrl(3)"
name: "ansi_cctrl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ansi_cctrl/"
description: "term::ansi::code::ctrl – ANSI control sequences"
---

<p>term::ansi::code::ctrl – ANSI control sequences</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require term::ansi::code ?0.2?</p><p>package require term::ansi::code::ctrl ?0.3?</p><p>::term::ansi::code::ctrl::names</p><p>::term::ansi::code::ctrl::import ?ns? ?arg...?</p><p>::term::ansi::code::ctrl::eeol</p><p>::term::ansi::code::ctrl::esol</p><p>::term::ansi::code::ctrl::el</p><p>::term::ansi::code::ctrl::ed</p><p>::term::ansi::code::ctrl::eu</p><p>::term::ansi::code::ctrl::es</p><p>::term::ansi::code::ctrl::sd</p><p>::term::ansi::code::ctrl::su</p><p>::term::ansi::code::ctrl::ch</p><p>::term::ansi::code::ctrl::sc</p><p>::term::ansi::code::ctrl::rc</p><p>::term::ansi::code::ctrl::sca</p><p>::term::ansi::code::ctrl::rca</p><p>::term::ansi::code::ctrl::st</p><p>::term::ansi::code::ctrl::ct</p><p>::term::ansi::code::ctrl::cat</p><p>::term::ansi::code::ctrl::qdc</p><p>::term::ansi::code::ctrl::qds</p><p>::term::ansi::code::ctrl::qcp</p><p>::term::ansi::code::ctrl::rd</p><p>::term::ansi::code::ctrl::elw</p><p>::term::ansi::code::ctrl::dlw</p><p>::term::ansi::code::ctrl::eg</p><p>::term::ansi::code::ctrl::lg</p><p>::term::ansi::code::ctrl::scs0 tag</p><p>::term::ansi::code::ctrl::scs1 tag</p><p>::term::ansi::code::ctrl::sda arg...</p><p>::term::ansi::code::ctrl::sda_fgblack</p><p>::term::ansi::code::ctrl::sda_fgred</p><p>::term::ansi::code::ctrl::sda_fggreen</p><p>::term::ansi::code::ctrl::sda_fgyellow</p><p>::term::ansi::code::ctrl::sda_fgblue</p><p>::term::ansi::code::ctrl::sda_fgmagenta</p><p>::term::ansi::code::ctrl::sda_fgcyan</p><p>::term::ansi::code::ctrl::sda_fgwhite</p><p>::term::ansi::code::ctrl::sda_fgdefault</p><p>::term::ansi::code::ctrl::sda_bgblack</p><p>::term::ansi::code::ctrl::sda_bgred</p><p>::term::ansi::code::ctrl::sda_bggreen</p><p>::term::ansi::code::ctrl::sda_bgyellow</p><p>::term::ansi::code::ctrl::sda_bgblue</p><p>::term::ansi::code::ctrl::sda_bgmagenta</p><p>::term::ansi::code::ctrl::sda_bgcyan</p><p>::term::ansi::code::ctrl::sda_bgwhite</p><p>::term::ansi::code::ctrl::sda_bgdefault</p><p>::term::ansi::code::ctrl::sda_bold</p><p>::term::ansi::code::ctrl::sda_dim</p><p>::term::ansi::code::ctrl::sda_italic</p><p>::term::ansi::code::ctrl::sda_underline</p><p>::term::ansi::code::ctrl::sda_blink</p><p>::term::ansi::code::ctrl::sda_revers</p><p>::term::ansi::code::ctrl::sda_hidden</p><p>::term::ansi::code::ctrl::sda_strike</p><p>::term::ansi::code::ctrl::sda_nobold</p><p>::term::ansi::code::ctrl::sda_noitalic</p><p>::term::ansi::code::ctrl::sda_nounderline</p><p>::term::ansi::code::ctrl::sda_noblink</p><p>::term::ansi::code::ctrl::sda_norevers</p><p>::term::ansi::code::ctrl::sda_nohidden</p><p>::term::ansi::code::ctrl::sda_nostrike</p><p>::term::ansi::code::ctrl::sda_reset</p><p>::term::ansi::send::fcp row col</p><p>::term::ansi::code::ctrl::cu ?n?</p><p>::term::ansi::code::ctrl::cd ?n?</p><p>::term::ansi::code::ctrl::cf ?n?</p><p>::term::ansi::code::ctrl::cb ?n?</p><p>::term::ansi::code::ctrl::ss ?s e?</p><p>::term::ansi::code::ctrl::skd code str</p><p>::term::ansi::code::ctrl::title str</p><p>::term::ansi::code::ctrl::gron</p><p>::term::ansi::code::ctrl::groff</p><p>::term::ansi::code::ctrl::tlc</p><p>::term::ansi::code::ctrl::trc</p><p>::term::ansi::code::ctrl::brc</p><p>::term::ansi::code::ctrl::blc</p><p>::term::ansi::code::ctrl::ltj</p><p>::term::ansi::code::ctrl::ttj</p><p>::term::ansi::code::ctrl::rtj</p><p>::term::ansi::code::ctrl::btj</p><p>::term::ansi::code::ctrl::fwj</p><p>::term::ansi::code::ctrl::hl</p><p>::term::ansi::code::ctrl::vl</p><p>::term::ansi::code::ctrl::groptim str</p><p>::term::ansi::code::ctrl::clear</p><p>::term::ansi::code::ctrl::init</p><p>::term::ansi::code::ctrl::showat row col text</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides symbolic names for the ANSI control sequences. For each sequence a single command is provided which returns the sequence as its result. None of the commands of this package write to a channel; that is handled by higher level packages, like <b>term::ansi::send</b>.</p> <h2>API</h2> <h3>INTROSPECTION</h3>
<dl> 
<dt><b>::term::ansi::code::ctrl::names</b></dt> 
<dd>This command is for introspection. It returns as its result a list containing the names of all attribute commands.</dd> 
<dt><b>::term::ansi::code::ctrl::import</b> ?<i>ns</i>? ?<i>arg</i>...?</dt> 
<dd>This command imports some or all attribute commands into the namespace <i>ns</i>. This is by default the namespace <i>ctrl</i>. Note that this is relative namespace name, placing the imported command into a child of the current namespace. By default all commands are imported, this can howver be restricted by listing the names of the wanted commands after the namespace argument.</dd>
</dl> <h3>SEQUENCES</h3>
<dl> 
<dt><b>::term::ansi::code::ctrl::eeol</b></dt> 
<dd>Erase (to) End Of Line</dd> 
<dt><b>::term::ansi::code::ctrl::esol</b></dt> 
<dd>Erase (to) Start Of Line</dd> 
<dt><b>::term::ansi::code::ctrl::el</b></dt> 
<dd>Erase (current) Line</dd> 
<dt><b>::term::ansi::code::ctrl::ed</b></dt> 
<dd>Erase Down (to bottom)</dd> 
<dt><b>::term::ansi::code::ctrl::eu</b></dt> 
<dd>Erase Up (to top)</dd> 
<dt><b>::term::ansi::code::ctrl::es</b></dt> 
<dd>Erase Screen</dd> 
<dt><b>::term::ansi::code::ctrl::sd</b></dt> 
<dd>Scroll Down</dd> 
<dt><b>::term::ansi::code::ctrl::su</b></dt> 
<dd>Scroll Up</dd> 
<dt><b>::term::ansi::code::ctrl::ch</b></dt> 
<dd>Cursor Home</dd> 
<dt><b>::term::ansi::code::ctrl::sc</b></dt> 
<dd>Save Cursor</dd> 
<dt><b>::term::ansi::code::ctrl::rc</b></dt> 
<dd>Restore Cursor (Unsave)</dd> 
<dt><b>::term::ansi::code::ctrl::sca</b></dt> 
<dd>Save Cursor + Attributes</dd> 
<dt><b>::term::ansi::code::ctrl::rca</b></dt> 
<dd>Restore Cursor + Attributes</dd> 
<dt><b>::term::ansi::code::ctrl::st</b></dt> 
<dd>Set Tab (@ current position)</dd> 
<dt><b>::term::ansi::code::ctrl::ct</b></dt> 
<dd>Clear Tab (@ current position)</dd> 
<dt><b>::term::ansi::code::ctrl::cat</b></dt> 
<dd>Clear All Tabs</dd> 
<dt><b>::term::ansi::code::ctrl::qdc</b></dt> 
<dd>Query Device Code</dd> 
<dt><b>::term::ansi::code::ctrl::qds</b></dt> 
<dd>Query Device Status</dd> 
<dt><b>::term::ansi::code::ctrl::qcp</b></dt> 
<dd>Query Cursor Position</dd> 
<dt><b>::term::ansi::code::ctrl::rd</b></dt> 
<dd>Reset Device</dd> 
<dt><b>::term::ansi::code::ctrl::elw</b></dt> 
<dd>Enable Line Wrap</dd> 
<dt><b>::term::ansi::code::ctrl::dlw</b></dt> 
<dd>Disable Line Wrap</dd> 
<dt><b>::term::ansi::code::ctrl::eg</b></dt> 
<dd>Enter Graphics Mode</dd> 
<dt><b>::term::ansi::code::ctrl::lg</b></dt> 
<dd>Exit Graphics Mode</dd> 
<dt><b>::term::ansi::code::ctrl::scs0</b> <i>tag</i></dt> 
<dd>Set default character set</dd> 
<dt><b>::term::ansi::code::ctrl::scs1</b> <i>tag</i></dt> 
<dd>Set alternate character set Select Character Set. <p>Choose which character set is used for either default (scs0) or alternate font (scs1). This does not change whether default or alternate font are used, only their definition.</p> <p>The legal tags, and their meanings, are:</p> </dd>
</dl> <dl> 
<dt>A</dt> 
<dd>United Kingdom Set</dd> 
<dt>B</dt> 
<dd>ASCII Set</dd> 
<dt>0</dt> 
<dd>Special Graphics</dd> 
<dt>1</dt> 
<dd>Alternate Character ROM Standard Character Set</dd> 
<dt>2</dt> 
<dd>Alternate Character ROM Special Graphics</dd>
</dl> <dl> 
<dt><b>::term::ansi::code::ctrl::sda</b> <i>arg</i>...</dt> 
<dd>Set Display Attributes. The arguments are the code sequences for the possible attributes, as provided by the package <b>term::ansi::code::attr</b>. For convenience this package also provides additional commands each setting a single specific attribute.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_fgblack</b></dt> 
<dd>Set text color to <i>Black</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_fgred</b></dt> 
<dd>Set text color to <i>Red</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_fggreen</b></dt> 
<dd>Set text color to <i>Green</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_fgyellow</b></dt> 
<dd>Set text color to <i>Yellow</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_fgblue</b></dt> 
<dd>Set text color to <i>Blue</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_fgmagenta</b></dt> 
<dd>Set text color to <i>Magenta</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_fgcyan</b></dt> 
<dd>Set text color to <i>Cyan</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_fgwhite</b></dt> 
<dd>Set text color to <i>White</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_fgdefault</b></dt> 
<dd>Set default text color (<i>Black</i>).</dd> 
<dt><b>::term::ansi::code::ctrl::sda_bgblack</b></dt> 
<dd>Set background to <i>Black</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_bgred</b></dt> 
<dd>Set background to <i>Red</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_bggreen</b></dt> 
<dd>Set background to <i>Green</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_bgyellow</b></dt> 
<dd>Set background to <i>Yellow</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_bgblue</b></dt> 
<dd>Set background to <i>Blue</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_bgmagenta</b></dt> 
<dd>Set background to <i>Magenta</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_bgcyan</b></dt> 
<dd>Set background to <i>Cyan</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_bgwhite</b></dt> 
<dd>Set background to <i>White</i>.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_bgdefault</b></dt> 
<dd>Set default background (Transparent).</dd> 
<dt><b>::term::ansi::code::ctrl::sda_bold</b></dt> 
<dd>Bold on.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_dim</b></dt> 
<dd>Dim on.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_italic</b></dt> 
<dd>Italics on.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_underline</b></dt> 
<dd>Underscore on.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_blink</b></dt> 
<dd>Blink on.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_revers</b></dt> 
<dd>Reverse on.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_hidden</b></dt> 
<dd>Hidden on.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_strike</b></dt> 
<dd>Strike-through on.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_nobold</b></dt> 
<dd>Bold off.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_noitalic</b></dt> 
<dd>Italics off.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_nounderline</b></dt> 
<dd>Underscore off.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_noblink</b></dt> 
<dd>Blink off.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_norevers</b></dt> 
<dd>Reverse off.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_nohidden</b></dt> 
<dd>Hidden off.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_nostrike</b></dt> 
<dd>Strike-through off.</dd> 
<dt><b>::term::ansi::code::ctrl::sda_reset</b></dt> 
<dd>Reset all attributes to their default values.</dd> 
<dt><b>::term::ansi::send::fcp</b> <i>row</i> <i>col</i></dt> 
<dd>Force Cursor Position (aka Go To).</dd> 
<dt><b>::term::ansi::code::ctrl::cu</b> ?<i>n</i>?</dt> 
<dd>Cursor Up. <i>n</i> defaults to 1.</dd> 
<dt><b>::term::ansi::code::ctrl::cd</b> ?<i>n</i>?</dt> 
<dd>Cursor Down. <i>n</i> defaults to 1.</dd> 
<dt><b>::term::ansi::code::ctrl::cf</b> ?<i>n</i>?</dt> 
<dd>Cursor Forward. <i>n</i> defaults to 1.</dd> 
<dt><b>::term::ansi::code::ctrl::cb</b> ?<i>n</i>?</dt> 
<dd>Cursor Backward. <i>n</i> defaults to 1.</dd> 
<dt><b>::term::ansi::code::ctrl::ss</b> ?<i>s</i> <i>e</i>?</dt> 
<dd>Scroll Screen (entire display, or between rows start end, inclusive).</dd> 
<dt><b>::term::ansi::code::ctrl::skd</b> <i>code</i> <i>str</i></dt> 
<dd>Set Key Definition.</dd> 
<dt><b>::term::ansi::code::ctrl::title</b> <i>str</i></dt> 
<dd>Set the terminal title.</dd> 
<dt><b>::term::ansi::code::ctrl::gron</b></dt> 
<dd>Switch to character/box graphics. I.e. switch to the alternate font.</dd> 
<dt><b>::term::ansi::code::ctrl::groff</b></dt> 
<dd>Switch to regular characters. I.e. switch to the default font.</dd> 
<dt><b>::term::ansi::code::ctrl::tlc</b></dt> 
<dd>Character graphics, Top Left Corner.</dd> 
<dt><b>::term::ansi::code::ctrl::trc</b></dt> 
<dd>Character graphics, Top Right Corner.</dd> 
<dt><b>::term::ansi::code::ctrl::brc</b></dt> 
<dd>Character graphics, Bottom Right Corner.</dd> 
<dt><b>::term::ansi::code::ctrl::blc</b></dt> 
<dd>Character graphics, Bottom Left Corner.</dd> 
<dt><b>::term::ansi::code::ctrl::ltj</b></dt> 
<dd>Character graphics, Left T Junction.</dd> 
<dt><b>::term::ansi::code::ctrl::ttj</b></dt> 
<dd>Character graphics, Top T Junction.</dd> 
<dt><b>::term::ansi::code::ctrl::rtj</b></dt> 
<dd>Character graphics, Right T Junction.</dd> 
<dt><b>::term::ansi::code::ctrl::btj</b></dt> 
<dd>Character graphics, Bottom T Junction.</dd> 
<dt><b>::term::ansi::code::ctrl::fwj</b></dt> 
<dd>Character graphics, Four-Way Junction.</dd> 
<dt><b>::term::ansi::code::ctrl::hl</b></dt> 
<dd>Character graphics, Horizontal Line.</dd> 
<dt><b>::term::ansi::code::ctrl::vl</b></dt> 
<dd>Character graphics, Vertical Line.</dd> 
<dt><b>::term::ansi::code::ctrl::groptim</b> <i>str</i></dt> 
<dd>Optimize character graphics. The generator commands above create way to many superfluous commands shifting into and out of the graphics mode. This command removes all shifts which are not needed. To this end it also knows which characters will look the same in both modes, to handle strings created outside of this package.</dd> 
<dt><b>::term::ansi::code::ctrl::clear</b></dt> 
<dd>Clear screen. In essence a sequence of CursorHome + EraseDown.</dd> 
<dt><b>::term::ansi::code::ctrl::init</b></dt> 
<dd>Initialize default and alternate fonts to ASCII and box graphics.</dd> 
<dt><b>::term::ansi::code::ctrl::showat</b> <i>row</i> <i>col</i> <i>text</i></dt> 
<dd>Format the block of text for display at the specified location.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>term</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>ansi, attribute control, color control, control, terminal</p> <h2>CATEGORY</h2>
<p>Terminal control</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006-2008 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
