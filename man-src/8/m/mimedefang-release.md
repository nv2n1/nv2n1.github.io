---
title: "mimedefang-release(8)"
name: "mimedefang-release"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mimedefang-release/"
description: "mimedefang-release – a tool to release quarantined email messages"
---

<p>mimedefang-release – a tool to release quarantined email messages</p> <h2>DESCRIPTION</h2>
<p><b>mimedefang-release</b>(8) is a tool that permits to release quarantined messages or to attach the messages to a new email message.</p> <h2>SYNOPSIS</h2>
<pre><code> mimedefang-release [options] &lt;directory&gt; ...</code></pre><h2>OPTIONS</h2>
<pre>   -a   enable attach mode, the released email will be sent as an attachment
        to the user.
   -h   display the help
   -d   path to the quarantined directory, it can be an absolute path or
        relative to MIMEDefang quarantine spool directory.
   -s   set a custom subject for the email, this option is valid only
        in attach mode.
   -S   specify an smtp server, in this mode the quarantined email will be
        delivered to the original user without modifications.
   -t   enable TLS when delivering the email in smtp mode.
   -z   compress the quarantined email using Archive::Zip.
        this option is valid only in attach mode.
</pre> <h2>EXAMPLES</h2>
<p>mbox mode: <br/> mimedefang-release -s &quot;Message Released&quot; -a -z -d 2023-04-16-14/qdir-2023-04-16-14.36.05-001</p>
<p>smtp mode: <br/> mimedefang-release -S 192.168.0.254 -d 2023-04-16-14/qdir-2023-04-16-14.36.05-001</p> <h2>AUTHOR</h2>
<p><b>mimedefang-release</b>(8) was written by Giovanni Bechis &lt;giovanni@paclan.it&gt;. The mimedefang home page is &lt;https://www.mimedefang.org/&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mimedefang-pl/">mimedefang.pl</a></b>(8), <b><a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a></b>(5), <b><a href="/docs/linux/man/8-mimedefang/">mimedefang</a></b>(8), <b><a href="/docs/linux/man/7-mimedefang-protocol/">mimedefang-protocol</a></b>(7), <b><a href="/docs/linux/man/8-watch-mimedefang/">watch-mimedefang</a></b>(8)</p>
