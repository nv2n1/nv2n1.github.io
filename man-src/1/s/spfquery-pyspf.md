---
title: "spfquery.pyspf(1)"
name: "spfquery-pyspf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spfquery-pyspf/"
description: "spfquery.pyspf – pure-Python spfquery script"
---

<p>spfquery.pyspf – pure-Python spfquery script</p> <h2>VERSION</h2>
<p>2.0.9</p>
 <h2>DESCRIPTION</h2>
<p>The spfquery script is a Python reimplementination of Wayne Schlitt's spfquery command line tool.</p>
 <h2>USAGE</h2>
<p>The spfquery script is called with a number of possible options. Options can either use standard '-' prefix or be PERL style long options, '--'. Supported options are:</p>
<p> <br/> &quot;--file&quot; or &quot;-file&quot; {filename}: Read the query (or queries) from the designated <br/> file. If {filename} is '0', then query inputs are read from STDIN.</p>
<p> <br/> &quot;--ip&quot; or &quot;-ip&quot; {address}: Client IP address to use for SPF check.</p>

<p> <br/> &quot;--sender&quot; or &quot;-sender&quot; {Mail From address}: Envelope sender from which mail was <br/> received.</p>
<p> <br/> &quot;--helo&quot; or &quot;-helo&quot; {client hostname}: HELO/EHLO name used by SMTP client.</p>
<p> <br/> &quot;--local&quot; or &quot;-local&quot; {local policy SPF string}: Additional SPF mechanisms to be <br/> checked on the basis of local policy. Note that local policy matches are <br/> not strictly SPF results. Local policy processing is not defined in RFC <br/> 4408. Result may vary among SPF implementations.</p>
<p> <br/> &quot;--rcpt-to&quot; or &quot;rcpt-to&quot; {rcpt-to address - if available}: Receipt to address is <br/> not used for actual SPF processing, but if available it can be useful for <br/> logging, spf-received header construction, and providing useful rejection <br/> messages when messages are rejected due to SPF.</p>
<p> <br/> &quot;--default-explanation&quot; or &quot;-default-explanation&quot; {explanation string}: Default <br/> Fail explanation string to be used.</p>
<p> <br/> &quot;--sanitize&quot; or &quot;-sanitize&quot; and &quot;--debug&quot; or &quot;-debug&quot;: These options are no-op <br/> in the Python implementation, but are valid inputs to provide compatibliity <br/> with input files developed to work with the original PERL and C spfquery <br/> implementations.</p>
 <h2>EXAMPLE</h2><p> spfquery --sender scott@example.com --ip 192.0.2.0 [other options ...]</p>
 <h2>SEE ALSO</h2>
<p>RFC 7208, &lt;http://www.openspf.org&gt;</p>
 <h2>AUTHORS</h2>
<p>This version of <b>spfquery</b> was written by Stuart Gathman &lt;stuart@bmsi.com&gt;.</p>
<p>This man-page was created by Scott Kitterman &lt;scott@kitterman.com&gt;.</p>
