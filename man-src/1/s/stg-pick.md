---

title: "stg-pick(1)"
name: "stg-pick"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-pick/"
description: "stg-pick – Import a patch from a different branch or a commit object"
---

<p> stg-pick &#8211; Import a patch from a different branch or a commit object </p>
<h2>SYNOPSIS</h2>
<pre><code>
stg pick[options][--]([&lt;patch1&gt;][&lt;patch2&gt;][&lt;patch3&gt;..&lt;patch4&gt;]) | &lt;commit&gt;
</code></pre>
<h2>DESCRIPTION</h2>
<p> Import one or more patches from a different branch or a commit object into the current series. By default, the name of the imported patch is used as the name of the current patch. It can be overridden with the <i>--name</i> option. A commit object can be reverted with the <i>--revert</i> option. The log and author information are those of the commit object.</p>
<h2>OPTIONS</h2>
<p> -n NAME, --name NAME</p>
<dl>
<dd> Use NAME as the patch name.</dd></dl>
<p> -B REF-BRANCH, --ref-branch REF-BRANCH</p>
<dl>
<dd> Pick patches from BRANCH.</dd></dl>
<p> -r, --revert</p>
<dl>
<dd> Revert the given commit object.</dd></dl>
<p> -p COMMITID, --parent COMMITID</p>
<dl>
<dd> Use COMMITID as parent.</dd></dl>
<p> -x, --expose</p>
<dl>
<dd> Append the imported commit id to the patch log.</dd></dl>
<p> --fold</p>
<dl>
<dd> Fold the commit object into the current patch.</dd></dl>
<p> --update</p>
<dl>
<dd> Like fold but only update the current patch files.</dd></dl>
<p> -f FILE, --file FILE</p>
<dl>
<dd> Only fold the given file (can be used multiple times).</dd></dl>
<p> --unapplied</p>
<dl>
<dd> Keep the patch unapplied.</dd></dl>
<h2>STGIT</h2>
<p> Part of the StGit suite &#8211; see <code><a href="/docs/linux/man/1-stg/">stg</a></code>(1) </p>
