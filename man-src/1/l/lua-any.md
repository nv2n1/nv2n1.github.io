---
title: "lua-any(1)"
name: "lua-any"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lua-any/"
description: "lua-any – Helper script for multi-Lua-version shebang lines"
---

<p><b>lua-any </b>- Helper script for multi-Lua-version shebang lines <b></b></p> <h2>DESCRIPTION</h2>
<p>Some Lua scripts work with multiple versions of Lua but not all of them. The upstream author of the software may hence have chosen the loose shebang line:</p>

<pre>                #!/usr/bin/env lua
</pre><p>In Debian /usr/bin/lua is a valid Lua interpreter but it is under the control of the user, that can set its value to the Lua version of its choice, even one that is not able to run the script in question.</p><p>lua-any is a helper that understands metadata written in comments and selects a valid Lua interpreter. Example:</p>

<pre>                #!/usr/bin/env lua-any
                -- Lua-Versions: 5.1 5.3
</pre><p>lua-any tests in turn the existence of lua5.1 and lua5.3 and executes the script with the first existing interpreter.</p><h2>SYNTAX</h2>
<p>lua-any looks only at the first 10 lines of the script for metadata, i.e. it processes the file trough the head utility.</p>
<p>The format of a line is essentially key:value, where leading and trailing spaces are removed from value. The key is matched in a case insensitive way. The Lua comment, --, must have no leading spaces.</p>
<p>The following keys are supported:</p>
<dl> 
<dt><b>Lua-Versions</b></dt> 
<dd>Space separated list of Lua versions.</dd> 
<dt><b>Lua-Root</b></dt> 
<dd>The common root of all interpreters. By default its value is /usr/bin/lua. Each Lua version selected in Lua-Versions is simply appended to it in order to obtain the full name of the interpreter.</dd> 
<dt><b>Lua-Args</b></dt> 
<dd>Extra arguments to be passed to Lua interpreters, like <b>-l</b> lfs. By default this is empty.</dd>
</dl> <h2>DEBIAN NOTES</h2>
<p>A package using lua-any should declare its dependencies on Lua interpreters using a disjunction. Example:</p>

<pre>                Depends: lua-any, lua5.1 | lua5.3
</pre> <h2>AUTHOR</h2>
<p>Enrico Tassi &lt;gareuselesinge@debian.org&gt;</p>
