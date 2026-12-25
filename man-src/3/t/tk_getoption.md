---
title: "tk_getoption(3)"
name: "tk_getoption"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getoption/"
description: "Tk_GetOption – retrieve an option from the option database"
---

<p>Tk_GetOption – retrieve an option from the option database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_Uid
Tk_GetOption(tkwin, name, class)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>Name of desired option.</dd> 
<dt>const char <i>*class</i> (in)</dt> 
<dd>Class of desired option. Null means there is no class for this option; do lookup based on name only.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure is invoked to retrieve an option from the database associated with <i>tkwin</i>'s main window. If there is an option for <i>tkwin</i> that matches the given <i>name</i> or <i>class</i>, then it is returned in the form of a Tk_Uid. If multiple options match <i>name</i> and <i>class</i>, then the highest-priority one is returned. If no option matches, then NULL is returned.</p>
<p><b>Tk_GetOption</b> caches options related to <i>tkwin</i> so that successive calls for the same <i>tkwin</i> will execute much more quickly than successive calls for different windows.</p> <h2>KEYWORDS</h2>
<p>class, name, option, retrieve</p>
