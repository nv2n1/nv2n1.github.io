---
title: "yri(1)"
name: "yri"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yri/"
description: "yri – documentation tool in console for Ruby"
---

<p>yri – documentation tool in console for Ruby</p> <h2>SYNOPSIS</h2>
<pre><code>yri [options] Path_to_object</code></pre><h2>DESCRIPTION</h2>
<p><b>yard</b>(1) is an extensible documentation generation tool for the Ruby programming language. It enables the user to generate consistent, usable documentation that can be exported to a number of formats very easily, and also supports extending for custom Ruby constructs such as custom class level definitions.</p>
<p><b>yri</b>(1), synonym for <b>yard</b> <b>ri</b> gives the possibility to read the documentation for Ruby programs inside a console, pretty much like <b><a href="/docs/linux/man/1-ri/">ri</a></b>(1).</p> <h2>OPTIONS</h2> <h3>General Options:</h3>
<dl> 
<dt><b>-b</b>, <b>--db</b> <i>FILE</i></dt> 
<dd>Use a specified .yardoc db to search in</dd> 
<dt><b>-T</b>, <b>--no-pager</b></dt> 
<dd>No pager</dd> 
<dt><b>-p</b>, <b>--pager</b> <i>PAGER</i></dt> 
<dd>Use <i>PAGER</i> as a pager</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>-e</b>, <b>--load</b> <i>FILE</i></dt> 
<dd>A Ruby script to load before running command.</dd> 
<dt><b>--plugin</b> <i>PLUGIN</i></dt> 
<dd>Load a YARD plugin (gem with `yard-' prefix)</dd> 
<dt><b>--legacy</b></dt> 
<dd>Use old style Ruby parser and handlers. Always on in 1.8.x.</dd> 
<dt><b>--safe</b></dt> 
<dd>Enable safe mode for this instance</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Show no warnings.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Show more information.</dd> 
<dt><b>--debug</b></dt> 
<dd>Show debugging information.</dd> 
<dt><b>--backtrace</b></dt> 
<dd>Show stack traces</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message, similar to this page.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>yri</b> <i>String#gsub</i></p> <h2>SEE ALSO</h2>
<p><b>yard</b>(1).</p> <h2>AUTHORS</h2>
<p><b>yard</b> has been developed by Loren Segal &lt;lsegal@soen.ca&gt;.</p>
<p>This manual page has been written for the Debian Project by Cédric Boutillier (but may used by others).</p>
