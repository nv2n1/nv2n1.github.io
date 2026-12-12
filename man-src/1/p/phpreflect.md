---

title: "phpreflect(1)"
name: "phpreflect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phpreflect/"
description: "phpreflect – Reverse-engineer classes, interfaces, functions, constants, namespaces and more"
---

<p> phpreflect &#8211; Reverse-engineer classes, interfaces, functions, constants, namespaces and more </p>
<h2>SYNOPSIS</h2>
<p> <code>phpreflect</code> [<i>options</i>] <i>command</i> [<i>arguments</i>]</p>
<h2>DESCRIPTION</h2>
<p> The <a href="/docs/linux/man/1-phpreflect/">phpreflect</a>(1) command parse any data source, to find out elements, such as classes, interfaces, functions, constants, namespaces.</p>
<h2>OPTIONS</h2>
<p> <code>-h, --help</code></p>
<dl>
<dd> Display this help message.</dd></dl>
<p> <code>-q, --quiet</code></p>
<dl>
<dd> Do not output any message.</dd></dl>
<p> <code>-v|vv|v, --verbose</code></p>
<dl>
<dd> Increase the verbosity of messages: 1 for normal output, 2 for more verbose output and 3 for debug.</dd></dl>
<p> <code>-V, --version</code></p>
<dl>
<dd> Display this application version.</dd></dl>
<p> <code>--ansi</code></p>
<dl>
<dd> Force ANSI output.</dd></dl>
<p> <code>--no-ansi</code></p>
<dl>
<dd> Disable ANSI output.</dd></dl>
<p> <code>--profile</code></p>
<dl>
<dd> Display timing and memory usage information.</dd></dl>
<p> <code>--progress</code></p>
<dl>
<dd> Show progress bar.</dd></dl>
<p> <code>--output</code></p>
<dl>
<dd> Write results to file or URL.</dd></dl>
<p> <code>--manifest</code></p>
<dl>
<dd> Show which versions of dependencies are bundled (PHAR version only).</dd></dl>
<h2>ANALYSER:LIST COMMAND</h2>
<p> The <a href="/docs/linux/man/1-phpreflect/">phpreflect</a>(1) <i>analyser:list</i> command is used to show what analysers are installed (see CONF FILES section).</p>
<h2>ANALYSER:RUN COMMAND</h2>
<p> The <a href="/docs/linux/man/1-phpreflect/">phpreflect</a>(1) <i>analyser:run</i> command is used to analyse a data source and display results. </p>
<p> Usage: </p>
<dl>
<dd>
<pre><code>
phpreflect analyser : run[--alias][--format[= "..."]][--filter[= "..."]] source[analysers1]...[analysersN]
</code></pre>
</dd></dl>
<p> Where: </p>
<p> <code>source</code></p>
<dl>
<dd> Identify a data source; may be declared in a json configuration file (see CONF FILES section)</dd></dl>
<p> <code>--alias</code></p>
<dl>
<dd> If set, the source refers to its alias</dd></dl>
<p> <code>--format</code></p>
<dl>
<dd> If set, convert result to a specific format. (default: false)</dd></dl>
<p> <code>--filter</code></p>
<dl>
<dd> Resource that provide a closure to filter results. (default: false)</dd></dl>
<p> <code>analysers1</code> &#8230; <code>analysersN</code></p>
<dl>
<dd> Identify one or more analyser to execute. See <i>analyser:list</i> command to know what analysers are available. (default: [&quot;structure&quot;])</dd></dl>
<h2>CONFIG:VALIDATE COMMAND</h2>
<p> The <a href="/docs/linux/man/1-phpreflect/">phpreflect</a>(1) <i>config:validate</i> command is used to check syntax of your json configuration file </p>
<p> Usage: </p>
<dl>
<dd>
<pre>
phpreflect config:validate [file]
</pre>
</dd></dl>
<p> Where: </p>
<p> <code>file</code></p>
<dl>
<dd> Path to phpreflect.json file (optional)</dd></dl>
<h2>DIAGNOSE:RUN COMMAND</h2>
<p> The <a href="/docs/linux/man/1-phpreflect/">phpreflect</a>(1) <i>diagnose:run</i> command is used to identify common errors on a platform. </p>
<p> Usage: </p>
<dl>
<dd>
<pre>
phpreflect diagnose:run [-vv|-vvv]
</pre>
</dd></dl>
<h2>DIAGRAM:CLASS COMMAND</h2>
<p> The <a href="/docs/linux/man/1-phpreflect/">phpreflect</a>(1) <i>diagram:class</i> command is used to generate diagram about a user class present in a data source </p>
<p> Usage: </p>
<dl>
<dd>
phpreflect diagram : class[&#8211;alias][&#8211;engine[= &#8220;&#8230;&#8221;]] argument source
</dd></dl>
<p> Where: </p>
<p> <code>argument</code></p>
<dl>
<dd> Name of the class to inspect</dd></dl>
<p> <code>source</code></p>
<dl>
<dd> Identify a data source; may be declared in a json configuration file (see CONF FILES section)</dd></dl>
<p> <code>--alias</code></p>
<dl>
<dd> If set, the source refers to its alias</dd></dl>
<p> <code>--engine</code></p>
<dl>
<dd> Graphical syntax. (default: &quot;plantuml&quot;)</dd></dl>
<h2>DIAGRAM:PACKAGE COMMAND</h2>
<p> The <a href="/docs/linux/man/1-phpreflect/">phpreflect</a>(1) <i>diagram:package</i> command is used to generate diagram about namespaces in a data source </p>
<p> Usage: </p>
<dl>
<dd>
phpreflect diagram : package[&#8211;alias][&#8211;engine[= &#8220;&#8230;&#8221;]] argument source
</dd></dl>
<p> Where: </p>
<p> <code>argument</code></p>
<dl>
<dd> Name of the namespace to inspect</dd></dl>
<p> <code>source</code></p>
<dl>
<dd> Identify a data source; may be declared in a json configuration file (see CONF FILES section)</dd></dl>
<p> <code>--alias</code></p>
<dl>
<dd> If set, the source refers to its alias</dd></dl>
<p> <code>--engine</code></p>
<dl>
<dd> Graphical syntax. (default: &quot;plantuml&quot;)</dd></dl>
<h2>PLUGIN:LIST COMMAND</h2>
<p> The <a href="/docs/linux/man/1-phpreflect/">phpreflect</a>(1) <i>plugin:list</i> command is used to show what plugins are installed (see CONF FILES section).</p>
<h2>REFLECTION:CLASS COMMAND</h2>
<p> The <a href="/docs/linux/man/1-phpreflect/">phpreflect</a>(1) <i>reflection:class</i> command is used to give information about a user class present in a data source. </p>
<p> Usage: </p>
<dl>
<dd>
phpreflect reflection : class[&#8211;alias][&#8211;format = &#8220;&#8230;&#8221;] argument source
</dd></dl>
<p> Where: </p>
<p> <code>argument</code></p>
<dl>
<dd> Name of the class to reflect.</dd></dl>
<p> <code>source</code></p>
<dl>
<dd> Identify a data source; may be declared in a json configuration file (see CONF FILES section)</dd></dl>
<p> <code>--alias</code></p>
<dl>
<dd> If set, the source refers to its alias</dd></dl>
<p> <code>--format</code></p>
<dl>
<dd> To ouput results in other formats. (default: &quot;txt&quot;)</dd></dl>
<h2>REFLECTION:FUNCTION COMMAND</h2>
<p> The <a href="/docs/linux/man/1-phpreflect/">phpreflect</a>(1) <i>reflection:function</i> command is used to give information about a user function present in a data source. </p>
<p> Usage: </p>
<dl>
<dd>
<pre><code>
phpreflect reflection : function[--alias][--format = "..."] argument source
</code></pre>
</dd></dl>
<p> Where: </p>
<p> <code>argument</code></p>
<dl>
<dd> Name of the function to reflect.</dd></dl>
<p> <code>source</code></p>
<dl>
<dd> Identify a data source; may be declared in a json configuration file (see CONF FILES section)</dd></dl>
<p> <code>--alias</code></p>
<dl>
<dd> If set, the source refers to its alias</dd></dl>
<p> <code>--format</code></p>
<dl>
<dd> To ouput results in other formats. (default: &quot;txt&quot;)</dd></dl>
<h2>EXIT STATUS</h2>
<p> <code>0</code></p>
<dl>
<dd> Success</dd></dl>
<p> <code>1</code></p>
<dl>
<dd> Failure (syntax or usage error; configuration error; unexpected error).</dd></dl>
<h2>CONF FILES</h2>
<p> A configuration file contains data sources that can be analysed, but also optional plugins and analysers installed. Require configuration file is loaded in the following order: </p>
<dl>
<dd> 1. The CONF_FILE specified by the environment variables BARTLETTRC and BARTLETT_SCAN_DIR.</dd></dl>
<dl>
<dd> 2. phpreflect.json from the current directory.</dd></dl>
<dl>
<dd> 3. phpreflect.json from the User $HOME/.config directory.</dd></dl>
<dl>
<dd> 4. phpreflect.json from the /etc directory.</dd></dl>
<h2>BUGS</h2>
<p> Report any issue at <a rel="nofollow" href="https://github.com/llaville/php-reflect/issues">https://github.com/llaville/php-reflect/issues</a></p>
<h2>AUTHORS</h2>
<p> The Command-Line Interface (CLI) version was introduced in version 2.0 and is written by Laurent Laville.</p>
<h2>SEE ALSO</h2>
<p> Main web site: <a rel="nofollow" href="http://php5.laurent-laville.org/reflect/">http://php5.laurent-laville.org/reflect/</a></p>
<h2>COPYRIGHT</h2>
<p> Copyright (C) 2011-2015 Laurent Laville.</p>
<h2>LICENSE</h2>
<p> Free use of this software is granted under the terms of the BSD 3-clause license. </p>
