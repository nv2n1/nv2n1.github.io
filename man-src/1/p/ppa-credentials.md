---
title: "ppa-credentials(1)"
name: "ppa-credentials"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppa-credentials/"
description: "ppa credentials – Store the Launchpad credentials to a file for manual use"
---

<p>ppa credentials – Store the Launchpad credentials to a file for manual use</p> <h2>SYNOPSIS</h2>
<pre><code>ppa credentials [-h | --help] [-A, --credentials &lt;credentials_filename&gt;] &lt;ppa-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Credentials can be created using the <b>ppa credentials</b> command. This command will open a browser to an authorization page. Upon completion, the credentials will be written to the file &quot;credentials.oauth&quot; (or as specified). This credentials file can then be used with other commands.</p> <h2>OPTIONS</h2>
<p>The following options can be used with the <b>ppa credentials</b> command.</p>
<p>-h, --help</p>
<p>Prints help text for <b>ppa credentials</b>' options.</p>
<p>-A, --credentials &lt;credentials_filename&gt;</p>
<p>Location to save the oauth credentials file.</p> <h2>EXIT STATUS</h2>
<p><i>ppa</i> exits with status 0 if this command completes successfully, and nonzero on errors.</p> <h2>SEE ALSO</h2>
<p><b>ppa-dev-tools</b>(1)</p> <h2>PPA</h2>
<p>Part of the <b>ppa-dev-tools</b>(1) suite.</p>
