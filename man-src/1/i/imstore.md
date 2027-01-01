---
title: "imstore(1)"
name: "imstore"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imstore/"
description: "imstore – store mail/news message to a folder"
---

<p>imstore – store mail/news message to a folder</p> <h2>SYNOPSIS</h2>
<pre><code>imstore [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imstore</i> command get mail/new message from the standard input into a folder. The new message being incorporated is assigned the next highest number in the folder.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-d, --dst=FOLDER</i></dt> 
<dd>Set target folder. Default value is &quot;+inbox&quot;.</dd> 
<dt><i>-v, --verbose={on,off}</i></dt> 
<dd>Print verbose messages when running.</dd> 
<dt><i>--debug=DEBUG_OPTION</i></dt> 
<dd>Print debug messages when running.</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message and exit.</dd> 
<dt><i>--version</i></dt> 
<dd>Output version information and exit.</dd>
</dl>
