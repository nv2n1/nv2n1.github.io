---
title: "yard(1)"
name: "yard"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yard/"
description: "yard – documentation tool for Ruby"
---

<p>yard – documentation tool for Ruby</p> <h2>SYNOPSIS</h2>
<pre><code>yard command [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>yard</b> is an extensible documentation generation tool for the Ruby programming language. It enables the user to generate consistent, usable documentation that can be exported to a number of formats very easily, and also supports extending for custom Ruby constructs such as custom class level definitions.</p>
<p>Below are listed the commands that can be passed to the <b>yard</b> on the command line. For more details about a <i>command</i>, use <b>yard</b> <b>help</b> <i>command</i> from the command line.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>config</b></dt> 
<dd>Views or edits current global configuration</dd> 
<dt><b>diff</b></dt> 
<dd>Returns the object diff of two gems or .yardoc files</dd> 
<dt><b>display</b></dt> 
<dd>Displays a formatted object</dd> 
<dt><b>doc</b></dt> 
<dd>Generates documentation. <b>yardoc</b>(1) is a synonym of <b>yard</b> <b>doc</b>.</dd> 
<dt><b>gems</b></dt> 
<dd>Builds YARD index for gems</dd> 
<dt><b>graph</b></dt> 
<dd>Graphs class diagram using Graphviz</dd> 
<dt><b>help</b></dt> 
<dd>Retrieves help for a command</dd> 
<dt><b>i18n</b></dt> 
<dd>Generates .pot file from source code and extra documentation</dd> 
<dt><b>list</b></dt> 
<dd>Lists all constant and methods. Uses <b>yard</b> <b>doc</b> <b>--list</b>.</dd> 
<dt><b>markups</b></dt> 
<dd>Lists all available markup types and libraries</dd> 
<dt><b>ri</b></dt> 
<dd>A tool to view documentation in the console like <b><a href="/docs/linux/man/1-ri/">ri</a></b>(1). <b>yri</b>(1) is a synonym of <b>yard</b> <b>ri</b>.</dd> 
<dt><b>server</b></dt> 
<dd>Runs a local documentation server</dd> 
<dt><b>stats</b></dt> 
<dd>Prints documentation statistics on a set of files</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>yardoc</b>(1), <b>yri</b>(1).</p> <h2>AUTHORS</h2>
<p><b>yard</b> has been developed by Loren Segal &lt;lsegal@soen.ca&gt;.</p>
<p>This manual page has been written for the Debian Project by Cédric Boutillier (but may used by others).</p>
