---
title: "settle-sync(1)"
name: "settle-sync"
section: "1"
letter: "s"
url: "/docs/linux/man/1-settle-sync/"
description: "settle sync – sync the database"
---

<p>settle sync – sync the database</p> <h2>SYNOPSIS</h2>
<pre><code>settle {sync|-S} [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>sync the database</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--project</b> &lt;PROJECT&gt;</dt> 
<dd>helper option to <b>--create</b> and <b>--move</b>; specify working project</dd> 
<dt><b>-c</b>, <b>--create</b> &lt;TITLE&gt;</dt> 
<dd>create a new Zettel</dd> 
<dt><b>-u</b>, <b>--update</b> &lt;PATH&gt;</dt> 
<dd>update a note's metadata, given its path</dd> 
<dt><b>-g</b>, <b>--generate</b></dt> 
<dd>(re)generate the database</dd> 
<dt><b>-m</b>, <b>--move</b> &lt;REGEX&gt;</dt> 
<dd>move the matching Zettel to a project; requires <b>--project</b></dd> 
<dt><b>-n</b>, <b>--rename</b> &lt;TITLE&gt; &lt;TITLE&gt;</dt> 
<dd>rename a note, preserving project and updating backlinks</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd>
</dl>
