---
title: "prr-get(1)"
name: "prr-get"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prr-get/"
description: "prr-get – Get a pull request and begin a review"
---

<p>prr-get – Get a pull request and begin a review</p> <h2>SYNOPSIS</h2>
<pre><code>prr get [-f|--force] [--open] [-h|--help] &lt;PR&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Get a pull request and begin a review</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Ignore unsubmitted review checks</dd> 
<dt><b>--open</b></dt> 
<dd>Open review file in $EDITOR after download</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>&lt;<i>PR</i>&gt;</dt> 
<dd>Pull request to review (eg. `danobi/prr/24`)</dd>
</dl>
