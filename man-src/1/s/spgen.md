---
title: "spgen(1)"
name: "spgen"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spgen/"
description: "spgen – harden a Coccinelle semantic patch"
---

<p>spgen – harden a Coccinelle semantic patch</p>
<p><b>spgen</b> <i>&lt;SmPL-patch.cocci&gt;</i> <b>[-c | --config &lt;spgen config&gt;]</b> <b>[-i | --interactive]</b> <b>[--default]</b> <b>[-o &lt;output file&gt;]</b> <b>[--no-output]</b> <b>[-help | --help]</b></p>
 <h2>DESCRIPTION</h2>
<p><b>spgen</b> is a source-to-source transformation tool for hardening Coccinelle semantic patch scripts. <br/> It takes a semantic patch and outputs the same patch with added metadata and more options in the form of virtual rules:</p>

<p>- <b>patch</b>: used for + or - rules that transform matching C code.</p><p>- <b>context</b>: used for * rules that find matching C code.</p>
<p>- <b>org</b>: used for script rules that output matches in emacs org format.</p>
<p>- <b>report</b>: used for script rules that output matches in pretty print format.</p> <p>A semantic patch hardened with <b>spgen</b> thus preserves the functionality of the original patch, but allows the user to control the output mode.</p>
<p>The user can also specify metadata to be included in the hardened script.</p>

<p>- Description of the patch's functionality.</p><p>- Confidence level for the patch.</p>
<p>- Authors of the patch.</p>
<p>- URL for gaining more information about the patch.</p>
<p>- Known limitations of the patch.</p>
<p>- Keywords for the patch.</p>
<p>- <b>spatch</b> options with which to run the patch.</p>
<p>- Additional comments regarding the patch.</p>
<p>- Rule messages to be output in script mode for each match.</p> <p>The metadata can be specified in a configuration file or entered through the commandline in interactive mode. The syntax of the configuration file follows a simple newline-separated &lt;attribute=value&gt; pattern. Use interactive mode to get an automatically generated configuration file.</p>
 <h2>EXAMPLES</h2>
<p>Generate a hardened version of &lt;foo.cocci&gt; using the configuration in &lt;foo.config&gt;:</p>
<p> <br/> ./spgen &lt;foo.cocci&gt; --config &lt;foo.config&gt;</p>
<p>Generate a hardened version of &lt;foo.cocci&gt; using interactive mode through the commandline. The user will be able to save their interactively specified configuration to a file:</p>
<p> <br/> ./spgen &lt;foo.cocci&gt; --interactive</p>
<p>By default, <b>spgen</b> will look for a foo.config file in the same directory and use that as configuration. If not found, it will start in interactive mode:</p>
<p> <br/> ./spgen &lt;foo.cocci&gt;</p>
<p>Output the hardened version to &lt;newfoo.cocci&gt; instead of stdout:</p>
<p> <br/> ./spgen &lt;foo.cocci&gt; -o &lt;newfoo.cocci&gt;</p>
<p>Suppose that &lt;foo.cocci&gt; is the original patch and &lt;newfoo.cocci&gt; is the hardened version of &lt;foo.cocci&gt;. Then what could be achieved with</p>
<p> <br/> spatch --sp-file &lt;foo.cocci&gt; &lt;foo.c&gt;</p>
<p>can now be achieved with</p>
<p> <br/> spatch --sp-file &lt;newfoo.cocci&gt; &lt;foo.c&gt; -D <i>patch</i></p>
<p>Substitute <i>patch</i> with <i>context</i>, <i>org</i>, or <i>report</i> for any of the other modes.</p>
 <h2>OPTIONS</h2>
<p>Here is a summary of the options available on <b>spgen</b>:</p>
 <h2>SYNOPSIS</h2>
<p>spgen &lt;SmPL-patch.cocci&gt; [-c | --config &lt;spgen config&gt;] [-i | --interactive] [--default] [-o &lt;output file&gt;] [--no-output] [-help | --help]</p><dl> 
<dt><b>-help | --help</b></dt> 
<dd>Print the help menu.</dd> 
<dt><b>-c | --config &lt;foo.config&gt;</b></dt> 
<dd>Harden the &lt;SmPL-patch.cocci&gt; using the configuration specified in &lt;foo.config&gt;.</dd> 
<dt><b>-i | --interactive</b></dt> 
<dd>Harden the &lt;SmPL-patch.cocci&gt; using configuration options specified through the commandline.</dd> 
<dt><b>-o &lt;output.cocci&gt;</b></dt> 
<dd>Output the hardened semantic patch to &lt;output.cocci&gt; instead of stdout.</dd> 
<dt><b>--default</b></dt> 
<dd>Harden the &lt;SmPL-patch.cocci&gt; without a configuration, instead using default values. This option mainly exists to see what the generated script would look like, as the default values are not specific to the input script.</dd> 
<dt><b>--no-output</b></dt> 
<dd>Run the program without outputting anything. This option mainly exists to check that the input script and configuration file are parsable.  </dd>
</dl><h2>AUTHOR</h2>
<p><b>spgen</b> and this man page were written by Chi Pham &lt;chidaph@gmail.com&gt;</p>
 <h2>REPORTING BUGS</h2>
<p>Send a mail to &lt;cocci@inria.fr&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright 2015, Chi Pham spgen is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, according to version 2 of the License.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-spatch/">spatch</a></i>(1), <i>pycocci</i>(1), <i><a href="/docs/linux/man/1-diff/">diff</a></i>(1)</p>
