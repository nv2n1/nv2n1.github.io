---
title: "gh-release-create(1)"
name: "gh-release-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-release-create/"
description: "gh-release-create – Create a new release"
---

<p>gh-release-create – Create a new release</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh release create [&lt;tag&gt;] [&lt;files&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new GitHub Release for a repository.</p>

<p>A list of asset files may be given to upload to the new release. To define a display label for an asset, append text starting with <b>#</b> after the file name.</p>

<p>If a matching git tag does not yet exist, one will automatically get created from the latest state of the default branch. Use <b>--target</b> to point to a different branch or commit for the automatic tag creation. Use <b>--verify-tag</b> to abort the release if the tag doesn't already exist. To fetch the new tag locally after the release, do <b>git fetch --tags origin</b>.</p>

<p>To create a release from an annotated git tag, first create one locally with git, push the tag to GitHub, then run this command. Use <b>--notes-from-tag</b> to automatically generate the release notes from the annotated git tag.</p>

<p>When using automatically generated release notes, a release title will also be automatically generated unless a title was explicitly passed. Additional release notes can be prepended to automatically generated notes by using the <b>--notes</b> flag.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--discussion-category</b> <b>&lt;string&gt;</b></dt> 
<dd>Start a discussion in the specified category  </dd> 
<dt><b>-d</b>, <b>--draft</b></dt> 
<dd>Save the release as a draft instead of publishing it  </dd> 
<dt><b>--generate-notes</b></dt> 
<dd>Automatically generate title and notes for the release  </dd> 
<dt><b>--latest</b></dt> 
<dd>Mark this release as &quot;Latest&quot; (default [automatic based on date and version])  </dd> 
<dt><b>-n</b>, <b>--notes</b> <b>&lt;string&gt;</b></dt> 
<dd>Release notes  </dd> 
<dt><b>-F</b>, <b>--notes-file</b> <b>&lt;file&gt;</b></dt> 
<dd>Read release notes from file (use &quot;-&quot; to read from standard input)  </dd> 
<dt><b>--notes-from-tag</b></dt> 
<dd>Automatically generate notes from annotated tag  </dd> 
<dt><b>--notes-start-tag</b> <b>&lt;string&gt;</b></dt> 
<dd>Tag to use as the starting point for generating release notes  </dd> 
<dt><b>-p</b>, <b>--prerelease</b></dt> 
<dd>Mark the release as a prerelease  </dd> 
<dt><b>--target</b> <b>&lt;branch&gt;</b></dt> 
<dd>Target branch or full commit SHA (default [main branch])  </dd> 
<dt><b>-t</b>, <b>--title</b> <b>&lt;string&gt;</b></dt> 
<dd>Release title  </dd> 
<dt><b>--verify-tag</b></dt> 
<dd>Abort in case the git tag doesn't already exist in the remote repository   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Interactively create a release
$ gh release create
Interactively create a release from specific tag
$ gh release create v1.2.3
Non-interactively create a release
$ gh release create v1.2.3 --notes &quot;bugfix release&quot;
Use automatically generated release notes
$ gh release create v1.2.3 --generate-notes
Use release notes from a file
$ gh release create v1.2.3 -F changelog.md
Upload all tarballs in a directory as release assets
$ gh release create v1.2.3 ./dist/*.tgz
Upload a release asset with a display label
$ gh release create v1.2.3 '/path/to/asset.zip#My display label'
Create a release and start a discussion
$ gh release create v1.2.3 --discussion-category &quot;General&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-release(1)</b></p>
