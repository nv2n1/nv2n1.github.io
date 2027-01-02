---
title: "scriv-github-release(1)"
name: "scriv-github-release"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scriv-github-release/"
description: "scriv-github-release – Create GitHub releases from the changelog."
---

<p>scriv-github-release – Create GitHub releases from the changelog.</p> <h2>SYNOPSIS</h2>
<pre><code>scriv github-release [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Create GitHub releases from the changelog.</p>
<p>Only the most recent changelog entry is used, unless --all is provided.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--all</b></dt> 
<dd>Use all of the changelog entries.</dd> 
<dt><b>--check-links</b></dt> 
<dd>Check that links are valid (EXPERIMENTAL).</dd> 
<dt><b>--draft</b></dt> 
<dd>Publish a draft release.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Don't post to GitHub, just show what would be done.</dd> 
<dt><b>--fail-if-warn</b></dt> 
<dd>Fail if a conversion generates warnings.</dd> 
<dt><b>--repo</b> TEXT</dt> 
<dd>The GitHub repo (owner/reponame) to create the release in.</dd> 
<dt><b>-v,</b> --verbosity LVL</dt> 
<dd>Either CRITICAL, ERROR, WARNING, INFO or DEBUG</dd> 
<dt><b>--config</b> FILE</dt> 
<dd>Use a custom config file.</dd>
</dl>
