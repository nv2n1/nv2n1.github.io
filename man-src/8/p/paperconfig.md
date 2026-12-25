---
title: "paperconfig(8)"
name: "paperconfig"
section: "8"
letter: "p"
url: "/docs/linux/man/8-paperconfig/"
description: "paperconfig – configure the system default paper size"
---

<p><b>paperconfig</b> - configure the system default paper size</p> <h2>SYNOPSIS</h2>
<pre><code>paperconfig [--version|--help|--paper
    papername|--choose]</code></pre><h2>DESCRIPTION</h2>
<p><b>paperconfig</b> queries the current paper size, and sets the system default paper to be used by tools using the <b>papersize</b> file. It can either ask interactively for the paper to use or be called non-interactively by scripts.</p>
<p>When the paper size has been changed, <b>paperconfig</b> notifies other packages of the change by running the scripts in the <i>/etc/libpaper.d</i> directory.</p>
<p>When no paper is specified, <b>paperconfig</b> prints the current system paper size.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v<b>, </b><b>--version</b></b></dt> 
<dd>Print the version of <b>paperconfig</b> and exit.</dd> 
<dt><b>-h<b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-p<b>, </b><b>--paper</b></b><i><b> papername</b></i></dt> 
<dd>Use <i>papername</i> if possible. If <i>papername</i> is not a valid paper, print an error message and exit.</dd> 
<dt><b>-c<b>, </b><b>--choose</b></b></dt> 
<dd>Choose system paper interactively.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/libpaper.d</i></dt> 
<dd>Directory of scripts to run after the paper size has been changed. This package puts no scripts here, but other packages may. <b>run-parts</b> is used to run the scripts. Therefore their names must comply with <b>run-part</b>'s naming requirements.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yves Arrouye &lt;arrouye@debian.org&gt;, Reuben Thomas &lt;rrt@sc3d.org&gt;</p> <h2>SEE ALSO</h2>
<p>paper(1), runparts(8)</p>
