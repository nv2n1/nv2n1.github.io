---
title: "gh-release-edit(1)"
name: "gh-release-edit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-release-edit/"
description: "gh-release-edit – Edit a release"
---

<p>gh-release-edit – Edit a release</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh release edit &lt;tag&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--discussion-category</b> <b>&lt;string&gt;</b></dt> 
<dd>Start a discussion in the specified category when publishing a draft  </dd> 
<dt><b>--draft</b></dt> 
<dd>Save the release as a draft instead of publishing it  </dd> 
<dt><b>--latest</b></dt> 
<dd>Explicitly mark the release as &quot;Latest&quot;  </dd> 
<dt><b>-n</b>, <b>--notes</b> <b>&lt;string&gt;</b></dt> 
<dd>Release notes  </dd> 
<dt><b>-F</b>, <b>--notes-file</b> <b>&lt;file&gt;</b></dt> 
<dd>Read release notes from file (use &quot;-&quot; to read from standard input)  </dd> 
<dt><b>--prerelease</b></dt> 
<dd>Mark the release as a prerelease  </dd> 
<dt><b>--tag</b> <b>&lt;string&gt;</b></dt> 
<dd>The name of the tag  </dd> 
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
<pre>Publish a release that was previously a draft
$ gh release edit v1.0 --draft=false
Update the release notes from the content of a file
$ gh release edit v1.0 --notes-file /path/to/release_notes.md
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-release(1)</b></p>
