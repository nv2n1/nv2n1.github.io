---
title: "bnchat(1)"
name: "bnchat"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bnchat/"
description: "bnchat – Battle.net text-based chat client"
---

<p>bnchat – Battle.net text-based chat client</p> <h2>SYNOPSIS</h2>
<pre><code>bnchat [options] [servername [serverport]]</code></pre><h2>DESCRIPTION</h2>
<p><b>bnchat</b> is a simple Battle.net client emulator that can be used as a minimal chat client with <b>bnetd</b>(1) in order to test certain aspects of the server configuration or to do server administration from the Unix command line. It is also compatible with FSGS servers, but has difficulty with real Battle.net servers.</p>
<p>If no <i>servername</i> is specified, localhost is assumed. If no <i>serverport</i> is specified, 6112 is assumed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a --ansi-color</b></dt> 
<dd>Allows <b>bnchat</b> to use ANSI terminal color escapes to make things more readable. You must be using a terminal compatible with VT100 positioning and ANSI color codes. The program will not attempt to determine your terminal type.</dd> 
<dt><b>-b</b></dt> 
<dd>Causes <b>bnchat</b> to emulate a Brood Wars client.</dd> 
<dt><b>-c --change-password</b></dt> 
<dd>Causes <b>bnchat</b> to prompt for a new login password on the <b>bnetd</b>(1) server.</dd> 
<dt><b>--client</b></dt> 
<dd>Causes <b>bnchat</b> to emulate a specific client. The following client tags are recognized: DRTL DSHR STAR SSHR SEXP W2BN. There are short options which may be used instead for the common clients.</dd> 
<dt><b>-d</b></dt> 
<dd>Causes <b>bnchat</b> to emulate a Diablo client.</dd> 
<dt><b>-h --help --usage</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-k --cdkey</b></dt> 
<dd>Causes <b>bnchat</b> to report an alternate key to the <b>bnetd</b>(1) server.</dd> 
<dt><b>-o --owner</b></dt> 
<dd>Causes <b>bnchat</b> to report an alternate owner to the <b>bnetd</b>(1) server.</dd> 
<dt><b>-n --new-account</b></dt> 
<dd>Causes <b>bnchat</b> to prompt to create a new player account on the <b>bnetd</b>(1) server.</dd> 
<dt><b>-s</b></dt> 
<dd>Causes <b>bnchat</b> to emulate a Starcraft client.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Print its version number and exit.</dd> 
<dt><b>-w</b></dt> 
<dd>Causes <b>bnchat</b> to emulate a Warcraft II BNE client.</dd>
</dl> <h2>NOTES</h2>
<p>The terminal width is attempted to be determined at runtime but if it does not work you may need to try running <b><a href="/docs/linux/man/1-resize/">resize</a></b>(1)<b>.</b> As a final act of desperation you can try setting the COLUMNS environmental variable.</p>
<p>If SIGWINCH and its associated <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) are supported on your system, resizing the window while the program is running should immediately update width of the entry line.</p>
<p>The current version is available with the bnetd distribution at:</p>

<p><i>http://www.bnetd.org/</i></p> <h2>BUGS</h2>
<p>This program assumes that the terminal will move to the beginning of the current line when the carriage return character (^M) is printed. It also assumes the backspace character (^H) will move one column to the left that character printed after that will replace those already on the screen.</p>
<p>The terminal settings are not consulted for keybindings. The following are assumed:</p>
<dl> 
<dt>^H</dt> 
<dd>delete the character to the left of the cursor</dd> 
<dt>^J</dt> 
<dd>accept current line</dd> 
<dt>^M (return)</dt> 
<dd>accept current line</dd> 
<dt>^T</dt> 
<dd>transpose the last two characters</dd> 
<dt>^W</dt> 
<dd>delete word to the left of the cursor</dd> 
<dt>^U</dt> 
<dd>delete the whole input line</dd> 
<dt>^[ (escape)</dt> 
<dd>cancel the current input line</dd> 
<dt>^? (delete)</dt> 
<dd>delete the character to the left of the cursor</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>bnetd</b>(1)</p> <h2>AUTHOR</h2>
<p>Ross Combs (<i>ross@bnetd.org</i>)</p>
