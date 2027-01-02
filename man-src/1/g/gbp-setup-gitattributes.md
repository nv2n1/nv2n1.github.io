---
title: "gbp-setup-gitattributes(1)"
name: "gbp-setup-gitattributes"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-setup-gitattributes/"
description: "gbp-setup-gitattributes – Set up Git attributes for packaging"
---

<p>gbp-setup-gitattributes – Set up Git attributes for packaging</p> <h2>SYNOPSIS</h2>
<pre><code>gbp setup-gitattributes
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--[no-]dgit-defuse-attrs] [--all]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp setup-gitattributes</b> sets up <i>.git/info/attributes</i> in the current Git repository to sane defaults most suitable for packaging work. At the moment, this amounts to making sure no transformations happen during checkout, commit or export. More attributes may be added in future, by default all known settings are applied.</p>
<p>Upstream sources may ship <i>.gitattributes</i> files enabling certain transformations to the committed source, usually to make working with files in different encodings more convenient for the upstream authors. For Debian packaging, it is necessary to override these attributes, since they cause often unwanted conversion of files (e.g. line endings, encodings and some others). Working with such source tree is confusing, since the working tree differs from the Git history (and sometimes from the source tarball), and can lead to errors.</p>
<p>By default, <b>gbp clone</b> tries to detect the usage of <i>.gitattributes</i> in the upstream source and disables the Git attributes only when necessary.</p> <h2>OPTIONS</h2>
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
<dt><b>--[no-]dgit-defuse-attrs</b></dt> 
<dd><b>Disables all transforming attributes for all files. This is done by</b> <b>defining a macro attribute </b><b>[attr]dgit-defuse-attrs</b><b> and applying it</b> <b>to </b><b></b><i>*</i><b> together with </b><b>export-subst</b><b> and</b> <b></b><b>export-ignore</b><b>.</b> <p>This method is compatible with <b>dgit</b> and <b>git-deborig</b> which use this macro attribute. Older versions of <b>dgit</b> use an incomplete preset missing some attributes; if such is found, it is replaced by an updated definition.</p> </dd> 
<dt><b>--all</b></dt> 
<dd>Apply all known Git attribute settings. This is the default.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gbp-clone</b>(1), <b>gbp-push</b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5), <b>dgit</b>(7)</p> <h2>AUTHOR</h2>
<p>Andrej Shadura &lt;andrew@shadura.me&gt;</p>
