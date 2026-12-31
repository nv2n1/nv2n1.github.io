---

title: "stg-sync(1)"
name: "stg-sync"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-sync/"
description: "stg-sync – Synchronize patches with a branch or a series"
---

<p>stg-sync – Synchronize patches with a branch or a series</p> <h2>SYNOPSIS</h2>
<pre><code>stg sync &lt;--ref-branch=BRANCH|--series=SERIES&gt; [&lt;patch&gt;...|--all]</code></pre><h2>DESCRIPTION</h2>
<p>For each of the specified patches, perform a three-way merge with the same patch in the specified branch or series. The command can be used for keeping patches on several branches in sync. Note that the operation may fail for some patches because of conflicts. The patches in the series must apply cleanly.</p> <h2>OPTIONS</h2>
<p>-a, --all</p>
<p>Synchronize all applied patches</p>
<p>-B &lt;branch&gt;, --ref-branch=&lt;branch&gt;</p>
<p>Synchronize patches with &lt;branch&gt;</p>
<p>-S &lt;series&gt;, --series=&lt;series&gt;</p>
<p>Synchronize patches with &lt;series&gt;</p>
<p>--committer-date-is-author-date</p>
<p>Instead of using the current time as the committer date, use the author date of the commit as the committer date.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
