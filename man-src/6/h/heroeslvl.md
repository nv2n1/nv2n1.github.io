---
title: "heroeslvl(6)"
name: "heroeslvl"
section: "6"
letter: "h"
url: "/docs/linux/man/6-heroeslvl/"
description: "heroeslvl – inspect Heroes' level files"
---

<p>heroeslvl – inspect Heroes' level files</p> <h2>SYNOPSIS</h2>
<pre><code>heroeslvl [OPTIONS]... levels</code></pre><h2>DESCRIPTION</h2>
<p>Heroeslvl is a tool used to inspect Heroes' level files.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display version number</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help</dd> 
<dt><b>-p</b>, <b>--print</b>=<i>WHAT</i></dt> 
<dd>select information to display. WHAT should be one or more of these characters:</dd> 
<dt>d</dt> 
<dd>print square directions</dd> 
<dt>f</dt> 
<dd>print filename</dd> 
<dt>h</dt> 
<dd>print header</dd> 
<dt>i</dt> 
<dd>print tile details</dd> 
<dt>t</dt> 
<dd>print square type map</dd> 
<dt>T</dt> 
<dd>print type keys</dd> 
<dt>w</dt> 
<dd>print square wall map</dd> 
<dt>@</dt> 
<dd>print tunnels</dd> 
<dt><b>-i</b>, <b>--indent</b></dt> 
<dd>indent everything but the filename</dd>
</dl>
<p>When no options are given, the default is <b>-ipfh</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;heroes-bugs@lists.sourceforge.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 Alexandre Duret-Lutz. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
