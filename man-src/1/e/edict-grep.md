---
title: "edict-grep(1)"
name: "edict-grep"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edict-grep/"
description: "edict-grep – search EDICT files with specific queries"
---

<p>edict-grep – search EDICT files with specific queries</p> <h2>SYNOPSIS</h2>
<pre><code>edict-grep [options] &lt;query&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>edict-grep</b> command is used to search the EDICT file(s) for specific queries based on various options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Match only common entries.</dd> 
<dt><b>-w</b></dt> 
<dd>Word match; each English query must match whole words only.</dd> 
<dt><b>-e</b></dt> 
<dd>Exact match; each query must match an entire EDICT field.</dd> 
<dt><b>-s</b></dt> 
<dd>Make English queries case-sensitive (default is insensitive).</dd> 
<dt><b>-f</b> <b>EDICT_FILE</b></dt> 
<dd>Path to EDICT file (default: /usr/share/edict/edict). This program assumes EDICT is in the original EUC-JP encoding.</dd> 
<dt><b>-c</b></dt> 
<dd>Current terminal character encoding (default: UTF-8).</dd> 
<dt><b>-h</b></dt> 
<dd>Show this message.</dd>
</dl> <h2>EXAMPLES</h2>
<p>If you use multiple queries, it is like an AND search. For example:</p>
<p><b>$ edict-grep cold war</b></p><p>will match all entries mentioning both 'cold' and 'war'. To search for an exact sentence, use shell escaping:</p><p><b>$ edict-grep 'cold war'</b></p><p>(and consider -e).</p><h2>NOTES</h2>
<p>Be sure to put the queries only AFTER all options!</p> <h2>AUTHOR</h2>
<p>Written by Ludovic Drolez &lt;ldrolez@debian.org&gt;</p>
