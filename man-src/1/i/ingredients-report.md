---
title: "ingredients-report(1)"
name: "ingredients-report"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ingredients-report/"
description: "ingredients-report – Compare a crate against the contents of the upstream version control system"
---

<p>ingredients-report – Compare a crate against the contents of the upstream version control system</p> <h2>SYNOPSIS</h2>
<pre><code>ingredients report [--format] [--severity] [-f|--file] [-u|--with-repository] [-p|--with-path-in-vcs] [-r|--with-vcs-ref] [-L|--diff-size-limit] [-h|--help] &lt;NAME&gt; &lt;VERSION&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Compare a crate against the contents of the upstream version control system</p>
<p>By default, the crate archive is downloaded from crates.io. To override this behaviour, pass `--file &lt;PATH&gt;` to use a locally downloaded file instead.</p>
<p>For crates that don't set `package.repository` in their metadata, a URL can be provided with the `--with-repository &lt;URL&gt;` argument.</p>
<p>For crates that have been published with old versions of cargo that did not yet include complete `.cargo_vcs_info.json` files, the &quot;path in VCS&quot; (the relative path where the crate can be found in the repository) can be provided with the `--with-path-in-vcs &lt;PATH&gt;` argument, and the VCS ref can be provided with the `--with-vcs-ref &lt;REF&gt;` argument.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b> <i>&lt;FORMAT&gt;</i> [default: plain]</dt> 
<dd>Output format <p>[<i>possible values: </i>plain, verbose, json]</p> </dd> 
<dt><b>--severity</b> <i>&lt;SEVERITY&gt;</i> [default: info]</dt> 
<dd>Minimum severity <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>fatal: Fatal problems that prevent further processing</li> <li>error: Probable errors that require manual investigation</li> <li>warning: Potential issues that might or might not be harmless</li> <li>info: Additional information provided for some situations</li> <li>debug: Information only useful for debugging purposes</li>
</ul> <dl> 
<dt><b>-f</b>, <b>--file</b> <i>&lt;FILE&gt;</i></dt> 
<dd>Path to local crate archive to use instead of downloading from crates.io</dd> 
<dt><b>-u</b>, <b>--with-repository</b> <i>&lt;WITH_REPOSITORY&gt;</i></dt> 
<dd>Provide repository URL if package.repository is missing or wrong</dd> 
<dt><b>-p</b>, <b>--with-path-in-vcs</b> <i>&lt;WITH_PATH_IN_VCS&gt;</i></dt> 
<dd>Provide &quot;path in VCS&quot; if `.cargo_vcs_info.json` is missing or incomplete</dd> 
<dt><b>-r</b>, <b>--with-vcs-ref</b> <i>&lt;WITH_VCS_REF&gt;</i></dt> 
<dd>Provide VCS ref if `.cargo_vcs_info.json` is missing or incomplete</dd> 
<dt><b>-L</b>, <b>--diff-size-limit</b> <i>&lt;DIFF_SIZE_LIMIT&gt;</i></dt> 
<dd>Override default file size limit (in bytes) for diff generation <p>Pass &quot;0&quot; to set no file size limit (not recommended). The default value is 1 MiB (1024 * 1024).</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>&lt;<i>NAME</i>&gt;</dt> 
<dd>Name of the crate</dd> 
<dt>&lt;<i>VERSION</i>&gt;</dt> 
<dd>Version of the crate</dd>
</dl>
