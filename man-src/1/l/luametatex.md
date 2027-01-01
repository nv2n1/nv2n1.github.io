---
title: "luametatex(1)"
name: "luametatex"
section: "1"
letter: "l"
url: "/docs/linux/man/1-luametatex/"
description: "luametatex – Next generation ConTeXt procession engine."
---

<p>luametatex – Next generation ConTeXt procession engine.</p> <h2>SYNOPSIS</h2>
<pre><code>luametatex --lua=FILE [OPTION]... [TEXNAME[.tex]] [COMMANDS]
luametatex --lua=FILE [OPTION]... RST-LINE
luametatex --lua=FILE [OPTION]... &amp;FMT ARGS</code></pre><h2>DESCRIPTION</h2>
<p>Run LuaMetaTeX on TEXNAME, usually creating TEXNAME.pdf. Any remaining COMMANDS are processed as luatex input, after TEXNAME is read.</p>
<p>Alternatively, if the first non-option argument begins with a backslash, LuaMetaTeX interprets all non-option arguments as an input line.</p>
<p>Alternatively, if the first non-option argument begins with a &amp;, the next word is taken as the FMT to read, overriding all else. Any remaining arguments are processed as above.</p>
<p>If no arguments or options are specified, prompt for input.</p>
<p>The following regular options are understood:</p>
<dl> 
<dt><b>--credits</b></dt> 
<dd>display credits and exit</dd> 
<dt><b>--fmt</b>=<i>FORMAT</i></dt> 
<dd>load the format file FORMAT</dd> 
<dt><b>--help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>--ini</b></dt> 
<dd>be iniluametatex, for dumping formats</dd> 
<dt><b>--jobname</b>=<i>STRING</i></dt> 
<dd>set the job name to STRING</dd> 
<dt><b>--lua</b>=<i>FILE</i></dt> 
<dd>load and execute a lua initialization script</dd> 
<dt><b>--version</b></dt> 
<dd>display version and exit</dd>
</dl>
<p>Alternate behaviour models can be obtained by special switches</p>
<dl> 
<dt><b>--luaonly</b></dt> 
<dd>run a lua file, then exit</dd>
</dl>
<p>Loading libraries from Lua is blocked unless one explicitly permits it:</p>
<dl> 
<dt><b>--permitloadlib</b></dt> 
<dd>permit loading of external libraries (coming)</dd>
</dl>
<p>See the reference manual for more information about the startup process.</p> <h2>REPORTING BUGS</h2>
<p>Email bug reports to dev-context@ntg.nl.</p>
<p>Execute 'luametatex <b>--credits</b>' for credits and version details.</p>
<p>There is NO warranty. Redistribution of this software is covered by the terms of the GNU General Public License, version 2 or (at your option) any later version. For more information about these matters, see the file named COPYING and the LuaMetaTeX source.</p>
<p>Functionality : level 20230310 <br/> Support : context@ntg.nl <br/> Copyright : The Lua(Meta)TeX Team(s) (2005-2023+)</p>
<p>The LuaMetaTeX project is related to ConTeXt development. This macro package tightly integrates TeX and MetaPost in close cooperation with Lua. Updates will happen in sync with ConTeXt and when needed. Don't be fooled by unchanged dates: long term stability is the objective.</p>
