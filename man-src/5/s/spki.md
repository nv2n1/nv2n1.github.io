---
title: "SPKI(5)"
name: "spki"
section: "5"
letter: "s"
url: "/docs/linux/man/5-spki/"
description: "SPKI – Simple Public Key Infrastructure formats"
---

<p>SPKI – Simple Public Key Infrastructure formats</p> <h2>DESCRIPTION</h2>
<p>The IETF Simple Public Key Infrastructure Working Group has defined a format for storing, transmitting and manipulating certificates to support security in a wide range of Internet applications which will require the use of public key certificates.</p>
<p>For the definition of the SPKI format, please refer to <b>[SPKI]</b>.</p>
<p>The format of SPKI objects is a simplified form of S-expression. An S-expression is a list enclosed in matching &quot;(&quot; and &quot;)&quot;, similar to the recursive list data structure in of the LISP and Scheme programming languages.</p> <h2>Canonical S-expression</h2>
<p>A canonical S-expression is a unique representation of an S-expression which may contain arbitrary binary byte strings. For transport over a 7-bit channel, it may be base64 (see <b>[RFC2045]</b>) encoded.</p> <h2>Advanced S-expression</h2>
<p>The advanced S-expression format is a complexer form of an S-expression which is not necessarily unique. It is more suited for human reading than the canonical S-expression format.</p> <h2>EXAMPLE</h2>
<p>Examples SPKI certificates can be found in <b>[SPKI]</b>.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;URL:http://www.clark.net/pub/cme/html/spki.html&gt;</dt> 
<dd>Home-page of the IETF SPKI working group.</dd> 
<dt>&lt;URL:http://theory.lcs.mit.edu/~rivest/sexp.html&gt;</dt> 
<dd>Home-page of the S-expression technology.</dd>
</dl>
<p>Carl M. Ellison, <i>SPKI Requirements</i>, Internet draft,</p>
<pre>&lt;URL:http://www.ietf.org/internet-drafts/internet-drafts/draft-ietf-spki-cert-req-02.txt&gt;,</pre>
<p>24 October 1998.</p>
<p><b>[SPKI]</b> Carl M. Ellison, Bill Frantz, Butler Lampson, Ron Rivest, Brian M. Thomas and Tatu Ylonen, <i>Simple Public Key Certificate</i>, Internet draft (expired),</p>
<pre>&lt;URL:http://www.ietf.org/internet-drafts/internet-drafts/draft-ietf-spki-cert-structure-05.txt&gt;,</pre><p>13 March 1998.</p><p>Carl M. Ellison, Bill Frantz, Butler Lampson, Ron Rivest, Brian M. Thomas and Tatu Ylonen, <i>SPKI Certificate Theory</i>, Internet draft,</p>
<pre>&lt;URL:http://www.ietf.org/internet-drafts/internet-drafts/draft-ietf-spki-cert-theory-04.txt&gt;,</pre><p>17 November 1998.</p><p>Carl M. Ellison, Bill Frantz, Butler Lampson, Ron Rivest, Brian M. Thomas and Tatu Ylonen, <i>SPKI Examples</i>, Internet draft (expired),</p>
<pre>&lt;URL:http://www.ietf.org/internet-drafts/draft-ietf-spki-cert-examples-01.txt&gt;,</pre><p>10 March 1998.</p><p><b>[RFC2045]</b> N. Freed and N. Borenstein, <i>Multipurpose Internet Mail Extensions (MIME) Part One:</i> <i>Format of Internet Message Bodies</i>, 2 December 1996.</p> <h2>AUTHOR</h2>
<p>This man-page was written by J.H.M. Dassen (Ray) &lt;jdassen@wi.LeidenUniv.nl&gt;.</p> <h2>SEE ALSO</h2>
<p><b>lsh_keygen</b>(1)</p>
