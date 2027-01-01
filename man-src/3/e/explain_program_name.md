---
title: "explain_program_name(3)"
name: "explain_program_name"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_program_name/"
description: "explain_program_name – manipulate the program name"
---

<p>explain_program_name – manipulate the program name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/libexplain.h&gt;
const char *explain_program_name_get(void);
void explain_program_name_set(const char *name);
void explain_program_name_assemble(int yesno);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to manipulate libexplain's idea of the command name of the current process, and whether or not that name is included in error messages.</p> <h3>explain_program_name_get</h3>
<p>const char *explain_program_name_get(void);</p>
<p>The <b>explain_program_name_get</b> function may be used to obtain the command name of the calling process. Depending on how capable /proc is on your system, or, failing that, how capable <i>lsof</i>(1) is on your system, this may or may not produce a sensible result. It works well on Linux.</p>
<dl> 
<dt>Returns:</dt> 
<dd>pointer to string containing the command name (no slashes) of the calling process.</dd>
</dl> <h3>explain_program_name_set</h3>
<p>void explain_program_name_set(const char *name);</p>
<p>The <b>explain_program_name_set</b> function may be used to set the libexplain libraries' idea of the command name of the calling process, setting the string to be returned by the <i>explain_program_name_get</i>(3) function. This overrides the automatic behavior, which can be quite desirable in commands that can be invoked with more than one name, <i>e.g.</i> if they are a hard link synonym.</p>
<p>This also sets the option to include the program name in all of the error messages issued by the <i>explain_*_or_die</i>(3) functions.</p>
<dl> 
<dt><i>name</i></dt> 
<dd>The name of the calling process. Only the basename will be used if a path containing slashes is given.</dd>
</dl> <h3>explain_program_name_assemble</h3>
<p>void explain_program_name_assemble(int yesno);</p>
<p>The explain_program_name_assemble function is used to control whether or not the name of the calling process is to be included in error messages issued by the <i>explain_*_or_die</i>(3) functions. If not explicitly set, is controlled by the EXPLAIN_OPTIONS environment variable, or defaults to true if not set there either.</p>
<dl> 
<dt><i>yesno</i></dt> 
<dd>non‐zero (true) to have program name included, zero (false) to have program name excluded.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
