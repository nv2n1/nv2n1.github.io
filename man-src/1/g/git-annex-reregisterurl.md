---
title: "git-annex-reregisterurl(1)"
name: "git-annex-reregisterurl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-reregisterurl/"
description: "git-annex-reregisterurl – updates url registration information"
---

<p>git-annex-reregisterurl – updates url registration information</p> <h2>SYNOPSIS</h2>
<pre><code>git annex reregisterurl [key]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command updates information about the urls that are registered for a key.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--move-from=name|uuid</b></dt> 
 
 
<dd>For each key, update any urls that are currently claimed by the specified remote to be instead used by the web special remote.</dd> 
 
<dd>This could be used eg, when a special remote was needed to provide authorization to get an url, but the url has now become publically available and so the web special remote can be used.</dd> 
 
<dd>Note that, like <b>git-annex unregisterurl</b>, using this option unregisters an url from a special remote, but it does not mark the content as not present in that special remote. However, like <b>git-annex registerurl</b>, this option does mark content as being present in the web special remote.</dd> 
<dt><b>--batch</b></dt> 
<dd>In batch input mode, lines are read from stdin, and each line should contain a key.</dd> 
<dt><b>-z</b></dt> 
<dd>When in batch mode, the input is delimited by nulls instead of the usual newlines.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-registerurl(1)</p>
<p>git-annex-unregisterurl(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
