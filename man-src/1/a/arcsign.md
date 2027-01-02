---
title: "arcsign(1)"
name: "arcsign"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcsign/"
description: "arcsign – Script for ARC signing messages on stdin"
---

<p>arcsign – Script for ARC signing messages on stdin</p> <h2>VERSION</h2>
<p>0.9.2</p>
 <h2>DESCRIPTION</h2>
<p>arcsign is a filter that reads an RFC822 message on standard input, and writes the same message on standard output with a ARC-Signature lines prepended.</p>
 <h2>USAGE</h2>
<p>The signing options are specified on the command line:</p>
<p>arcsign selector domain privatekeyfile srv_id</p>
<p>Note: arcsign will only use authentication results header fields with an authserv-id that matches srv_id as the input fields for the ARC chain.</p>
 <h2>AUTHORS</h2>
<p>This version of <b>arcsign</b> was written by Brandon Long &lt;blong@google.com&gt; and is derived from <b>dkimsign</b>, written by Greg Hewgill &lt;greg@hewgill.com&gt;.</p>
<p>This man-page was created by Scott Kitterman &lt;scott@kitterman.com&gt; and is licensed under the same terms as dkimpy.</p>
