---
title: "axgetmsg(1)"
name: "axgetmsg"
section: "1"
letter: "a"
url: "/docs/linux/man/1-axgetmsg/"
description: "axgetmsg – download selected messages from F6FBB BBS"
---

<p>axgetmsg – download selected messages from F6FBB BBS</p> <h2>SYNOPSIS</h2>
<pre><code>axgetmsg -p &lt;port&gt; -c &lt;mycall&gt; -b &lt;bbs&gt; [-f &lt;listfile&gt;] [-d &lt;dir&gt;] [-v] [-D] [nr1 [nr2] ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Axgetmsg</b> connects the BBS and downloads specified messages using compressed forward protocol. Each messages is stored to a single file in the destination directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p port</b></dt> 
<dd>Specifies the AX.25 port name used for communication with BBS.</dd> 
<dt><b>-c mycall</b></dt> 
<dd>Sets the callsign of axgetmsg.</dd> 
<dt><b>-b bbs</b></dt> 
<dd>The AX.25 path to the BBS: BBS_call [digi [digi] ...]</dd> 
<dt><b>-f listfile</b></dt> 
<dd><b>listfile</b> contains the message numbers for download separated by whitespaces. When the listfile is specified, message numbers given via the command line are ignored.</dd> 
<dt><b>-d dir</b></dt> 
<dd>Spepcify the destination directory for storing messages.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose operation.</dd> 
<dt><b>-D</b></dt> 
<dd>Display debugging information.</dd>
</dl> <h2>MESSAGE NUMBERS</h2>
<p>The messages are specified by their numbers via the command line or using the listfile. For specifying personal messages the <b>p</b> letter can be added before the message number (e.g. p30981). The difference between bulletins and personal messages is that axgetmsg will remove the personal messages from the BBS after downloading them.</p> <h2>AUTHORIZATION</h2>
<p>After the successful connect to the BBS <b>axgetmsg</b> attempts to execute the script <b>/var/ax25/auth_agent</b> and redirects its stdin and stdout to the BBS. The BBS callsign is passed as the first command line argument. The script should take actions needed for user's authorization to the BBS. When the script execution fails, <b>axgetmsg</b> continues downloading the messages without authorization.</p> <h2>FILES</h2>
<p>/var/ax25/auth_agent <br/> /etc/ax25/axports</p> <h2>SEE ALSO</h2>
<p><b>ulistd</b>(8) <b>axgetmail</b>(1) <b>msgcleanup</b>(1) <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4)</p> <h2>AUTHOR</h2>
<p>Radek Burget OK2JBG &lt;radkovo@centrum.cz&gt;</p>
