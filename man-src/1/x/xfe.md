---
title: "xfe(1)"
name: "xfe"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfe/"
description: "xfe – A lightweight file manager for X Window"
---

<p>xfe – A lightweight file manager for X Window</p> <h2>SYNOPSIS</h2>
<pre><code>xfe [-h] [--help] [-v] [--version] [-i] [--iconic] [-m] [--maximized] [-p n] [--panel n] [FOLDER | FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>X File Explorer (xfe) is a lightweight file manager for X Window, written using the FOX toolkit. It is desktop independent and can easily be customized. It has Windows Commander or MS-Explorer look and it's very fast and light weight. Xfe is based on X Win Commander, written by Maxim Baranov.</p> <h2>AUTHOR</h2>
<p>Roland Baudin &lt;roland65@free.fr&gt;.</p> <h2>OPTIONS</h2>
<p>xfe accepts the following options:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print the help screen and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-i, --iconic</b></dt> 
<dd>Start iconified.</dd> 
<dt><b>-m, --maximized</b></dt> 
<dd>Start maximized.</dd> 
<dt><b>-p n, --panel n</b></dt> 
<dd>Force panel view mode to n (n=0 =&gt; Tree and one panel, n=1 =&gt; One panel, n=2 =&gt; Two panels, n=3 =&gt; Tree and two panels).</dd> 
<dt><b>FOLDER | FILE</b></dt> 
<dd>Specifies a list of folders or files to open when starting xfe. They can be regular paths like /home/test, or URIs like file:///home/test. The first two folders are displayed in the file panels, the others are ignored. The number of files to open is not limited.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xfa</b>(1), <b>xfi</b>(1), <b>xfp</b>(1) <b>xfw</b>(1),</p>
