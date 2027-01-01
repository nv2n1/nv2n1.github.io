---
title: "git-annex-addcomputed(1)"
name: "git-annex-addcomputed"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-addcomputed/"
description: "git-annex-addcomputed – adds computed files to the repository"
---

<p>git-annex-addcomputed – adds computed files to the repository</p> <h2>SYNOPSIS</h2>
<pre><code>git annex addcomputed --to=remote -- ...</code></pre><h2>DESCRIPTION</h2>
<p>Adds files to the annex that are computed from input files in the repository, using a compute special remote.</p>
<p>Once a file has been added to a compute remote, commands like <b>git-annex get</b> will use it to compute the content of the file.</p>
<p>The syntax of this command after the <b>--</b> is up to the program that the compute special remote is set up to run to perform the comuptation.</p>
<p>To see the program's usage, you can run:</p>
<p>git-annex addcomputed --to=foo</p>
<p>Generally you will provide an input file (or files), and often also an output filename, and additional parameters to control the computation.</p>
<p>There can be more than one input file that are combined to compute an output file. And multiple output files can be computed at the same time.</p>
<p>Some examples of how this might look:</p>
<p>git-annex addcomputed --to=x -- convert file.raw file.jpeg passes=10 git-annex addcomputed --to=y -- compress foo --level=9 git-annex addcomputed --to=z -- clip foo 2:01-3:00 combine with bar to baz</p>
<p>Note that parameters that were passed to <b>git-annex initremote</b> when setting up the compute special remote will be appended to the end of the parameters provided to <b>git-annex addcomputed</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--to=remote</b></dt> 
 
 
<dd>Specify which remote will compute the files.</dd> 
 
<dd>This must be a compute remote. For example, one can be initialized with:</dd> 
 
<dd>git-annex initremote photoconv type=compute \ program=git-annex-compute-photoconv</dd> 
 
<dd>For details about compute remotes, and a list of some of the programs that are available, see &lt;https://git-annex.branchable.com/special_remotes/compute/&gt;</dd> 
<dt><b>--fast</b></dt> 
<dd>Adds computed files to the repository, without doing any work yet to compute their content.</dd> 
 
<dd>This implies <b>--unreproducible</b>, because even if the compute remote produces reproducible output, it's not available.</dd> 
<dt><b>--unreproducible</b>, <b>-u</b></dt> 
<dd>Indicate that the computation is not expected to be fully reproducible. It can vary, in ways that produce files that equivilant enough to be interchangeable, but are not necessarily identical.</dd> 
 
<dd>This is the default unless the compute remote indicates that it produces reproducible output.</dd> 
<dt><b>--reproducible</b>, <b>-r</b></dt> 
<dd>Indicate that the computation is expected to be fully reproducible.</dd> 
 
<dd>This is the default when the compute remote indicates that it produces reproducible output (except when using <b>--fast</b>).</dd> 
 
<dd>If a computation turns out not to be fully reproducible, then getting a computed file from the compute remote will later fail with a checksum verification error. One thing that can be done then is to use <b>git-annex recompute --original --unreproducible</b>.</dd> 
<dt><b>--backend</b></dt> 
<dd>Specifies which key-value backend to use.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-recompute(1)</p>
<p>git-annex-findcomputed(1)</p>
<p>git-annex-initremote(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
