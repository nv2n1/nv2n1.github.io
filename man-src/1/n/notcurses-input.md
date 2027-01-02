---
title: "notcurses-input(1)"
name: "notcurses-input"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notcurses-input/"
description: "notcurses-input – Read and display input events"
---

<p>notcurses-input – Read and display input events</p> <h2>SYNOPSIS</h2>
<pre><code>notcurses-input [-v] [-m]</code></pre><h2>DESCRIPTION</h2>
<p><b>notcurses-input</b> reads from stdin and decodes the input to stdout, including synthesized events and mouse events. To exit, generate EOF (usually Ctrl+'d').</p>
<p>Each event will be printed on a single line. Leading that line is a series of modifier indicators:</p>
<dl> 
<dt>•</dt> 
<dd>'A'/'a': Alt was or was not pressed.</dd> 
<dt>•</dt> 
<dd>'C'/'c': Ctrl was or was not pressed.</dd> 
<dt>•</dt> 
<dd>'S'/'s': Shift was or was not pressed.</dd> 
<dt>•</dt> 
<dd>'U'/'u': Super was or was not pressed</dd> 
<dt>•</dt> 
<dd>'M'/'m': Meta was or was not pressed.</dd> 
<dt>•</dt> 
<dd>'H'/'h': Hyper was or was not pressed.</dd> 
<dt>•</dt> 
<dd>'X'/'x': CapsLock was or was not pressed.</dd> 
<dt>•</dt> 
<dd>'#'/'.': NumLock was or was not pressed.</dd> 
<dt>•</dt> 
<dd>'L'/'R'/'P'/'u': Key was a release, repeat, press, or of unknown type.</dd>
</dl>
<p>By default, mice events are enabled.</p> <h2>OPTIONS</h2>
<p><b>-v</b>: Increase verbosity. <b>-m</b>: Inhibit mice events.</p> <h2>NOTES</h2>
<p>Mouse events are only generated for button presses and releases, and for movement while a button is held down.</p> <h2>SEE ALSO</h2>
<p><b>tack(1)</b>, <b>notcurses(3)</b>, <b>notcurses_input(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
