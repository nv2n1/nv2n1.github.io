---
title: "prr(1)"
name: "prr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prr/"
description: "prr – Mailing list style code reviews for GitHub"
---

<p>prr – Mailing list style code reviews for GitHub</p> <h2>SYNOPSIS</h2>
<pre><code>prr [--config] [-h|--help] [-V|--version] &lt;subcommands&gt;</code></pre><h2>DESCRIPTION</h2>
<p>prr is a tool that brings mailing list style code reviews to Github PRs. This means offline reviews and inline comments, more or less.</p>
<p>To that end, prr introduces a new workflow for reviewing PRs: <br/> 1. Download the PR into a &quot;review file&quot; on your filesystem <br/> 2. Mark up the review file using your favorite text editor <br/> 3. Submit the review at your convenience</p>
<p>For full documentation, please visit https://doc.dxuuu.xyz/prr/.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--config</b> <i>&lt;CONFIG&gt;</i></dt> 
<dd>Path to config file</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt>prr-get(1)</dt> 
<dd>Get a pull request and begin a review</dd> 
<dt>prr-edit(1)</dt> 
<dd>Open an existing review in $EDITOR</dd> 
<dt>prr-submit(1)</dt> 
<dd>Submit a review</dd> 
<dt>prr-apply(1)</dt> 
<dd>Apply a pull request to the working directory</dd> 
<dt>prr-status(1)</dt> 
<dd>Print a status summary of all known reviews</dd> 
<dt>prr-remove(1)</dt> 
<dd>Remove a review</dd>
</dl> <h2>VERSION</h2>
<p>v0.21.0</p> <h2>AUTHORS</h2>
<p>Daniel Xu &lt;dxu@apache.org&gt;</p>
