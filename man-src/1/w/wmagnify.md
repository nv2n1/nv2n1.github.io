---
title: "wmagnify(1)"
name: "wmagnify"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmagnify/"
description: "wmagnify – magnify parts of the screen"
---

<p>wmagnify – magnify parts of the screen</p>
 <h2>SYNOPSIS</h2>
<pre><code>wmagnify [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>wmagnify</b> is a tool which allows you to magnify parts of the screen. The main difference from <b>xmag</b> is that the image is refreshed automatically, following the cursor on the screen.</p>
 <h2>OPTIONS</h2>
<p>The following command line options are available:</p>
<dl> 
<dt><b>-display</b> <i>display</i></dt> 
<dd>Show the magnified area on this <i>display</i>.</dd> 
<dt><b>--help</b></dt> 
<dd>print a help message with the list of options.</dd> 
<dt><b>-m</b> <i>factor</i></dt> 
<dd>Change the magnification factor, default is 2. You can change this also while running the program, using the keys described below.</dd> 
<dt><b>-r</b> <i>delay</i></dt> 
<dd>Change the refresh delay, in milliseconds. Default is 200.</dd> 
<dt><b>-vdisplay</b> <i>display</i></dt> 
<dd>Take the area to be magnified from this <i>display</i> instead of using the same display as for visualisation.  </dd>
</dl> <h2>KEYS</h2>
<p>The following keys can be pressed while <b>wmagnify</b> is running to change its behaviour.</p>
<dl> 
<dt><b>1</b>,<b>2</b>,<b>3</b>,<b>4</b>,<b>5</b>,<b>6</b>,<b>7</b>,<b>8</b>,<b>9</b></dt> 
<dd>Change the magnification factor.</dd> 
<dt><b>&lt;space&gt;</b>, <b>f</b></dt> 
<dd>Freeze the camera, making it magnify only the current position.</dd> 
<dt><b>n</b></dt> 
<dd>Create a new window.</dd> 
<dt><b>m</b></dt> 
<dd>Show/hide the pointer hot spot mark.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xmag/">xmag</a></b>(1), <b>wmaker</b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Andrea Bolognani &lt;eof@kiyuko.org&gt; for the Debian project, but may be used by others.</p>
