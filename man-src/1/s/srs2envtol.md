---
title: "srs2envtol(1)"
name: "srs2envtol"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srs2envtol/"
description: "srs2envtol – Translate a SRS encoded email address back"
---

<p>srs2envtol - Translate a SRS encoded email address back</p> <h2>SYNOPSIS</h2>
<pre><code>srs2envtol srsemail</code></pre><h2>DESCRIPTION</h2>
<p>Reverses <i>srsemail</i> back to there normal email address. It does the opposite of <b>envfrom2srs</b>.</p>
<p><b>Warning:</b></p> <p>Use only if absolutely necessary. It is <i>very</i> inefficient and a security risk.</p><h2>OPTIONS</h2>
<p>The program uses <i>/etc/mail/pysrs.cfg</i>, if available:</p> 
<pre>[srs]
secret = 'shhhh!'
maxage = 8
hashlength = 8
separator = '='
</pre>
<h2>SEE ALSO</h2>
<p><b>envfrom2srs</b>(1)</p>
<p>Datum: 2014-03-17</p>
