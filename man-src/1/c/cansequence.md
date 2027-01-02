---
title: "cansequence(1)"
name: "cansequence"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cansequence/"
description: "cansequence – manual page for cansequence 2023.03-1build1"
---

<p>cansequence – manual page for cansequence 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>cansequence [&lt;can-interface&gt;] [Options]</code></pre><h2>DESCRIPTION</h2>
<p>./cansequence: invalid option <b>--</b> '?'</p>
<p>cansequence sends CAN messages with a rising sequence number as payload. When the <b>-r</b> option is given, cansequence expects to receive these messages and prints an error message if a wrong sequence number is encountered. The main purpose of this program is to test the reliability of CAN links.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--extended</b></dt> 
<dd>send extended frame</dd> 
<dt><b>-i</b>, <b>--identifier</b>=<i>ID</i></dt> 
<dd>CAN Identifier (default = 2)</dd> 
<dt><b>--loop</b>=<i>COUNT</i></dt> 
<dd>send message COUNT times</dd> 
<dt><b>-p</b>, <b>--poll</b></dt> 
<dd>use <a href="/docs/linux/man/2-poll/">poll</a>(2) to wait for buffer space while sending</dd> 
<dt><b>-q</b>, <b>--quit</b> &lt;num&gt;</dt> 
<dd>quit if &lt;num&gt; wrong sequences are encountered</dd> 
<dt><b>-r</b>, <b>--receive</b></dt> 
<dd>work as receiver</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose (twice to be even more verbose</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>this help</dd> 
<dt><b>--version</b></dt> 
<dd>print version information and exit</dd>
</dl>
