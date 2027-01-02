---
title: "gbp-config(1)"
name: "gbp-config"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-config/"
description: "gbp-config – Query configuration values"
---

<p>gbp-config – Query configuration values</p> <h2>SYNOPSIS</h2>
<pre><code>gbp config
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] {command.option | command}</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp config</b> prints values from the configuration files. It interpolates the value for <i>option</i> of <i>command</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print version of the program, i.e. version of the git-buildpackage suite</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose execution</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>--color=</b>[auto|on|off]</dt> 
<dd>Whether to use colored output.</dd> 
<dt><b>--color-scheme=</b><i>COLOR_SCHEME</i></dt> 
<dd>Colors to use in output (when color is enabled). The format for COLOR_SCHEME is '&lt;debug&gt;:&lt;info&gt;:&lt;warning&gt;:&lt;error&gt;'. Numerical values and color names are accepted, empty fields imply the default color. For example, <b>--git-color-scheme=</b>'cyan:34::' would show debug messages in cyan, info messages in blue and other messages in default (i.e. warning and error messages in red).</dd>
</dl> <h2>EXIT CODES</h2>
<p>When <b>gbp config</b> finishes, it indicates success or failure with its exit code:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Success.</dd> 
<dt><b>1</b></dt> 
<dd>Failed to parse command line</dd> 
<dt><b>2</b></dt> 
<dd>The value did not exist</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print the value <b>upstream-branch</b> that <b>gbp buildpackage</b> would use:</p>

<pre>    $ gbp config buildpackage.upstream-branch
    buildpackage.upstream-branch=upstream</pre>
<p>Print the values of all of <b>gbp buildpackage</b> options</p>

<pre>    $ gbp config buildpackage
    buildpackage.upstream-branch=upstream
    buildpackage.debian-branch=master
    ...</pre> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
