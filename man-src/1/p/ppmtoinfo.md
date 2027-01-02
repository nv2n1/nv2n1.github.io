---
title: "ppmtoinfo(1)"
name: "ppmtoinfo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppmtoinfo/"
description: "ppmtoinfo – convert a portable pixmap into an Amiga .info file"
---

<p>ppmtoinfo – convert a portable pixmap into an Amiga .info file</p> <h2>SYNOPSIS</h2>
<pre><code>ppmtoinfo [-type icontype] [-floyd|-fs] [-map mapfile] [ppmfile] [ppmfile]</code></pre><h2>DESCRIPTION</h2>
<p>This manpage documents briefly the <b>ppmtoinfo</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>ppmtoinfo</b> is a program that converts portable pixmap (.ppm) files into the Amiga info format which is used to store icons as.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-type</b><i> icontype</i></dt> 
<dd>set the type of the icon.</dd> 
<dt><b>-floyd, -fs</b></dt> 
<dd>Enable Floyd-Steinberg</dd> 
<dt><b>-map</b><i> mapfile</i></dt> 
<dd>Use the map file mapfile</dd>
</dl> <h2>ICON TYPES</h2>
<p>The <b>-type</b> option lets you set the type of the icon you creat. The parameter can be any of</p>
<dl> 
<dt><b>appicon</b></dt> 
<dd>A normal application</dd> 
<dt><b>device</b></dt> 
<dd>A device</dd> 
<dt><b>disk</b></dt> 
<dd>A disk</dd> 
<dt><b>drawer</b></dt> 
<dd>A drawer (directory)</dd> 
<dt><b>garbage</b></dt> 
<dd>A garbage can</dd> 
<dt><b>kick</b></dt> 
<dd>A kickstart?</dd> 
<dt><b>project</b></dt> 
<dd>A project?</dd> 
<dt><b>tool</b></dt> 
<dd>A toolbox?  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>amiwm</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jorgen Schaefer &lt;forcer@mindless.com&gt; for the Debian GNU/Linux system (but may be used by others).</p>
