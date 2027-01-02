---
title: "oai_browser(1)"
name: "oai_browser"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oai_browser/"
description: "oai_browser – Command line OAI repository browser"
---

<p>oai_browser – Command line OAI repository browser</p> <h2>DESCRIPTION</h2>
<p>The oai_browser utility provides a command-line tool to browse an OAI-compliant repository.</p> <h2>SYNOPSIS</h2>
<pre><code>oai_browser.pl [options] arguments</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>baseURL</i></dt> 
<dd>Specify baseURL to connect to.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this page.</dd> 
<dt><b>--silent</b></dt> 
<dd>Don't display data harvested from the repository - only shows a record count.</dd> 
<dt><b>--trace</b></dt> 
<dd>Turn on trace debugging.</dd> 
<dt><b>--tracesax</b></dt> 
<dd>Turn on trace debugging of SAX calls.</dd> 
<dt><b>--skip-identify</b></dt> 
<dd>Don't perform an initial Identify to check the repository's baseURL.</dd>
</dl>
