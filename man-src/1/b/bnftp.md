---
title: "bnftp(1)"
name: "bnftp"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bnftp/"
description: "bnftp – Battle.net file transfer client"
---

<p>bnftp – Battle.net file transfer client</p> <h2>SYNOPSIS</h2>
<pre><code>bnftp [options] [servername [serverport]]</code></pre><h2>DESCRIPTION</h2>
<p><b>bnftp</b> is a simple program for downloading data files from a bnetd server. These files include <i>tos.txt</i>, upgrade MPQ archives, and ad banners.</p>
<p>If no <i>servername</i> is specified, localhost is assumed. If no <i>serverport</i> is specified, 6112 is assumed.</p>
<p>After the program is started it will connect to the server and then prompt for the filename to download. No directory components may be used in the filename. The file is copied to a file with the same name in the current directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Causes <b>bnftp</b> to emulate a Brood Wars client.</dd> 
<dt><b>--client</b></dt> 
<dd>Causes <b>bnftp</b> to emulate a specific client. The following client tags are recognized: DRTL DSHR STAR SSHR SEXP W2BN. There are short options which may be used instead for the common clients.</dd> 
<dt><b>-d</b></dt> 
<dd>Causes <b>bnftp</b> to emulate a Diablo client.</dd> 
<dt><b>-h --help --usage</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-s</b></dt> 
<dd>Causes <b>bnftp</b> to emulate a Starcraft client.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Print its version number and exit.</dd> 
<dt><b>-w</b></dt> 
<dd>Causes <b>bnftp</b> to emulate a Warcraft II BNE client.</dd>
</dl> <h2>NOTES</h2>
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
