---
title: "git-annex-examinekey(1)"
name: "git-annex-examinekey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-examinekey/"
description: "git-annex-examinekey – prints information from a key"
---

<p>git-annex-examinekey – prints information from a key</p> <h2>SYNOPSIS</h2>
<pre><code>git annex examinekey [key ...]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command is given a key, and prints information that can be determined purely by looking at the key.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--format=value</b></dt> 
 
 
<dd>Use custom output formatting.</dd> 
 
<dd>The value is a format string, in which '${var}' is expanded to the value of a variable. To right-justify a variable with whitespace, use '${var;width}' ; to left-justify a variable, use '${var;-width}'; to escape unusual characters (including control characters) in a variable, use '${escaped_var}'</dd> 
 
<dd>To generate a path from the top of the repository to the git-annex object for a key, use ${objectpath}. To generate the value of a git-annex pointer file for a key, use ${objectpointer}.</dd> 
 
<dd>These variables are also available for use in formats: ${key}, ${backend}, ${bytesize}, ${humansize}, ${keyname}, ${hashdirlower}, ${hashdirmixed}, ${mtime} (for the mtime field of a WORM key), ${file} (when a filename is provided to examinekey).</dd> 
 
<dd>Also, '\n' is a newline, '\000' is a NULL, etc.</dd> 
 
<dd>The default output format is the same as <b>--format='${escapedkey}\n'</b> except when outputting to a terminal, control characters will be escaped.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt><b>--migrate-to-backend=backend</b></dt> 
<dd>Attempt to migrate the input key to the new backend specified. If successful, outputs information about the migrated key. Otherwise, outputs information about the input key.</dd> 
 
<dd>This only does fast migrations; it will not re-hash the content of a key or similar expensive operation.</dd> 
 
<dd>One way to use it is to add an extension to a key.</dd> 
 
<dd>git-annex examinekey SHA256--xxx --migrate-to-backend=SHA256E --filename=foo.tar.gz</dd> 
 
<dd>Or to remove the extension from a key:</dd> 
 
<dd>git-annex examinekey SHA256E--xxx.tar.gz --migrate-to-backend=SHA256</dd> 
<dt><b>--filename=name</b></dt> 
<dd>The name of a file associated with the key, eg a work tree file. It does not need to exist. This is needed when using <b>--migrate-to-backend</b> to add an extension to the key.</dd> 
<dt><b>--batch</b></dt> 
<dd>Enable batch mode, in which a line containing a key is read from stdin, the information about it is output to stdout, and repeat.</dd> 
 
<dd>In order to also provide the name of a file associated with the key, the line can be in the format &quot;$key $file&quot;</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
