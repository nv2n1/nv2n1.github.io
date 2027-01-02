---
title: "phoc-outputs-states(1)"
name: "phoc-outputs-states"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phoc-outputs-states/"
description: "phoc-outputs-states – Inspect phoc's saved outputs states"
---

<p>phoc-outputs-states - Inspect phoc's saved outputs states</p> <h2>SYNOPSIS</h2>
<pre><code>phoc-outputs-states [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>phoc-outputs-states</b> is a tool to list the saved outputs states known to <b>phoc</b>. These states are updated by phoc whenever the output configuration changes and applied when <b>phoc</b> detects that specific set of outputs.</p>
<p>Note that output configuration in <b>phoc.ini</b> always takes precedence over saved outputs states.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit</dd> 
<dt><b><b>-d</b>, <b>--db FILENAME</b></b></dt> 
<dd>Path to the saved outputs states database file. If omitted phoc's built in default will be used</dd> 
<dt><b><b>-r</b>, <b>--raw</b></b></dt> 
<dd>Use raw output, useful when processing the output in scripts</dd> 
<dt><b><b>--list</b></b></dt> 
<dd>List the identifiers of the outputs states in the database. The returned identifiers are based on <b>wlroots</b> output descriptions</dd> 
<dt><b><b>-show=IDENTIFIER</b></b></dt> 
<dd>Show the saved output state details for the given identifier</dd>
</dl><h2>EXAMPLES</h2>
<p>Get current list of identifiers:</p> 
<pre>$ phoc-outputs-states --list
Identifiers
-----------
…
'(null) (null) (DSI-1)'
…
</pre>
<p>Get the details for the identifier <b>(null) (null) (DSI-1)</b>:</p> 
<pre>$ phoc-outputs-states --show '(null) (null) (DSI-1)'
(null) (null) (DSI-1)
---------------------
  Enabled: yes
     Mode: 1080x2340@60000000.00
    Scale: 2.500000
Transform: normal
</pre>
<h2>See also</h2>
<p><b>phoc(1)</b></p>
