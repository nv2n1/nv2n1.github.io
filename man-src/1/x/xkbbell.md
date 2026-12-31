---

title: "xkbbell(1)"
name: "xkbbell"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbbell/"
description: "xkbbell – XKB extension user utility"
---

<p>xkbbell – XKB extension user utility</p> <h2>SYNOPSIS</h2>
<pre><code>xkbbell [-display &lt;dpy&gt;] [-synch] [-dev &lt;id&gt;] [-force] [-nobeep] [-bf &lt;id&gt;] [-kf &lt;id&gt;] [-v &lt;volume&gt;] [-w &lt;id&gt;] [-help|-version]</code></pre><h2>DESCRIPTION</h2>
<p>user utility</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-display &lt;dpy&gt;</b></dt> 
<dd>specifies which display to use</dd> 
<dt><b>-synch</b></dt> 
<dd>turns on synchronization</dd> 
<dt><b>-dev &lt;id&gt;</b></dt> 
<dd>specifies which device to use</dd> 
<dt><b>-force</b></dt> 
<dd>force audible bell</dd> 
<dt><b>-nobeep</b></dt> 
<dd>suppress server bell, event only</dd> 
<dt><b>-bf &lt;id&gt;</b></dt> 
<dd>specifies which bell feedback to use</dd> 
<dt><b>-kf &lt;id&gt;</b></dt> 
<dd>specifies which keyboard feedback to use</dd> 
<dt><b>-v &lt;volume&gt;</b></dt> 
<dd>specifies which volume to use</dd> 
<dt><b>-w &lt;id&gt;</b></dt> 
<dd>specifies which window to use</dd> 
<dt><b>-help</b></dt> 
<dd>print list of options and exit</dd> 
<dt><b>-version</b></dt> 
<dd>print program version and exit</dd>
</dl>
<p>If neither device nor feedback are specified, xkbbell uses the default values for the core keyboard device.</p>
