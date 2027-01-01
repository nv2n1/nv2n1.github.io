---
title: "git-annex-findkeys(1)"
name: "git-annex-findkeys"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-findkeys/"
description: "git-annex-findkeys – lists available keys"
---

<p>git-annex-findkeys – lists available keys</p> <h2>SYNOPSIS</h2>
<pre><code>git annex findkeys</code></pre><h2>DESCRIPTION</h2>
<p>Outputs a list of keys known to git-annex.</p> <h2>OPTIONS</h2>
<dl> 
<dt>matching options</dt> 
 
 
<dd>The git-annex-matching-options(1) can be used to specify which keys to list.</dd> 
 
<dd>By default, the findkeys command only lists keys whose content is currently present. Specifying any of the matching options will override this default behavior and match on all keys that git-annex knows about.</dd> 
 
<dd>To list all keys, present or not, specify <b>--anything</b>.</dd> 
 
<dd>To list keys whose content is not present, specify <b>--not --in=here</b></dd> 
<dt><b>--print0</b></dt> 
<dd>Output keys terminated with nulls, for use with <b>xargs -0</b></dd> 
<dt><b>--format=value</b></dt> 
<dd>Use custom output formatting.</dd> 
 
<dd>The value is a format string, in which '${var}' is expanded to the value of a variable. To right-justify a variable with whitespace, use '${var;width}' ; to left-justify a variable, use '${var;-width}'; to escape unusual characters (including control characters) in a variable, use '${escaped_var}'</dd> 
 
<dd>These variables are available for use in formats: key, backend, bytesize, humansize, keyname, hashdirlower, hashdirmixed, mtime (for the mtime field of a WORM key).</dd> 
 
<dd>Also, '\n' is a newline, '\000' is a NULL, etc.</dd> 
 
<dd>The default output format is the same as <b>--format='${escapedkey}\n'</b> except when outputting to a terminal, control characters will be escaped.</dd> 
<dt><b>--json</b></dt> 
<dd>Output the list of keys in JSON format.</dd> 
 
<dd>This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-find(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
