---
title: "cgoban(6)"
name: "cgoban"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cgoban/"
description: "cgoban – X11 Go Toolset"
---

<p>cgoban – X11 Go Toolset</p> <h2>SYNOPSIS</h2>
<p>cgoban -help</p><p>cgoban [ &lt;options&gt; ]</p><h2>DESCRIPTION</h2>
<p>Information on the switches is available with <b>cgoban</b> <b>-help</b>.</p>
<p>One switch that you may want to use is the <b>cgoban</b> <b>-fontHeight</b> <i>size</i> switch. This switch changes the size of everything that cgoban draws. The default is 12; running <b>cgoban -fontHeight 14</b> will make the board, etc. larger, while <b>cgoban -fontHeight 10</b> will make it all smaller.</p>
<p>Any of the command line switches can be set instead with an X default. For example, if you want to set black and white to be the default mode, you can run complete goban with <b>cgoban</b> <b>-nocolor</b>, or you can add <b>cgoban*color: 0</b> to your X defaults.</p>
<p>Cgoban will store a new <b>.cgobanrc</b> file every time you run it. In this file it will save the current state of cgoban. This is handy; you don't normally have to set command line switches since cgoban will remember them in the <b>.cgobanrc</b> file. However, it is possible that the <b>.cgobanrc</b> file gets some bad data in it. Just delete the file and then you can start from scratch again.</p> <h2>AUTHOR</h2>
<p>Kevin Sonney ksonney@redhat.com</p>
<p>http://cgoban1.sourceforge.net/</p>
