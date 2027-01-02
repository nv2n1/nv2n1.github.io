---
title: "dgit-maint-bpo(7)"
name: "dgit-maint-bpo"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dgit-maint-bpo/"
description: "dgit – tips for maintaining official Debian backports"
---

<p>dgit – tips for maintaining official Debian backports</p> <h2>INTRODUCTION</h2>
<p>This document describes elements of a workflow for using <b>dgit</b> to maintain an official Debian backport. We do not assume that whoever uploads the package to Debian unstable is using <b>dgit</b>.</p> <h2>GENERAL TIPS</h2>
<p>The first time a package is backported for any particular Debian release, you will have to pass the --new option to dgit.</p> <h2>TERMINOLOGY</h2>
<p>Let the <i>master</i> branch contain the packaging history uploaded to Debian unstable, and the <i>bookworm-bpo</i> branch be where you prepare your uploads to the <b>bookworm-backports</b> suite.</p>
<p>A <b>merging</b> backports workflow means that each time an upload migrates to Debian testing and you want to prepare an upload to <b>bookworm-backports</b>, you do something like this:</p>

<pre>    % git checkout bookworm-bpo
    % git merge master
    % dch --bpo
    % # any other changes needed for backporting
    % git commit -a
    % # try a build
</pre>
<p>A <b>rebasing</b> backports workflow means that you throw away the history of the <i>bookworm-bpo</i> branch each time a new version migrates to Debian testing, something equivalent to this:</p>

<pre>    % git checkout -B bookworm-bpo master
    % dch --bpo
    % # any other changes needed for backporting
    % git commit -a
    % # try a build
</pre>
<p>If you use a merging backports workflow, your changelog contains entries for each previous upload to <b>bookworm-backports</b>; in a rebasing workflow, it contains only the latest.</p> <h2>CHOOSING BETWEEN THE TWO WORKFLOWS</h2>
<p>If backporting involves making no (additional) changes to the upstream source, whether you use a merging or rebasing backports workflow is a matter of personal preference. There are good arguments in favour of both workflows fitting the semantics of the <b>*-backports</b> suites.</p>
<p>One thing that can break the tie is that if you want to upload with <b>git-debpush</b>, then, at present, you must use a merging workflow. Though, note that your first upload to backports must always be done with <b>dgit</b>, because it is not a source-only upload.</p>
<p>If you have to make changes to the upstream source to make the package work on machines running Debian stable, it is advisable to choose a rebasing workflow. This ensures that dgit can automatically update the debian/patches directory without any manual intervention.</p> <h2>TIPS FOR A MERGING WORKFLOW</h2> <h3>Use dgit's branches</h3>
<p>If you do not yourself upload the package to Debian unstable, it is usually easiest to use dgit's branches, and ignore the configured Vcs-Git repository.</p>
<p>You would use</p>

<pre>    % dgit clone foo bookworm
</pre>
<p>for a new backport of package 'foo' to <b>bookworm-backports</b>, and then</p>

<pre>    % dgit fetch bookworm
    % git merge dgit/dgit/bookworm
</pre>
<p>when new versions migrate to Debian testing.</p>
<p>If you follow this suggestion then there is nothing pushed to salsa, so you will always need to use <b>dgit</b> to upload, not <b>git-debpush</b>.</p> <h2>TIPS FOR A REBASING WORKFLOW</h2> <h3>Use dgit's branches</h3>
<p>If you do not yourself upload the package to Debian unstable, it is usually easiest to use dgit's branches, and ignore the configured Vcs-Git repository. For each new version from Debian testing, you would</p>

<pre>    % dgit fetch bookworm
    % git checkout -B bookworm-bpo dgit/dgit/bookworm
    % # use git-cherry-pick(1) to (re)apply any needed backporting fixes
</pre> <h3>Overwriting</h3>
<p><b>dgit push</b> tries hard to prevent you from accidentally overwriting uploads that it thinks aren't represented in the git history you are trying to upload. This is mainly to prevent accidentally overwriting NMUs.</p>
<p>With a rebasing backports workflow, dgit will think that every upload of a new version from Debian testing might be accidentally overwriting uploads. You will need to explicitly indicate the upload to <b>bookworm-backports</b> you wish to overwrite.</p>
<p>Suppose that the last upload to <b>bookworm-backports</b> was versioned <i>1.2.2-1~bpo10+1</i> and you have now prepared <i>1.2.3-1~bpo10+1</i> for upload. When you <b>dgit push</b>, you will need to pass <i>--trust-changelog=1.2.2-1~bpo10+1</i>.</p>
<p>Alternatively, you can perform the pseudomerge that <i>--trust-changelog</i> would have done yourself:</p>

<pre>    % dgit fetch bookworm-backports
    % git merge -s ours dgit/dgit/bookworm-backports
    % dgit push-source
</pre> <h2>SEE ALSO</h2>
<p><b>dgit</b>(1), <b>dgit</b>(7), https://backports.debian.org/</p> <h2>AUTHOR</h2>
<p>The original author of this manpage is Sean Whitton &lt;spwhitton@spwhitton.name&gt;. It is now maintained by others.</p>
