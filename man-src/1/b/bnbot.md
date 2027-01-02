---
title: "bnbot(1)"
name: "bnbot"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bnbot/"
description: "bnbot – Battle.net text-based chat bot client"
---

<p>bnbot – Battle.net text-based chat bot client</p> <h2>SYNOPSIS</h2>
<pre><code>bnbot [options] servername [serverport]</code></pre><h2>DESCRIPTION</h2>
<p><b>bnbot</b> is a simple program which will allow communication through the bot protocol of a Battle.net server from the command line. Input from stdin is sent to the server and output from the server is send to stdout. The interface is so simple that <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1) could be used. The only complicating factor is that a control-C character must be sent to the server before any other input.</p>
<p>It is hoped that this program can be used with a scripting language like <b><a href="/docs/linux/man/1-expect/">expect</a></b>(1) to make creation of chat bots for Unix easier. To date, I don't know of anyone doing this. This program may also be used to test bot login permissions for accounts.</p>
<p>If no <i>servername</i> is specified, localhost is assumed. If no <i>serverport</i> is specified, 6112 is assumed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h --help --usage</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Print its version number and exit.</dd>
</dl> <h2>NOTES</h2>
<p>The current version is available with the bnetd distribution at:</p>

<p><i>http://www.bnetd.org/</i></p> <h2>BUGS</h2>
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
<p><b>bnetd</b>(1), <b>bnchat</b>(1)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Ross Combs (<i>ross@bnetd.org</i>)</dt> 

</dl>
