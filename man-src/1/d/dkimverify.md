---
title: "dkimverify(1)"
name: "dkimverify"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dkimverify/"
description: "dkimverify – Script for DKIM verifying messages on stdin"
---

<p>dkimverify – Script for DKIM verifying messages on stdin</p> <h2>VERSION</h2>
<p>1.1.0</p>
 <h2>DESCRIPTION</h2>
<p>dkimverify reads an RFC822 message on standard input, and returns with exit code 0 if the signature verifies successfully. Otherwise, it returns with exit code 1.</p>
 <h2>USAGE</h2>
<p>usage: dkimverify.py [-h] [--index N] &lt;message</p>
<p>optional arguments: <br/> -h, --help show this help message and exit <br/> --index N Index of DKIM signature header to verify: default=0</p>
 <h2>AUTHORS</h2>
<p>This version of <b>dkimverify</b> was written by Greg Hewgill &lt;greg@hewgill.com&gt;.</p>
<p>This man-page was created by Scott Kitterman &lt;scott@kitterman.com&gt; and is licensed under the same terms as dkimpy.</p>
