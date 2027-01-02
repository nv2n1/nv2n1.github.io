---
title: "git-pw-bundle-list(1)"
name: "git-pw-bundle-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-bundle-list/"
description: "git-pw-bundle-list – List bundles."
---

<p>git-pw-bundle-list – List bundles.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw bundle list [OPTIONS] [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>List bundles.</p>
<p> <br/> List bundles on the Patchwork instance.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--owner</b> OWNER</dt> 
<dd>Show only bundles with these owners. Should be an email, name or ID. Private bundles of other users will not be shown.</dd> 
<dt><b>--sort</b> FIELD</dt> 
<dd>Sort output on given field.</dd> 
<dt><b>--page</b> PAGE</dt> 
<dd>Page to retrieve items from. This is influenced by the size of LIMIT.</dd> 
<dt><b>--limit</b> LIMIT</dt> 
<dd>Maximum number of items to show.</dd> 
<dt><b>-c,</b> --column COLUMN</dt> 
<dd>Columns to be included in output.</dd> 
<dt><b>-f,</b> --format [simple|table|csv|yaml]</dt> 
<dd>Output format. Defaults to the value of 'git config pw.format' else 'table'.</dd>
</dl>
