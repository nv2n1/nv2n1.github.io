---
title: "git-pw-series-list(1)"
name: "git-pw-series-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-series-list/"
description: "git-pw-series-list – List series."
---

<p>git-pw-series-list – List series.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw series list [OPTIONS] [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>List series.</p>
<p> <br/> List series on the Patchwork instance.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--submitter</b> SUBMITTER</dt> 
<dd>Show only series by these submitters. Should be an email, name or ID.</dd> 
<dt><b>--before</b> BEFORE</dt> 
<dd>Show only items before a given date in ISO 8601 format</dd> 
<dt><b>--since</b> SINCE</dt> 
<dd>Show only items since a given date in ISO 8601 format</dd> 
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
