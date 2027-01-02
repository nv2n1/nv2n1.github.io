---
title: "julius-generate(1)"
name: "julius-generate"
section: "1"
letter: "j"
url: "/docs/linux/man/1-julius-generate/"
description: "julius-generate – random sentence generator for Julius"
---

<p>julius-generate – random sentence generator for Julius</p>
 <h2>SYNOPSIS</h2>
<pre><code>julius-generate [options] &lt;prefix&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>julius-generate</b> randomly generates sentences which are acceptable by the given grammar. It can be used to check coverage of a grammar in a human basis, by looking up if it may generate non-acceptable sentences.</p>
 <h2>USAGE</h2>
<p>Run <b>julius-generate</b> from the same directory where you have the .dfa and the .dict file from where you want it to read the grammar, and pass it their prefix. If you don't have those files, you can generate them with mkdfa.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-n &lt;amount&gt;</b></dt> 
<dd>Changes the amount of sentences which will be generated (the default is 10).</dd> 
<dt><b>-t</b></dt> 
<dd>Outputs terminal (category) names instead of words. This needs a .term file, in addition to the .dfa and the .dict files.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. If you use this, only one sentence will be generated, but <b>julius-generate</b> will print the different choices it had for each word.</dd> 
<dt><b>-s &lt;string&gt;</b></dt> 
<dd>Changes the used short-pause model to the indicated one.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>julius-generate -n 1 foo</dt> 
<dd>This reads files &quot;foo.dfa&quot; and &quot;foo.dict&quot; and prints one random sentence which would be acceptable according to them.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mkdfa</b></p>
 <h2>AUTHORS</h2>
<p><b>julius-generate</b> was written by the Julius team &lt;julius-info@lists.sourceforge.jp&gt;, and this manual page by Siegfried-A. Gevatter &lt;rainct@ubuntu.com&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Same as <i>Julius</i>.</p>
