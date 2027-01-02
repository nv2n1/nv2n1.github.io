---
title: "errhdr(1)"
name: "errhdr"
section: "1"
letter: "e"
url: "/docs/linux/man/1-errhdr/"
description: "errhdr – produce a C header file from a set of messages"
---

<p>errhdr – produce a C header file from a set of messages</p> <h2>SYNOPSIS</h2>
<pre><code>errhdr [-2] [-s] msgfile [hdrfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>errhdr</b> reads a file describing error codes and corresponding messages and produces a C header file, either on standard output or in <i>hdrfile</i>.</p>
<p>The input file has a simple text-based format; one file (errmsg/valid.msg in the source tree) starts</p>

<pre>MODULE valid
$$ SEQ_INST, 1
$^   ExtNotAllowed, 1
# This is a comment
A Bioseq &quot;extension&quot; is used for special classes of Bioseq. This class of
Bioseq should not have one but it does. This is probably a software error.
$^   ExtBadOrMissing, 2
This class of Bioseq requires an &quot;extension&quot; but it is missing or of the
wrong type. This is probably a software error.</pre>
<p>(Detailed descriptions are optional, and no &quot;end&quot; lines of any sort are necessary.)</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-2</b></dt> 
<dd>Code, subcode tuples</dd> 
<dt><b>-s</b></dt> 
<dd>Short subcode defines</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p>
