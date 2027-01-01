---
title: "mygpo-bpsync(1)"
name: "mygpo-bpsync"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mygpo-bpsync/"
description: "mygpo-bpsync – Synchronize BashPodder subscriptions with gpodder.net"
---

<p>mygpo-bpsync – Synchronize BashPodder subscriptions with gpodder.net</p> <h2>SYNOPSIS</h2>
<pre><code>mygpo-bpsync (put|get) [device-id]</code></pre><h2>DESCRIPTION</h2>
<p>bpsync is a simple gpodder.net client application for syncing a BashPodder (<i>http://lincgeek.org/bashpodder/</i>) subscription list from and to the web service. As BashPodder uses a simple one-URL-per-line subscription list format, this script can be used with other applications, too (or to simply backup gpodder.net subscription URLs as plain text file).</p>

<p>If you have added a subscription on gpodder.net, you can use the <b>get</b> sub-command to overwrite the local subscription list with the list stored on gpodder.net. If you have added a subscription locally, you can use the <b>put</b> sub-command to overwrite the list on gpodder.net with the list stored in the BashPodder subscription list.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables must be set for <b>mygpo-bpsync</b> to work:</p>

<p><b>MYGPO_USERNAME</b></p>
<p>Username for the web service</p>

<p><b>MYGPO_PASSWORD</b></p>
<p>Password for the web service</p>

<p>The following environment variables are optional:</p>

<p><b>BPSYNC_BP_CONF</b></p>
<p>Path to your bp.conf file (default: <i>bp.conf</i>)</p>

<p><b>MYGPO_HOSTNAME</b></p>
<p>Host or URL of the webservice to use (default: <i>http://gpodder.net</i>)</p>
 <h2>EXAMPLES</h2>
<p><b>mygpo-bpsync put</b></p>
<p>Upload bp.conf as device &quot;bp&quot;</p>

<p><b>mygpo-bpsync get</b></p>
<p>Download subscriptions for device &quot;bp&quot;</p>

<p><b>mygpo-bpsync get mydev</b></p>
<p>Download subscriptions for device &quot;mydev&quot;</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gpodder/">gpodder</a>(1)</p>
 <h2>REPORTING BUGS</h2>
<p><i>https://bugs.gpodder.org/enter_bug.cgi?product=mygpoclient</i></p>
 <h2>WEBSITE</h2>
<p><i>http://thp.io/2010/mygpoclient/</i></p>
