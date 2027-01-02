---
title: "budgie-session-quit(1)"
name: "budgie-session-quit"
section: "1"
letter: "b"
url: "/docs/linux/man/1-budgie-session-quit/"
description: "budgie-session-quit – End the current budgie session"
---

<p>budgie-session-quit – End the current budgie session</p> <h2>SYNOPSIS</h2>
<pre><code>budgie-session-quit [--logout|--power-off|--reboot] [--force] [--no-prompt]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>budgie-session-quit</i> program can be used to end a budgie session.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><i>--logout</i></dt> 
<dd>Prompt the user to confirm logout. This is the default behavior.</dd> 
<dt><i>--power-off</i></dt> 
<dd>Prompt the user to confirm system power off.</dd> 
<dt><i>--reboot</i></dt> 
<dd>Prompt the user to confirm system reboot.</dd> 
<dt><i>--force</i></dt> 
<dd>Ignore any inhibitors.</dd> 
<dt><i>--no-prompt</i></dt> 
<dd>End the session without user interaction. This only works with <i>--logout</i>.</dd>
</dl> <h2>BUGS</h2>
<p>If you find bugs in the <i>budgie-session-quit</i> program, please report these on https://github.com/buddiesofbudgie/budgie-session.</p> <h2>SEE ALSO</h2>
<p><b>budgie-session(1)</b></p>
