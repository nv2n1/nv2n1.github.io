---
title: "git-annex-registerurl(1)"
name: "git-annex-registerurl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-registerurl/"
description: "git-annex-registerurl – registers an url for a key"
---

<p>git-annex-registerurl – registers an url for a key</p> <h2>SYNOPSIS</h2>
<pre><code>git annex registerurl [key url]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command can be used to register urls where a key can be downloaded from.</p>
<p>No verification is performed of the url's contents.</p>
<p>Normally the key is a git-annex formatted key. However, to make it easier to use this to add urls, if the key cannot be parsed as a key, and is a valid url, an URL key is constructed from the url.</p>
<p>Registering an url also makes git-annex treat the key as present in the special remote that claims it. (Usually the web special remote.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--remote=name|uuid</b></dt> 
 
 
<dd>Indicate that the url is expected to be claimed by the specified remote. If some other remote claims the url instead, registering it will fail.</dd> 
 
<dd>Note that <b>--remote=web</b> will prevent any other remote from claiming the url.</dd> 
<dt><b>--batch</b></dt> 
<dd>In batch input mode, lines are read from stdin, and each line should contain a key and url, separated by a single space.</dd> 
 
<dd>For backwards compatability with old git-annex before this option was added, when no key and url pair are specified on the command line, batch input is used, the same as if the --batch option were specified. It is however recommended to use --batch.</dd> 
<dt><b>-z</b></dt> 
<dd>When in batch mode, the input is delimited by nulls instead of the usual newlines.</dd> 
 
<dd>(Note that for this to be used, you have to explicitly enable batch mode with <b>--batch</b>)</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-addurl(1)</p>
<p>git-annex-unregisterurl(1)</p>
<p>git-annex-reregisterurl(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
