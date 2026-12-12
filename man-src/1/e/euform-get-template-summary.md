---

title: "euform-get-template-summary(1)"
name: "euform-get-template-summary"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euform-get-template-summary/"
description: "euform-get-template-summary – Summarize a template"
---

<p> euform-get-template-summary &#8211; Summarize a template</p>
<h2>SYNOPSIS</h2>
<p> euform-get-template-summary [--template-file FILE] [--template-url URL]</p>
<dl>
<dt>[--show-empty-fields] [-U URL]</dt>
<dd> [--region USER [at] REGION] [-I KEY_ID] [-S KEY] [--security-token TOKEN] [--debug] [--debugger] [--version] [-h] [STACK]</dd></dl>
<h2>DESCRIPTION</h2>
<p> Summarize a template</p>
<h3>positional arguments:</h3>
<dl>
<dt>STACK</dt>
<dd> name or ID of the stack (names cannot be used for deleted stacks)</dd></dl>
<h3>optional arguments:</h3>
<dl>
<dt><code>--template-file</code> FILE</dt>
<dd> file location containing JSON template</dd>
<dt><code>--template-url</code> URL</dt>
<dd> S3 URL for JSON template</dd>
<dt><code>--show-empty-fields</code></dt>
<dd> show empty values as &quot;(nil)&quot;</dd>
<dt><code>-U</code> URL, <code>--url</code> URL</dt>
<dd> deployment templating service endpoint URL</dd>
<dt><code>--region</code> USER [at] REGION</dt>
<dd> region and/or user names to search when looking up config file data</dd>
<dt> <code>-I</code> KEY_ID, <code>--access-key-id</code> KEY_ID</dt>
<dt> <code>-S</code> KEY, <code>--secret-key</code> KEY</dt>
<dt> <code>--security-token</code> TOKEN</dt>
<dt><code>--debug</code></dt>
<dd>show debugging output</dd>
<dt><code>--debugger</code></dt>
<dd> launch interactive debugger on error</dd>
<dt><code>--version</code></dt>
<dd> show the program&#8217;s version and exit</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> show this help message and exit </dd>
</dl>
