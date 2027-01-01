---
title: "git-annex-fromkey(1)"
name: "git-annex-fromkey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-fromkey/"
description: "git-annex-fromkey – adds a file using a specific key"
---

<p>git-annex-fromkey – adds a file using a specific key</p> <h2>SYNOPSIS</h2>
<pre><code>git annex fromkey [key file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command can be used to manually set up a file in the git repository to link to a specified key.</p>
<p>Multiple pairs of file and key can be given in a single command line.</p>
<p>If no key and file pair are specified on the command line, batch input is used, the same as if the --batch option were specified.</p>
<p>Normally the key is a git-annex formatted key. However, to make it easier to use this to add urls, if the key cannot be parsed as a key, and is a valid url, an URL key is constructed from the url. Note that this does not register the url as a location of the key; use git-annex-registerurl(1) to do that.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
 
 
<dd>Allow making a file link to a key whose content is not in the local repository. The key may not be known to git-annex at all.</dd> 
<dt><b>--batch</b></dt> 
<dd>In batch input mode, lines are read from stdin, and each line should contain a key and filename, separated by a single space.</dd> 
<dt><b>-z</b></dt> 
<dd>When in batch mode, the input is delimited by nulls instead of the usual newlines.</dd> 
 
<dd>(Note that for this to be used, you have to explicitly enable batch mode with <b>--batch</b>)</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
