---
title: "cvsaskpass(1)"
name: "cvsaskpass"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvsaskpass/"
description: "cvsaskpass – prompt for a password for the CVS DCOP service"
---

<p>cvsaskpass – prompt for a password for the CVS DCOP service</p> <h2>SYNOPSIS</h2>
<pre><code>cvsaskpass [ generic-options ] prompt</code></pre><h2>DESCRIPTION</h2>
<p>This utility displays a dialog box prompting the user for the password to a CVS repository, then writes the password to standard output and exits. You should not need to run this program directly - it is designed for the internal use of <b>cvsservice</b>(1).</p>
<p>The prompt should be of the following form:</p> <p><i>user</i>@<i>host</i>'s password:</p> <p>This will allow the dialog box to display the details of the CVS repository to the user.</p>
<p>This utility is part of the CVS service provided with Cervisia, which in turn is part of the KDE Software Development Kit.</p> <h2>OPTIONS</h2>
<p>For a full summary of options, run <i>cvsaskpass --help</i>.</p> <h2>RETURN VALUE</h2>
<p>If a password was succefully obtained, 0 is returned. If no prompt was supplied on the command-line or if the dialog was cancelled, 1 is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cervisia/">cervisia</a></b>(1), <b>cvsservice</b>(1), <b>dcop</b>(1).</p>
<p>Details of how to use the CVS service from within another script or C++ program can be found in <i>/usr/share/doc/libcvsservice0/DESIGN</i>.</p> <h2>AUTHOR</h2>
<p>The CVS service was written by Christian Loose &lt;christian.loose@kdemail.net&gt;. <br/> Cervisia was written by Bernd Gehrmann &lt;bernd@physik.hu-berlin.de&gt;, Christian Loose &lt;christian.loose@kdemail.net&gt;, Andre Woebbeking &lt;woebbeking@web.de&gt;, Carlos Woelz &lt;carloswoelz@imap-mail.com&gt; and others. <br/> This manual page was prepared by Ben Burton &lt;bab@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
