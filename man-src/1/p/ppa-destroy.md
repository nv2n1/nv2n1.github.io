---
title: "ppa-destroy(1)"
name: "ppa-destroy"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppa-destroy/"
description: "ppa destroy – Deletes the given PPA from Launchpad."
---

<p>ppa destroy – Deletes the given PPA from Launchpad.</p> <h2>SYNOPSIS</h2>
<pre><code>ppa destroy [-h | --help] [-A, --credentials &lt;credentials_filename&gt;] &lt;ppa-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ppa destroy</b> command deletes the given PPA from Launchpad. This removes the record from Launchpad, as well as all source and binary packages contained in it. Typically, the PPA's name will remain unavailable for some minutes or (sometimes) hours until Launchpad has completed processing things. Once it has, a fresh new PPA can be created with the same name.</p> <h2>OPTIONS</h2>
<p>The following options can be used with the <b>ppa destroy</b> command.</p>
<p>-h, --help</p>
<p>Prints the synopsis and a list of options for <b>ppa destroy</b>.</p>
<p>-A, --credentials &lt;credentials_filename&gt;</p>
<p>Location of oauth credentials file. This permits managing Launchpad access without needing to log in via the web browser, which can be helpful in automation or if <b>ppa-dev-tools</b> is used on a host that lacks the ability to run a web browser due to graphical or other limitations. See <b>ppa credentials</b>(1) for details on how to create this file, and alternative ways of managing it.</p> <h2>EXIT STATUS</h2>
<p><i>ppa destroy</i> exits with status 0 if a command completes successfully, and nonzero on errors.</p> <h2>SEE ALSO</h2>
<p><b>ppa-dev-tools</b>(1)</p> <h2>PPA</h2>
<p>Part of the <b>ppa-dev-tools</b>(1) suite.</p>
