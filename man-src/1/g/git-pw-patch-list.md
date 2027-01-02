---
title: "git-pw-patch-list(1)"
name: "git-pw-patch-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-patch-list/"
description: "git-pw-patch-list – List patches."
---

<p>git-pw-patch-list – List patches.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw patch list [OPTIONS] [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>List patches.</p>
<p> <br/> List patches on the Patchwork instance.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--state</b> STATE</dt> 
<dd>Show only patches matching these states. Should be slugified representations of states. The available states are instance dependant.</dd> 
<dt><b>--submitter</b> SUBMITTER</dt> 
<dd>Show only patches by these submitters. Should be an email, name or ID.</dd> 
<dt><b>--delegate</b> DELEGATE</dt> 
<dd>Show only patches with these delegates. Should be an email or username.</dd> 
<dt><b>--hash</b> HASH</dt> 
<dd>Show only patches with these hashes.</dd> 
<dt><b>--archived</b></dt> 
<dd>Include patches that are archived.</dd> 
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
