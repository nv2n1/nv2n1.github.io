---
title: "ppa-desc(1)"
name: "ppa-desc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppa-desc/"
description: "ppa desc – Sets the PPA's publically visible description text"
---

<p>ppa desc – Sets the PPA's publically visible description text</p> <h2>SYNOPSIS</h2>
<pre><code>ppa desc [-h | --help] [-A, --credentials &lt;credentials_filename&gt;] &lt;ppa-name&gt; [description]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ppa desc</b> command sets the PPA's publicly visible description text. This is effectively the same as <b>ppa set --description</b> <b>&lt;text&gt;</b>. However, it also accepts description text from STDIN, which permits usage such as for example:</p>
<p>apt-cache show figlet | grep -E &quot;^Package|^Description-en|^ &quot; | ppa desc my-figlet-ppa</p> <h2>OPTIONS</h2>
<p>The following options can be used with the <b>ppa desc</b> command.</p>
<p>-h, --help</p>
<p>Prints the synopsis of the <b>ppa desc</b> command and its options.</p>
<p>-A, --credentials &lt;credentials_filename&gt;</p>
<p>Location of oauth credentials file. This permits managing Launchpad access without needing to log in via the web browser, which can be helpful in automation or if <b>ppa-dev-tools</b> is used on a host that lacks the ability to run a web browser due to graphical or other limitations. See <b>ppa credentials</b>(1) for details on how to create this file, and alternative ways of managing it.</p> <h2>EXIT STATUS</h2>
<p><i>ppa desc</i> exits with status 0 if a command completes successfully, and nonzero on errors.</p> <h2>SEE ALSO</h2>
<p><b>ppa-dev-tools</b>(1)</p> <h2>PPA</h2>
<p>Part of the <b>ppa-dev-tools</b>(1) suite.</p>
