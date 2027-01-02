---
title: "ppa-list(1)"
name: "ppa-list"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppa-list/"
description: "ppa list – Lists PPAs belonging to user, or the packages in a PPA"
---

<p>ppa list – Lists PPAs belonging to user, or the packages in a PPA</p> <h2>SYNOPSIS</h2>
<pre><code>ppa list [-h | --help] [--owner-name &lt;name&gt;] [-A, --credentials &lt;credentials_filename&gt;] &lt;ppa-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ppa list</b> command displays the canonical addresses of PPAs belonging to user.</p> <h2>OPTIONS</h2>
<p>The following options can be used with the <b>ppa list</b> command.</p>
<p>-h, --help</p>
<p>Prints the synopsis and a list of the most commonly used commands.</p>
<p>--owner-name &lt;name&gt;</p>
<p>The team or other Launchpad account to use instead of the currently logged-in Launchpad user.</p><p>-A, --credentials &lt;credentials_filename&gt;</p>
<p>Location of oauth credentials file. This permits managing Launchpad access without needing to log in via the web browser, which can be helpful in automation or if <b>ppa-dev-tools</b> is used on a host that lacks the ability to run a web browser due to graphical or other limitations. See <b>ppa credentials</b>(1) for details on how to create this file, and alternative ways of managing it.</p> <h2>EXIT STATUS</h2>
<p><i>ppa list</i> exits with status 0 if a command completes successfully, and nonzero on errors.</p> <h2>SEE ALSO</h2>
<p><b>ppa-dev-tools</b>(1)</p> <h2>PPA</h2>
<p>Part of the <b>ppa-dev-tools</b>(1) suite.</p>
