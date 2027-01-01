---
title: "git-annex-rekey(1)"
name: "git-annex-rekey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-rekey/"
description: "git-annex-rekey – change keys used for files"
---

<p>git-annex-rekey – change keys used for files</p> <h2>SYNOPSIS</h2>
<pre><code>git annex rekey [file key ...]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command is similar to migrate, but you specify both the file, and the new key to use for it.</p>
<p>Multiple pairs of file and key can be given in a single command line.</p>
<p>Note that, unlike <b>git-annex migrate</b>, this does not copy over metadata, urls, and other such information from the old to the new key</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
 
 
<dd>Allow rekeying of even files whose content is not currently available. Use with caution.</dd> 
<dt><b>--batch</b></dt> 
<dd>Enables batch mode, in which lines are read from stdin. Each line should contain the file, and the new key to use for that file, separated by a single space.</dd> 
<dt><b>-z</b></dt> 
<dd>Makes the <b>--batch</b> input be delimited by nulls instead of the usual newlines.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-migrate(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
