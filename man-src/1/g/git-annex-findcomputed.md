---
title: "git-annex-findcomputed(1)"
name: "git-annex-findcomputed"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-findcomputed/"
description: "git-annex-findcomputed – lists computed files"
---

<p>git-annex-findcomputed – lists computed files</p> <h2>SYNOPSIS</h2>
<pre><code>git annex findcomputed [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Outputs a list of files in the specified path that can be computed by enabled compute special remotes. With no path, lists files in the current directory and its subdirectories.</p>
<p>Along with the name of each computed file, this displays the input that was provided to git-annex-addcomputed(1).</p>
<p>For example:</p>
<p># git-annex findcomputed foo.jpeg (imageconvert) -- convert file.raw file.jpeg passes=10 bar.gz (compressor) -- compress bar --level=9</p> <h2>OPTIONS</h2>
<dl> 
<dt>matching options</dt> 
 
 
<dd>The git-annex-matching-options(1) can be used to specify files to list.</dd> 
<dt><b>--branch=ref</b></dt> 
<dd>List computed files in the specified branch or treeish.</dd> 
<dt><b>--inputs</b></dt> 
<dd>Display each computed file followed by the input that is used to produce it. The current location of the input file in the work tree is displayed, but if the input file is not in the work tree, the key is displayed instead.</dd> 
 
<dd>For example:</dd> 
 
<dd>foo.jpeg file.raw bar.gz bar</dd> 
 
<dd>When multiple input files are needed to compute a file, outputs multiple lines for that file:</dd> 
 
<dd>foo bar foo baz</dd> 
<dt><b>--format=value</b></dt> 
<dd>Use custom output formatting.</dd> 
 
<dd>This option works the same as in git-annex-find(1), with these additional variables available for use in it: &quot;${remote}&quot;, &quot;${computation}&quot;</dd> 
 
<dd>The default output format is the same as <b>--format='${file} (${remote}) -- ${computation}\n'</b>, except when outputting to a terminal, control characters will be escaped.</dd> 
 
<dd>When <b>--inputs</b> is used, there are additional variables &quot;${inputfile}&quot; which is the input filename, &quot;${inputkey}&quot; which is the input key, and &quot;${input}&quot; which is either the filename or the key. The default output format for <b>--inputs</b> is the same as <b>--format='${file} ${input}\n'</b> To separate the pair of files by nulls instead, use eg --format='${file}\000${input}\n'</dd> 
<dt><b>--json</b></dt> 
<dd>Output the list of files in JSON format.</dd> 
 
<dd>This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-addcomputed(1)</p>
<p>git-annex-recompute(1)</p>
<p>git-annex-findcomputed(1)</p>
<p>git-annex-find(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
