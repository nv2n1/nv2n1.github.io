---

title: "stg-series(1)"
name: "stg-series"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-series/"
description: "stg-series – Print the patch series"
---

<p> stg-series &#8211; Print the patch series </p>
<h2>SYNOPSIS</h2>
<pre><code>
stg series[options][--][&lt;patch - range&gt;]
</code></pre>
<h2>DESCRIPTION</h2>
<p> Show all the patches in the series, or just those in the given range, ordered from top to bottom. </p>
<p> The applied patches are prefixed with a + (except the current patch, which is prefixed with a &gt;), the unapplied patches with a -, and the hidden patches with a !. </p>
<p> Empty patches are prefixed with a <i>0</i>.</p>
<h2>OPTIONS</h2>
<p> -b BRANCH, --branch BRANCH</p>
<dl>
<dd> Use BRANCH instead of the default branch.</dd></dl>
<p> -a, --all</p>
<dl>
<dd> Show all patches, including the hidden ones.</dd></dl>
<p> -A, --applied</p>
<dl>
<dd> Show the applied patches only.</dd></dl>
<p> -U, --unapplied</p>
<dl>
<dd> Show the unapplied patches only.</dd></dl>
<p> -H, --hidden</p>
<dl>
<dd> Show the hidden patches only.</dd></dl>
<p> -m BRANCH, --missing BRANCH</p>
<dl>
<dd> Show patches in BRANCH missing in current.</dd></dl>
<p> -c, --count</p>
<dl>
<dd> Print the number of patches in the series.</dd></dl>
<p> -d, --description</p>
<dl>
<dd> Show a short description for each patch.</dd></dl>
<p> --author</p>
<dl>
<dd> Show the author name for each patch.</dd></dl>
<p> -e, --empty</p>
<dl>
<dd> Before the +, &gt;, -, and ! prefixes, print a column that contains either 0 (for empty patches) or a space (for non-empty patches).</dd></dl>
<p> --showbranch</p>
<dl>
<dd> Append the branch name to the listed patches.</dd></dl>
<p> --noprefix</p>
<dl>
<dd> Do not show the patch status prefix.</dd></dl>
<p> -s, --short</p>
<dl>
<dd> List just the patches around the topmost patch.</dd></dl>
<h2>STGIT</h2>
<p> Part of the StGit suite &#8211; see <code><a href="/docs/linux/man/1-stg/">stg</a></code>(1) </p>
