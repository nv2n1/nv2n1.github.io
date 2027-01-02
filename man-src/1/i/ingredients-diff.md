---
title: "ingredients-diff(1)"
name: "ingredients-diff"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ingredients-diff/"
description: "ingredients-diff – Compare two versions of a crate"
---

<p>ingredients-diff – Compare two versions of a crate</p> <h2>SYNOPSIS</h2>
<pre><code>ingredients diff [--format] [--severity] [--old-file] [--new-file] [--include-prereleases] [--include-yanked] [-L|--diff-size-limit] [-h|--help] &lt;NAME&gt; &lt;OLD_VERSION&gt; [NEW_VERSION]</code></pre><h2>DESCRIPTION</h2>
<p>Compare two versions of a crate</p>
<p>By default, the crate archives are downloaded from crates.io. To override this behaviour, pass `--old_file &lt;PATH&gt;` and `--new-file &lt;PATH&gt;` to use locally downloaded files instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b> <i>&lt;FORMAT&gt;</i> [default: plain]</dt> 
<dd>Output format <p>[<i>possible values: </i>plain, verbose, json]</p> </dd> 
<dt><b>--severity</b> <i>&lt;SEVERITY&gt;</i> [default: info]</dt> 
<dd>Minimum severity <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>fatal: Fatal problems that prevent further processing</li> <li>error: Probable errors that require manual investigation</li> <li>warning: Potential issues that might or might not be harmless</li> <li>info: Additional information provided for some situations</li> <li>debug: Information only useful for debugging purposes</li>
</ul> <dl> 
<dt><b>--old-file</b> <i>&lt;OLD_FILE&gt;</i></dt> 
<dd>Path to local crate archive for old crate version</dd> 
<dt><b>--new-file</b> <i>&lt;NEW_FILE&gt;</i></dt> 
<dd>Path to local crate archive for new crate version</dd> 
<dt><b>--include-prereleases</b></dt> 
<dd>Include pre-releases when querying registry for available versions</dd> 
<dt><b>--include-yanked</b></dt> 
<dd>Include yanked versions when querying registry for available versions</dd> 
<dt><b>-L</b>, <b>--diff-size-limit</b> <i>&lt;DIFF_SIZE_LIMIT&gt;</i></dt> 
<dd>Override default file size limit (in bytes) for diff generation <p>Pass &quot;0&quot; to set no file size limit (not recommended). The default value is 1 MiB (1024 * 1024).</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>&lt;<i>NAME</i>&gt;</dt> 
<dd>Name of the crate</dd> 
<dt>&lt;<i>OLD_VERSION</i>&gt;</dt> 
<dd>Old version of the crate <p>Accepts strings that can be parsed as `semver::Version` or `semver::VersionReq`. Version requirements are used to query crates.io for the latest available version that matches the requirement.</p> </dd> 
<dt>[<i>NEW_VERSION</i>]</dt> 
<dd>New version of the crate <p>Accepts strings that can be parsed as `semver::Version` or `semver::VersionReq`. Version requirements are used to query crates.io for the latest available version that matches the requirement.</p> <p>If omitted, the registry is queried for the latest available version.</p> </dd>
</dl>
