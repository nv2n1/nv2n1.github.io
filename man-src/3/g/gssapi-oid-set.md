---
title: "GSSAPI::OID::Set(3)"
name: "gssapi-oid-set"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gssapi-oid-set/"
description: "GSSAPI::OID::Set – methods for handling sets of GSSAPI OIDs, and some constant OID sets."
---

<p>GSSAPI::OID::Set – methods for handling sets of GSSAPI OIDs, and some constant OID sets.</p> <h2>SYNOPSIS</h2>
<pre><code>  use GSSAPI;
  $oidset = GSSAPI::OID::Set-&gt;new;
  $status = $oidset-&gt;insert($oid);
  $status = $oidset-&gt;contains($oid, $isthere);
  if ($status &amp;&amp; $isthere) {
    # blah blah blah
  }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;GSSAPI::OID::Set&quot; objects are simple sets of GSSAPI:OIDs (duh).</p> <h2>BUGS</h2>
<p>There's no way to list the OIDs in a set; you can only check to see if a particular one is present. This is really a bug in the C API, so any fix would be implementation specific.</p> <h2>AUTHOR</h2>
<p>Philip Guenther &lt;pguen@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) <b><a href="/docs/linux/man/3-gssapi/">GSSAPI</a></b>(3p) <b>GSSAPI::OID</b>(3p) RFC2743</p>
