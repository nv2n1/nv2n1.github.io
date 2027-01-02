---
title: "mmsctl(1)"
name: "mmsctl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmsctl/"
description: "mmsctl – Control mmsdtng to Send and receive MMS messages"
---

<p>mmsctl – Control mmsdtng to Send and receive MMS messages</p> <h2>SYNOPSIS</h2>
<pre><code>mmsctl [ -L ] [ -M [ -o message_path ] ] [ -S [ -r recipient ...] [ -a attachment [ -c ctype ] ] ] [ -D -o message_path [ -o message_path ... ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mmsctl</b> This is a CLI frontend to mmsdtng, which sends and receives MMSes. It works with modem manager.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>L</b></dt> 
<dd>Listen</dd> 
<dt><b>M</b></dt> 
<dd>List Messages</dd> 
<dt><b>S</b></dt> 
<dd>Send Message</dd> 
<dt><b>D</b></dt> 
<dd>Delete Message</dd> 
<dt><b>o</b></dt> 
<dd>target message path</dd> 
<dt><b>r</b></dt> 
<dd>recipient</dd> 
<dt><b>a</b></dt> 
<dd>attachment</dd> 
<dt><b>c</b></dt> 
<dd>content-type</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
<dt>send the message of the day to (555)555-5555</dt> 
<dd>mmsctl -S -r +15555555555 -a /etc/motd -c text/plain</dd>
</dl>
