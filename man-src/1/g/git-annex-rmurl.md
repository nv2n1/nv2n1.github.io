---
title: "git-annex-rmurl(1)"
name: "git-annex-rmurl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-rmurl/"
description: "git-annex-rmurl – record file is not available at url"
---

<p>git-annex-rmurl – record file is not available at url</p> <h2>SYNOPSIS</h2>
<pre><code>git annex rmurl [file url ..]</code></pre><h2>DESCRIPTION</h2>
<p>Record that the file is no longer available at the url.</p>
<p>Removing the last web url will make git-annex no longer treat content as being present in the web special remote. If some other special remote claims the url, unregistering the url will not update presence information for it, because the content may still be present on the remote.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--batch</b></dt> 
 
 
<dd>Enables batch mode, in which lines are read from stdin. Each line should contain the file, and the url to remove from that file, separated by a single space.</dd> 
<dt><b>-z</b></dt> 
<dd>Makes the <b>--batch</b> input be delimited by nulls instead of the usual newlines.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-addurl(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
