---

title: "stg-fold(1)"
name: "stg-fold"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-fold/"
description: "stg-fold – Fold diff file into the current patch"
---

<p>stg-fold – Fold diff file into the current patch</p> <h2>SYNOPSIS</h2>
<pre><code>stg fold [OPTIONS] [file]</code></pre><h2>DESCRIPTION</h2>
<p>Fold diff file into the current patch. The given GNU diff file (or standard input) is applied onto the current patch.</p>
<p>With the <i>--threeway</i> option, the diff is applied onto the bottom of the current patch and a three-way merge is performed with the current top. With the <i>--base</i> option, the diff is applied onto the specified base and a three-way merge is performed with the current top.</p> <h2>OPTIONS</h2>
<p>-t, --threeway</p>
<p>Perform a three-way merge with the current patch</p>
<p>-b &lt;committish&gt;, --base=&lt;committish&gt;</p>
<p>Use &lt;committish&gt; instead of HEAD when applying the patch</p>
<p>-p &lt;n&gt;, --strip=&lt;n&gt;</p>
<p>Remove &lt;n&gt; leading components from diff paths (default 1)</p>
<p>-C &lt;n&gt;</p>
<p>Ensure &lt;n&gt; lines of matching context for each change</p>
<p>--reject</p>
<p>Leave rejected hunks in &quot;.rej&quot; files</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
