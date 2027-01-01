---
title: "git-annex-unregisterurl(1)"
name: "git-annex-unregisterurl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-unregisterurl/"
description: "git-annex-unregisterurl – unregisters an url for a key"
---

<p>git-annex-unregisterurl – unregisters an url for a key</p> <h2>SYNOPSIS</h2>
<pre><code>git annex unregisterurl [key url]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command can be used to unregister urls when keys can no longer be downloaded from them.</p>
<p>Normally the key is a git-annex formatted key. However, if the key cannot be parsed as a key, and is a valid url, an URL key is constructed from the url.</p>
<p>Unregistering a key's last web url will make git-annex no longer treat content as being present in the web special remote. If some other special remote claims the url, unregistering the url will not update presence information for it, because the content may still be present on the remote.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--remote=name|uuid</b></dt> 
 
 
<dd>Indicate that the url is expected to be claimed by the specified remote. If some other remote claims the url instead, unregistering it will fail.</dd> 
 
<dd>Note that <b>--remote=web</b> will prevent any other remote from claiming the url.</dd> 
<dt><b>--batch</b></dt> 
<dd>In batch input mode, lines are read from stdin, and each line should contain a key and url, separated by a single space.</dd> 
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
<p>git-annex-reregisterurl(1)</p>
<p>git-annex-rmurl(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
