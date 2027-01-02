---
title: "notmuch-import-patch(1)"
name: "notmuch-import-patch"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-import-patch/"
description: "notmuch-import-patch – import a git patch series into notmuch"
---

<p>notmuch-import-patch – import a git patch series into notmuch</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch-import-patch [git-format-patch(1) args]</code></pre><h2>DESCRIPTION</h2>
<p><b>notmuch-import-patch</b> is a wrapper around <b>maildir-import-patch</b>(1) for users of notmuch. It generates a patch series using <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1), and then imports the series into your notmuch database as an e-mail thread, one message per patch.</p> <h2>EXAMPLE</h2>
<p>See &quot;EXAMPLE&quot; in <b>maildir-import-patch</b>(1), replacing the call to <b>maildir-import-patch</b> with a call to <b>notmuch-import-patch</b>.</p> <h2>CONFIGURATION</h2>
<p><b>notmuch-import-patch</b> tries to read configuration from the file <b>$XDG_CONFIG_HOME</b><b>/mailscripts/notmuch-import-patch</b>, or if XDG_CONFIG_HOME is not set, it falls back to trying to read <b>~/.config/mailscripts/notmuch-import-patch</b>.</p>
<p>The format is <i>key = value</i>, one per line. The following configuration key is supported:</p>
<dl> 
<dt><b>maildir</b></dt> 
<dd>The full path to a maildir indexed by notmuch into which <b>notmuch-import-patch</b> will insert patches. Defaults to the &quot;patches&quot; subdirectory of the <b>database.path</b> key in your notmuch configuration.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>notmuch</b>(1), <b>maildir-import-patch</b>(1), <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1), <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>notmuch-import-patch</b> was written by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
