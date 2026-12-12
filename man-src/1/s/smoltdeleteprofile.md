---
title: "smoltdeleteprofile(1)"
name: "smoltdeleteprofile"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smoltdeleteprofile/"
description: "smoltDeleteProfie – Delete Smolt hardware profile from server"
---

<p>smoltDeleteProfie &#8211; Delete Smolt hardware profile from server</p>
<h2>Synopsis</h2>
<p><code>smoltDeleteProfile</code> [options]</p>
<h2>Description</h2>
<p><code>smoltDeleteProfile</code> deletes the machine&#8217;s profile from a remote Smoon server. Smolt is a cross-desktop hardware reporting tool for GNU/Linux based systems.</p>
<dl COMPACT>
</dl>
<h2>Options</h2>
<dl COMPACT>
<dt>-s <i>SMOON_URL</i>, --server=<i>SMOON_URL</i></dt>
<dd>Specify the URL of the server</dd>
<dt>-u <i>USERAGENT</i>, --useragent=<i>USERAGENT</i>, --user_agent=<i>USERAGENT</i></dt>
<dd>Specify HTTP user agent (default &quot;smolt/0.97&quot;)</dd>
<dt>-t <i>TIMEOUT</i>, --timeout=<i>TIMEOUT</i></dt>
<dd>Specify HTTP timeout in seconds (default 60.0 seconds)</dd>
<dt>--uuidFile=<i>UUIDFILE</i></dt>
<dd>Specify which UUID to use; useful for debugging and testing</dd>
<dt>-d, --debug</dt>
<dd>Enable debug information</dd>
<dt>--version</dt>
<dd>Show program&#8217;s version number and exit</dd>
<dt>-h, --help</dt>
<dd>Show this help message and exit</dd></dl>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/1-smoltsendprofile/">smoltSendProfile</a></code>(1), <code><a href="/docs/linux/man/1-smoltgui/">smoltGui</a></code>(1).</p>
<h2>Author</h2>
<p><code>smoltSendProfile</code> was written by Mike McGrath &lt;mmcgrath [at] redhat.com&gt; and others. </p>
<p> This manual page was written by Chris Lamb &lt;chris [at] chris-lamb.co.uk&gt;, for the Debian project (but may be used by others).</p>
