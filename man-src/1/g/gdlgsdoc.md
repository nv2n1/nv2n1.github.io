---
title: "gdlgsdoc(1)"
name: "gdlgsdoc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdlgsdoc/"
description: "gdlgsdoc – produce .gsdoc files from .eomodel files"
---

<p><b>gdlgsdoc</b> - produce <i>.gsdoc</i> files from <i>.eomodel</i> files</p> <h2>SYNOPSIS</h2>
<pre><code>gdlgsdoc [--verbose=level] [--project=|--projectName=name] [--documentationDirectory=dir] [--define-variable=value] --template=filename FILES...</code></pre><h2>DESCRIPTION</h2>
<p><b>gdlgsdoc</b> generates <i>.gsdoc</i> files from input <i>.eomodel</i> files. The number of the generated files corresponds to the number of the input files. This tool does not generate HTML, use <b><a href="/docs/linux/man/1-autogsdoc/">autogsdoc</a></b>(1) for that.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--verbose=<i>level</i></b></dt> 
<dd>Sets the verbosity level for debugging messages. The default is <i>0</i> (no additional messages); <i>1</i> sets standard debugging output while <i>3</i> sets maximum verbosity. <i>2</i> has the same effect as <i>1</i>, any number above <i>3</i> has the effect of <i>3</i>.  </dd> 
<dt><b>--project=<i>name</i></b></dt> 
<dd>Sets the project name.  </dd> 
<dt><b>--projectName=<i>name</i></b></dt> 
<dd>This is an alias for <b>--project</b>.  </dd> 
<dt><b>--documentationDirectory=<i>dir</i></b></dt> 
<dd>Sets the directory for saving the <i>.gsdoc</i> file(s) relative to the directory of the input <i>.eomodel</i> file(s). The default is the same directory.  </dd> 
<dt><b>--define-<i>variable</i>=<i>value</i></b></dt> 
<dd>Defines a user <i>variable</i> to a specific <i>value</i>. This option can be used multiple times. Variable placeholders are set in the template file and are substituted with the corresponding value at generation time. If verbosity level is set to 3, the variable(s)/value(s) are printed to the standard output.  </dd> 
<dt><b>--template=<i>filename</i></b></dt> 
<dd>Uses <i>filename</i> as template for the generated <i>.gsdoc</i> file(s). Note that this is a mandatory option, failing to specify it means that no <i>.gsdoc</i> file will be created.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autogsdoc/">autogsdoc</a></b>(1), <b><a href="/docs/linux/man/7-gnustep/">GNUstep</a></b>(7)</p> <h2>AUTHORS</h2>
<p><b>gdlgsdoc</b> was written by Manuel Guesdon.</p>
<p>This manual page was written by Yavor Doganov &lt;yavor@gnu.org&gt; for the Debian project but it may be used by others.</p> <h2>COPYING</h2>
<p>© 2024 Debian GNUstep maintainers</p>
<p>This manual page is distributed under the same license as the <b>gdlgsdoc</b> program.</p>
