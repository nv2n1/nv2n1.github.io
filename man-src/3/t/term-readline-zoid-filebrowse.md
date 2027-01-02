---
title: "Term::ReadLine::Zoid::FileBrowse(3)"
name: "term-readline-zoid-filebrowse"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-readline-zoid-filebrowse/"
description: "Term::ReadLine::Zoid::FileBrowse – a readline file browser mode"
---

<p>Term::ReadLine::Zoid::FileBrowse – a readline file browser mode</p> <h2>SYNOPSIS</h2>
<pre><code>This class is used as a mode under Term::ReadLine::Zoid, see there for usage details.</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a &quot;file browse&quot; mode that lets you interactively select files and navigate your file-system.</p> <h2>KEY MAPPING</h2>
<dl> 
<dt>up (<i>select_previous</i>)</dt> 
 
<dt>down (<i>select_next</i>)</dt> 
 
<dt>right (<i>select_next_col</i>)</dt> 
 
<dt>left (<i>select_previous_col</i>)</dt> 
 
<dt>page_up (<i>page_up</i>)</dt> 
 
<dt>page_down (<i>page_down</i>)</dt> 
 
<dt>return (<i>accept_line</i>)</dt> 
 
<dt>^C (<i>return_empty_string</i>)</dt> 
 
<dt>escape (<i>switch_mode</i>)</dt> 
 
<dt>/ (<i>fb_mini_buffer</i>)</dt> 
 
<dt>space (<i>toggle_mark</i>)</dt> 
 
<dt>. (<i>toggle_hide_hidden</i>)</dt> 

</dl> <h2>TODO</h2>
<p>make fb_prompt config compatible with PS1 stuff and keep $ENV{CLICOLOR} in mind</p> <h2>AUTHOR</h2>
<p>Jaap Karssenberg (Pardus) &lt;pardus@cpan.org&gt;</p>
<p>Copyright (c) 2004 Jaap G Karssenberg. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Term::ReadLine::Zoid</p>
