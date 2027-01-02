---
title: "envfrom2srs(1)"
name: "envfrom2srs"
section: "1"
letter: "e"
url: "/docs/linux/man/1-envfrom2srs/"
description: "envfrom2srs – rewrites the envelope sender address in view of remailing it"
---

<p>envfrom2srs - rewrites the envelope sender address in view of remailing it</p> <h2>SYNOPSIS</h2>
<pre><code>envfrom2srs [fwdomain] email</code></pre><h2>DESCRIPTION</h2>
<p>Rewrite the <i>email</i> with an SRS encoded version. <i>fwdomain</i> is used as forward domain.</p>
<p><b>Warning:</b></p> <p>Use only if absolutely necessary. It is <i>very</i> inefficient and a security risk.</p><h2>Config File</h2>
<p>The program uses <i>/etc/mail/pysrs.cfg</i>, if available:</p> 
<pre>[srs]
secret = 'shhhh!'
maxage = 8
hashlength = 8
fwdomain =  'mydomain.com'
separator = '='
</pre>
<h2>SEE ALSO</h2>
<p><b>srs2envtol</b>(1)</p>
<p>Datum: 2014-03-17</p>
