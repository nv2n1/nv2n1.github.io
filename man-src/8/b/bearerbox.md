---
title: "bearerbox(8)"
name: "bearerbox"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bearerbox/"
description: "bearerbox, wapbox, smsbox – Parts of Kannel, the WAP and SMS gateway"
---

<p>bearerbox, wapbox, smsbox – Parts of Kannel, the WAP and SMS gateway</p> <h2>SYNOPSIS</h2>
<p>bearerbox [options...] [conffile]</p><p>wapbox [options...] [conffile]</p><p>smsbox [options...] [conffile]</p><h2>DESCRIPTION</h2>
<p><i>Kannel</i> is an WAP and SMS gateway. WAP is short for Wireless Application Protocol, and is used to implement hypertext based services on mobile phones. SMS is short for Short Message Service, and is used to send and recive short (up to 160 characters) text messages with mobile phones. SMS can also be used to implement simple text based services on mobile phones.</p>
<p>Kannel consists of three programs, usually run as daemons: <b>bearerbox</b>, <b>wapbox</b>, and <b>smsbox</b>. They implement the connection to the phone (SMS or UDP), the WAP protocol stack, and the SMS based services, respectively.</p>
<p>For more information, see <b>http://www.kannel.org</b> or <b>file:///usr/share/doc/kannel/</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-run_kannel_box/">run_kannel_box</a></b>(8), <b><a href="/docs/linux/man/1-seewbmp/">seewbmp</a></b>(1).</p>
