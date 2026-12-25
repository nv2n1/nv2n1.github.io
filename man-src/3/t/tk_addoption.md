---
title: "tk_addoption(3)"
name: "tk_addoption"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_addoption/"
description: "Tk_AddOption – Add an option to the option database"
---

<p>Tk_AddOption – Add an option to the option database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
void
Tk_AddOption(tkwin, name, value, priority)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>Multi-element name of option.</dd> 
<dt>const char <i>*value</i> (in)</dt> 
<dd>Value of option.</dd> 
<dt>int <i>priority</i> (in)</dt> 
<dd>Overall priority level to use for option.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure is invoked to add an option to the database associated with <i>tkwin</i>'s main window. <i>Name</i> contains the option being specified and consists of names and/or classes separated by asterisks or dots, in the usual X format. <i>Value</i> contains the text string to associate with <i>name</i>; this value will be returned in calls to <b>Tk_GetOption</b>. <i>Priority</i> specifies the priority of the value; when options are queried using <b>Tk_GetOption</b>, the value with the highest priority is returned. <i>Priority</i> must be between 0 and <b>TK_MAX_PRIO</b> (100). Some common priority values are:</p>
<dl> 
<dt><b>TK_WIDGET_DEFAULT_PRIO</b></dt> 
<dd>Used for default values hard-coded into widgets.</dd> 
<dt><b>TK_STARTUP_FILE_PRIO</b></dt> 
<dd>Used for options specified in application-specific startup files.</dd> 
<dt><b>TK_USER_DEFAULT_PRIO</b></dt> 
<dd>Used for options specified in user-specific defaults files, such as <b>.Xdefaults</b>, resource databases loaded into the X server, or user-specific startup files.</dd> 
<dt><b>TK_INTERACTIVE_PRIO</b></dt> 
<dd>Used for options specified interactively after the application starts running.</dd>
</dl> <h2>KEYWORDS</h2>
<p>class, name, option, add</p>
