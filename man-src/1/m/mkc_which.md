---
title: "mkc_which(1)"
name: "mkc_which"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkc_which/"
description: "locate a program file in the users $PATH environment variable"
---

<p>locate a program file in the users $PATH environment variable</p> <h2>SYNOPSIS</h2>
<pre><code>mkc_which [-x] name</code></pre><h2>DESCRIPTION</h2>
<p><b>mkc_which</b> takes a name and looks for the file which would be executed had this name been given as a command. The argument is searched for along the user's <b>PATH</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-x</b></dt> 
<dd>If <b>name</b> is not found or non-executable, exit status is zero.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>if the specified command is found and executable</dd> 
<dt><b>1</b></dt> 
<dd>if the specified command is nonexistent or not executable</dd> 
<dt><b>2</b></dt> 
<dd>if an invalid option is specified</dd>
</dl> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>
