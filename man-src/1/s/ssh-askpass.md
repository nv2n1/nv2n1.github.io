---

title: "ssh-askpass(1)"
name: "ssh-askpass"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-askpass/"
description: "ksshaskpass – prompts a user for a passphrase using KDE"
---

<p>ksshaskpass – prompts a user for a passphrase using KDE</p> <h2>SYNOPSIS</h2>
<pre><code>ksshaskpass</code></pre><h2>DESCRIPTION</h2>
<p><i>kshaskpass</i> is a KDE-based passphrase dialog for use with OpenSSH. It is intended to be called by the <b><a href="/docs/linux/man/1-ssh-add/">ssh-add</a></b>(1) program and not invoked directly. It allows <b><a href="/docs/linux/man/1-ssh-add/">ssh-add</a></b>(1) to obtain a passphrase from a user, even if not connected to a terminal (assuming that an X display is available). This happens automatically in the case where <i>ssh-add</i> is invoked from one's ~/.xsession or as one of the KDE startup programs, for example.</p>
<p>In order to be called automatically by <i>ssh-add</i>, <i>ksshaskpass</i> should be installed as /usr/bin/ssh-askpass.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Armin Berres &lt;trigger@space-based.de&gt;. It was based on that for gnome-ssh-askpass by Colin Watson &lt;cjwatson@debian.org&gt;.</p>
