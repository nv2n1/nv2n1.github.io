---

title: "stg-series(1)"
name: "stg-series"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-series/"
description: "stg-series – Display the patch series"
---

<p>stg-series – Display the patch series</p> <h2>SYNOPSIS</h2>
<pre><code>stg series [OPTIONS] [-A] [-U] [-H]
stg series [OPTIONS] --all
stg series [OPTIONS] --short
stg series [OPTIONS] [patch]...</code></pre><h2>DESCRIPTION</h2>
<p>Show all the patches in the series, or just those in the given range, ordered from bottom to top.</p>
<p>The topmost applied patch is prefixed with <i>&gt;</i>. All other applied patches are prefixed with <i>+</i>. Unapplied patches are prefixed with <i>-</i> and hidden patches with <i>!</i>.</p>
<p>The --reverse option may be used to reverse the order in which patches are displayed. The reversed order is more stack-like, with the base of the stack appearing at the bottom of of the display.</p>
<p>Empty patches are prefixed with a <i>*</i> when the --empty option is used.</p> <h2>OPTIONS</h2>
<p>-b &lt;branch&gt;, --branch=&lt;branch&gt;</p>
<p>Use &lt;branch&gt; instead of current branch</p>
<p>-a, --all</p>
<p>Select all patches, including hidden patches</p>
<p>-s[=&lt;n&gt;], --short[=&lt;n&gt;]</p>
<p>Select &lt;n&gt; patches around the topmost patch only</p>
<p>-A, --applied</p>
<p>Select the applied patches only</p>
<p>-U, --unapplied</p>
<p>Select the unapplied patches only</p>
<p>-H, --hidden</p>
<p>Select the hidden patches only</p>
<p>-m &lt;branch&gt;, --missing=&lt;branch&gt;</p>
<p>Select patches in &lt;branch&gt; not present in current branch</p>
<p>--author</p>
<p>Display author name for each patch</p>
<p>-c, --count</p>
<p>Display the number of selected patches and exit</p>
<p>-i[=&lt;length&gt;], --commit-id[=&lt;length&gt;]</p>
<p>Display the commit id for each patch.</p><p>The optional length indicates how many prefix characters of the commit id to display. The default is &quot;full&quot;, which displays the full commit id, but may alternatively be specified as a positive integer greater than or equal to 4.</p> <p>-d, --description</p>
<p>Display short description for each patch</p>
<p>-e, --empty</p>
<p>Before the <i>+</i>, <i>&gt;</i>, <i>-</i>, and <i>!</i> prefixes, print a column that contains either <i>0</i> (for empty patches) or a space (for non-empty patches).</p>
<p>-P, --no-prefix</p>
<p>Do not display the patch status prefix</p>
<p>-I, --indices</p>
<p>Display absolute patch indicies</p>
<p>-O, --offsets</p>
<p>Display relative offsets from topmost patch or from the stack base if no patches are applied.</p>
<p>-r, --reverse</p>
<p>Display patches in reverse order.</p><p>This causes the stack to be displayed &quot;right-side up&quot;. By default, patches are printed in order from bottom to top; i.e. the first patch in the stack is printed first and the last patch is printed last. Thus with the default ordering, the stack is displayed upside down. Reversing the order flips the stack such that the bottom of the stack is spatially at the top of the display, which may be more intuitive.</p> <p>--showbranch</p>
<p>Display the branch name with the listed patches</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
