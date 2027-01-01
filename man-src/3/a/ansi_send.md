---
title: "ansi_send(3)"
name: "ansi_send"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ansi_send/"
description: "term::ansi::send – Output of ANSI control sequences to terminals"
---

<p>term::ansi::send – Output of ANSI control sequences to terminals</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require term::ansi::send ?0.2?</p><p>::term::ansi::send::import ?ns? ...</p><p>::term::ansi::send::eeol</p><p>::term::ansi::send::esol</p><p>::term::ansi::send::el</p><p>::term::ansi::send::ed</p><p>::term::ansi::send::eu</p><p>::term::ansi::send::es</p><p>::term::ansi::send::sd</p><p>::term::ansi::send::su</p><p>::term::ansi::send::ch</p><p>::term::ansi::send::sc</p><p>::term::ansi::send::rc</p><p>::term::ansi::send::sca</p><p>::term::ansi::send::rca</p><p>::term::ansi::send::st</p><p>::term::ansi::send::ct</p><p>::term::ansi::send::cat</p><p>::term::ansi::send::qdc</p><p>::term::ansi::send::qds</p><p>::term::ansi::send::qcp</p><p>::term::ansi::send::rd</p><p>::term::ansi::send::elw</p><p>::term::ansi::send::dlw</p><p>::term::ansi::send::eg</p><p>::term::ansi::send::lg</p><p>::term::ansi::send::scs0 tag</p><p>::term::ansi::send::scs1 tag</p><p>::term::ansi::send::sda arg...</p><p>::term::ansi::send::sda_fgblack</p><p>::term::ansi::send::sda_fgred</p><p>::term::ansi::send::sda_fggreen</p><p>::term::ansi::send::sda_fgyellow</p><p>::term::ansi::send::sda_fgblue</p><p>::term::ansi::send::sda_fgmagenta</p><p>::term::ansi::send::sda_fgcyan</p><p>::term::ansi::send::sda_fgwhite</p><p>::term::ansi::send::sda_fgdefault</p><p>::term::ansi::send::sda_bgblack</p><p>::term::ansi::send::sda_bgred</p><p>::term::ansi::send::sda_bggreen</p><p>::term::ansi::send::sda_bgyellow</p><p>::term::ansi::send::sda_bgblue</p><p>::term::ansi::send::sda_bgmagenta</p><p>::term::ansi::send::sda_bgcyan</p><p>::term::ansi::send::sda_bgwhite</p><p>::term::ansi::send::sda_bgdefault</p><p>::term::ansi::send::sda_bold</p><p>::term::ansi::send::sda_dim</p><p>::term::ansi::send::sda_italic</p><p>::term::ansi::send::sda_underline</p><p>::term::ansi::send::sda_blink</p><p>::term::ansi::send::sda_revers</p><p>::term::ansi::send::sda_hidden</p><p>::term::ansi::send::sda_strike</p><p>::term::ansi::send::sda_nobold</p><p>::term::ansi::send::sda_noitalic</p><p>::term::ansi::send::sda_nounderline</p><p>::term::ansi::send::sda_noblink</p><p>::term::ansi::send::sda_norevers</p><p>::term::ansi::send::sda_nohidden</p><p>::term::ansi::send::sda_nostrike</p><p>::term::ansi::send::sda_reset</p><p>::term::ansi::send::fcp row col</p><p>::term::ansi::send::cu ?n?</p><p>::term::ansi::send::cd ?n?</p><p>::term::ansi::send::cf ?n?</p><p>::term::ansi::send::cb ?n?</p><p>::term::ansi::send::ss ?s e?</p><p>::term::ansi::send::skd code str</p><p>::term::ansi::send::title str</p><p>::term::ansi::send::gron</p><p>::term::ansi::send::groff</p><p>::term::ansi::send::tlc</p><p>::term::ansi::send::trc</p><p>::term::ansi::send::brc</p><p>::term::ansi::send::blc</p><p>::term::ansi::send::ltj</p><p>::term::ansi::send::ttj</p><p>::term::ansi::send::rtj</p><p>::term::ansi::send::btj</p><p>::term::ansi::send::fwj</p><p>::term::ansi::send::hl</p><p>::term::ansi::send::vl</p><p>::term::ansi::send::groptim str</p><p>::term::ansi::send::clear</p><p>::term::ansi::send::init</p><p>::term::ansi::send::showat row col text</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands to send ANSI terminal control sequences to a terminal. All commands come in two variants, one for sending to any channel, the other for sending to <i>stdout</i>.</p>
<p>The commands are defined using the control sequences provided by the package <b>term::ansi::code::ctrl</b>. They have the same arguments as the commands they are based on, with the exception of the variant for sending to any channel. Their first argument is always a channel handle, then followed by the original arguments. Below we will list only the variant sending to <i>stdout</i>.</p>
<dl> 
<dt><b>::term::ansi::send::import</b> ?<i>ns</i>? <i>...</i></dt> 
<dd>Imports the commands of this package into the namespace <i>ns</i>. If not specified it defaults to <i>send</i>. Note that this default is a relative namespace name, i.e. the actual namespace will be created under the current namespace. <p>By default all commands will be imported, this can however be restricted to specific commands, by listing them after the namespace to import them into.</p> </dd> 
<dt><b>::term::ansi::send::eeol</b></dt> 
<dd>Erase (to) End Of Line.</dd> 
<dt><b>::term::ansi::send::esol</b></dt> 
<dd>Erase (to) Start Of Line.</dd> 
<dt><b>::term::ansi::send::el</b></dt> 
<dd>Erase (current) Line.</dd> 
<dt><b>::term::ansi::send::ed</b></dt> 
<dd>Erase Down (to bottom).</dd> 
<dt><b>::term::ansi::send::eu</b></dt> 
<dd>Erase Up (to top).</dd> 
<dt><b>::term::ansi::send::es</b></dt> 
<dd>Erase Screen.</dd> 
<dt><b>::term::ansi::send::sd</b></dt> 
<dd>Scroll Down.</dd> 
<dt><b>::term::ansi::send::su</b></dt> 
<dd>Scroll Up.</dd> 
<dt><b>::term::ansi::send::ch</b></dt> 
<dd>Cursor Home.</dd> 
<dt><b>::term::ansi::send::sc</b></dt> 
<dd>Save Cursor. Note: Only one saved position can be handled. This is no unlimited stack. Saving before restoring will overwrite the saved data.</dd> 
<dt><b>::term::ansi::send::rc</b></dt> 
<dd>Restore Cursor (Unsave).</dd> 
<dt><b>::term::ansi::send::sca</b></dt> 
<dd>Save Cursor + Attributes.</dd> 
<dt><b>::term::ansi::send::rca</b></dt> 
<dd>Restore Cursor + Attributes.</dd> 
<dt><b>::term::ansi::send::st</b></dt> 
<dd>Set Tab (@ current position).</dd> 
<dt><b>::term::ansi::send::ct</b></dt> 
<dd>Clear Tab (@ current position).</dd> 
<dt><b>::term::ansi::send::cat</b></dt> 
<dd>Clear All Tabs.</dd> 
<dt><b>::term::ansi::send::qdc</b></dt> 
<dd>Query Device Code.</dd> 
<dt><b>::term::ansi::send::qds</b></dt> 
<dd>Query Device Status.</dd> 
<dt><b>::term::ansi::send::qcp</b></dt> 
<dd>Query Cursor Position.</dd> 
<dt><b>::term::ansi::send::rd</b></dt> 
<dd>Reset Device.</dd> 
<dt><b>::term::ansi::send::elw</b></dt> 
<dd>Enable Line Wrap.</dd> 
<dt><b>::term::ansi::send::dlw</b></dt> 
<dd>Disable Line Wrap.</dd> 
<dt><b>::term::ansi::send::eg</b></dt> 
<dd>Enter Graphics Mode.</dd> 
<dt><b>::term::ansi::send::lg</b></dt> 
<dd>Exit Graphics Mode.</dd> 
<dt><b>::term::ansi::send::scs0</b> <i>tag</i></dt> 
 
<dt><b>::term::ansi::send::scs1</b> <i>tag</i></dt> 
<dd>Select Character Set. <p>Choose which character set is used for default (scs0) and alternate font (scs1). This does not change whether default or alternate font are used, just their definitions.</p> <p>The legal tags, and their meanings, are:</p> </dd>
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
<dt><b>::term::ansi::send::sda</b> <i>arg</i>...</dt> 
<dd>Set Display Attributes. The arguments are the code sequences for the possible attributes, as provided by the package <b>term::ansi::code::attr</b>. For convenience this package also provides additional commands each setting a single specific attribute.</dd> 
<dt><b>::term::ansi::send::sda_fgblack</b></dt> 
<dd>Set text color to <i>Black</i>.</dd> 
<dt><b>::term::ansi::send::sda_fgred</b></dt> 
<dd>Set text color to <i>Red</i>.</dd> 
<dt><b>::term::ansi::send::sda_fggreen</b></dt> 
<dd>Set text color to <i>Green</i>.</dd> 
<dt><b>::term::ansi::send::sda_fgyellow</b></dt> 
<dd>Set text color to <i>Yellow</i>.</dd> 
<dt><b>::term::ansi::send::sda_fgblue</b></dt> 
<dd>Set text color to <i>Blue</i>.</dd> 
<dt><b>::term::ansi::send::sda_fgmagenta</b></dt> 
<dd>Set text color to <i>Magenta</i>.</dd> 
<dt><b>::term::ansi::send::sda_fgcyan</b></dt> 
<dd>Set text color to <i>Cyan</i>.</dd> 
<dt><b>::term::ansi::send::sda_fgwhite</b></dt> 
<dd>Set text color to <i>White</i>.</dd> 
<dt><b>::term::ansi::send::sda_fgdefault</b></dt> 
<dd>Set default text color (<i>Black</i>).</dd> 
<dt><b>::term::ansi::send::sda_bgblack</b></dt> 
<dd>Set background to <i>Black</i>.</dd> 
<dt><b>::term::ansi::send::sda_bgred</b></dt> 
<dd>Set background to <i>Red</i>.</dd> 
<dt><b>::term::ansi::send::sda_bggreen</b></dt> 
<dd>Set background to <i>Green</i>.</dd> 
<dt><b>::term::ansi::send::sda_bgyellow</b></dt> 
<dd>Set background to <i>Yellow</i>.</dd> 
<dt><b>::term::ansi::send::sda_bgblue</b></dt> 
<dd>Set background to <i>Blue</i>.</dd> 
<dt><b>::term::ansi::send::sda_bgmagenta</b></dt> 
<dd>Set background to <i>Magenta</i>.</dd> 
<dt><b>::term::ansi::send::sda_bgcyan</b></dt> 
<dd>Set background to <i>Cyan</i>.</dd> 
<dt><b>::term::ansi::send::sda_bgwhite</b></dt> 
<dd>Set background to <i>White</i>.</dd> 
<dt><b>::term::ansi::send::sda_bgdefault</b></dt> 
<dd>Set default background (Transparent).</dd> 
<dt><b>::term::ansi::send::sda_bold</b></dt> 
<dd>Bold on.</dd> 
<dt><b>::term::ansi::send::sda_dim</b></dt> 
<dd>Dim on.</dd> 
<dt><b>::term::ansi::send::sda_italic</b></dt> 
<dd>Italics on.</dd> 
<dt><b>::term::ansi::send::sda_underline</b></dt> 
<dd>Underscore on.</dd> 
<dt><b>::term::ansi::send::sda_blink</b></dt> 
<dd>Blink on.</dd> 
<dt><b>::term::ansi::send::sda_revers</b></dt> 
<dd>Reverse on.</dd> 
<dt><b>::term::ansi::send::sda_hidden</b></dt> 
<dd>Hidden on.</dd> 
<dt><b>::term::ansi::send::sda_strike</b></dt> 
<dd>Strike-through on.</dd> 
<dt><b>::term::ansi::send::sda_nobold</b></dt> 
<dd>Bold off.</dd> 
<dt><b>::term::ansi::send::sda_noitalic</b></dt> 
<dd>Italics off.</dd> 
<dt><b>::term::ansi::send::sda_nounderline</b></dt> 
<dd>Underscore off.</dd> 
<dt><b>::term::ansi::send::sda_noblink</b></dt> 
<dd>Blink off.</dd> 
<dt><b>::term::ansi::send::sda_norevers</b></dt> 
<dd>Reverse off.</dd> 
<dt><b>::term::ansi::send::sda_nohidden</b></dt> 
<dd>Hidden off.</dd> 
<dt><b>::term::ansi::send::sda_nostrike</b></dt> 
<dd>Strike-through off.</dd> 
<dt><b>::term::ansi::send::sda_reset</b></dt> 
<dd>Reset all attributes to their default values.</dd> 
<dt><b>::term::ansi::send::fcp</b> <i>row</i> <i>col</i></dt> 
<dd>Force Cursor Position (aka Go To).</dd> 
<dt><b>::term::ansi::send::cu</b> ?<i>n</i>?</dt> 
<dd>Cursor Up. <i>n</i> defaults to 1.</dd> 
<dt><b>::term::ansi::send::cd</b> ?<i>n</i>?</dt> 
<dd>Cursor Down. <i>n</i> defaults to 1.</dd> 
<dt><b>::term::ansi::send::cf</b> ?<i>n</i>?</dt> 
<dd>Cursor Forward. <i>n</i> defaults to 1.</dd> 
<dt><b>::term::ansi::send::cb</b> ?<i>n</i>?</dt> 
<dd>Cursor Backward. <i>n</i> defaults to 1.</dd> 
<dt><b>::term::ansi::send::ss</b> ?<i>s</i> <i>e</i>?</dt> 
<dd>Scroll Screen (entire display, or between rows start end, inclusive).</dd> 
<dt><b>::term::ansi::send::skd</b> <i>code</i> <i>str</i></dt> 
<dd>Set Key Definition.</dd> 
<dt><b>::term::ansi::send::title</b> <i>str</i></dt> 
<dd>Set the terminal title.</dd> 
<dt><b>::term::ansi::send::gron</b></dt> 
<dd>Switch to character/box graphics. I.e. switch to the alternate font.</dd> 
<dt><b>::term::ansi::send::groff</b></dt> 
<dd>Switch to regular characters. I.e. switch to the default font.</dd> 
<dt><b>::term::ansi::send::tlc</b></dt> 
<dd>Character graphics, Top Left Corner.</dd> 
<dt><b>::term::ansi::send::trc</b></dt> 
<dd>Character graphics, Top Right Corner.</dd> 
<dt><b>::term::ansi::send::brc</b></dt> 
<dd>Character graphics, Bottom Right Corner.</dd> 
<dt><b>::term::ansi::send::blc</b></dt> 
<dd>Character graphics, Bottom Left Corner.</dd> 
<dt><b>::term::ansi::send::ltj</b></dt> 
<dd>Character graphics, Left T Junction.</dd> 
<dt><b>::term::ansi::send::ttj</b></dt> 
<dd>Character graphics, Top T Junction.</dd> 
<dt><b>::term::ansi::send::rtj</b></dt> 
<dd>Character graphics, Right T Junction.</dd> 
<dt><b>::term::ansi::send::btj</b></dt> 
<dd>Character graphics, Bottom T Junction.</dd> 
<dt><b>::term::ansi::send::fwj</b></dt> 
<dd>Character graphics, Four-Way Junction.</dd> 
<dt><b>::term::ansi::send::hl</b></dt> 
<dd>Character graphics, Horizontal Line.</dd> 
<dt><b>::term::ansi::send::vl</b></dt> 
<dd>Character graphics, Vertical Line.</dd> 
<dt><b>::term::ansi::send::groptim</b> <i>str</i></dt> 
<dd>Optimize character graphics. The generator commands above create way to many superfluous commands shifting into and out of the graphics mode. This command removes all shifts which are not needed. To this end it also knows which characters will look the same in both modes, to handle strings created outside of this package.</dd> 
<dt><b>::term::ansi::send::clear</b></dt> 
<dd>Clear screen. In essence a sequence of CursorHome + EraseDown.</dd> 
<dt><b>::term::ansi::send::init</b></dt> 
<dd>Initialize default and alternate fonts to ASCII and box graphics.</dd> 
<dt><b>::term::ansi::send::showat</b> <i>row</i> <i>col</i> <i>text</i></dt> 
<dd>Show the block of text at the specified location.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>term</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>character output, control, terminal</p> <h2>CATEGORY</h2>
<p>Terminal control</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
