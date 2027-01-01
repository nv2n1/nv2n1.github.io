---
title: "git-annex-matchexpression(1)"
name: "git-annex-matchexpression"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-matchexpression/"
description: "git-annex-matchexpression – checks if an expression matches"
---

<p>git-annex-matchexpression – checks if an expression matches</p> <h2>SYNOPSIS</h2>
<pre><code>git annex matchexpression expression [data]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command is given a preferred content expression, and some data, and checks if the expression matches the data. It exits 0 if it matches, and 1 if not. If not enough data was provided, it displays an error and exits with special code 42.</p>
<p>For example, this will exit 0:</p>
<p> <br/> git annex matchexpression &quot;include=*.png and largerthan=1mb&quot; --file=foo.png --size=10mb</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--file=</b></dt> 
 
 
<dd>Provide the filename to match against. Note that the file does not have to actually exist on disk.</dd> 
<dt><b>--size=</b></dt> 
<dd>Tell what the size of the file is. The size can be specified with any commonly used units, for example, &quot;0.5 gb&quot; or &quot;100 KiloBytes&quot;.</dd> 
<dt><b>--key=</b></dt> 
<dd>Tell what key is being matched against. This is needed for matching expressions like &quot;copies=N&quot; and &quot;metadata=tag=foo&quot; and &quot;present&quot;, which all need to look up the information on file for a key.</dd> 
 
<dd>Many keys have a known size, and so --size is not needed when specifying such a key.</dd> 
<dt><b>--largefiles</b></dt> 
<dd>Parse the expression as an annex.largefiles expression, rather than a preferred content expression.</dd> 
<dt><b>--mimetype=</b></dt> 
<dd>Tell what the mime type of the file is. Only needed when using --largefiles with a mimetype= expression.</dd> 
<dt><b>--mimeencoding=</b></dt> 
<dd>Tell what the mime encoding of the file is. Only needed when using --largefiles with a mimeencoding= expression.</dd> 
<dt><b>--explain</b></dt> 
<dd>Display explanation of what parts of the preferred content expression match, and which parts don't match.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-preferred-content(1)</p>
<p>git-annex-matching-expression(1)</p>
<p>git-annex-sim(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
