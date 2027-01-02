---
title: "dkimsign(1)"
name: "dkimsign"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dkimsign/"
description: "dkimsign – Script for DKIM signing messages on stdin"
---

<p>dkimsign – Script for DKIM signing messages on stdin</p> <h2>VERSION</h2>
<p>0.7.0</p>
 <h2>DESCRIPTION</h2>
<p>dkimsign is a filter that reads an RFC822 message on standard input, and writes the same message on standard output with a DKIM-Signature line prepended.</p>
 <h2>USAGE</h2>
<p>usage: dkimsign.py [-h] [--hcanon {simple,relaxed}] <br/> [--bcanon {simple,relaxed}] <br/> [--signalg {rsa-sha256,ed25519-sha256,rsa-sha1}] <br/> [--identity IDENTITY] <br/> selector domain privatekeyfile</p>
<p>mandatory positional arguments: <br/> selector <br/> domain <br/> privatekeyfile</p>
<p>optional arguments: <br/> -h, --help show this help message and exit <br/> --hcanon {simple,relaxed} <br/> Header canonicalization algorithm: default=relaxed <br/> --bcanon {simple,relaxed} <br/> Body canonicalization algorithm: default=simple <br/> --signalg {rsa-sha256,ed25519-sha256,rsa-sha1} <br/> Signature algorithm: default=rsa-sha256 <br/> --identity IDENTITY Optional value for i= tag.</p>
 <h2>AUTHORS</h2>
<p>The original version of <b>dkimsign</b> was written by Greg Hewgill &lt;greg@hewgill.com&gt;. It has been substantially rewritten by Scott Kitterman &lt;scott@kitterman.com&gt;.</p>
<p>This man-page was created by Scott Kitterman &lt;scott@kitterman.com&gt; and is licensed under the same terms as dkimpy.</p>
