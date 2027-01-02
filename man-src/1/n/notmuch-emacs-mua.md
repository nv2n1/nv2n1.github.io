---
title: "notmuch-emacs-mua(1)"
name: "notmuch-emacs-mua"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-emacs-mua/"
description: "notmuch-emacs-mua – send mail with notmuch and emacs"
---

<p>notmuch-emacs-mua – send mail with notmuch and emacs</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch emacs-mua [options ...] [&lt;to-address&gt; ... | &lt;mailto-url&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Start composing an email in the Notmuch Emacs UI with the specified subject, recipients, and message body, or mailto: URL.</p>
<p>Supported options for <b>emacs-mua</b> include</p> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help.</dd>
</dl><dl> 
<dt><b>-s, --subject=&lt;subject&gt;</b></dt> 
<dd>Specify the subject of the message.</dd>
</dl><dl> 
<dt><b>--to=&lt;to-address&gt;</b></dt> 
<dd>Specify a recipient (To).</dd>
</dl><dl> 
<dt><b>-c, --cc=&lt;cc-address&gt;</b></dt> 
<dd>Specify a carbon-copy (Cc) recipient.</dd>
</dl><dl> 
<dt><b>-b, --bcc=&lt;bcc-address&gt;</b></dt> 
<dd>Specify a blind-carbon-copy (Bcc) recipient.</dd>
</dl><dl> 
<dt><b>-i, --body=&lt;file&gt;</b></dt> 
<dd>Specify a file to include into the body of the message.</dd>
</dl><dl> 
<dt><b>--hello</b></dt> 
<dd>Go to the Notmuch hello screen instead of the message composition window if no message composition parameters are given.</dd>
</dl><dl> 
<dt><b>--no-window-system</b></dt> 
<dd>Even if a window system is available, use the current terminal.</dd>
</dl><dl> 
<dt><b>--client</b></dt> 
<dd>Use <b><a href="/docs/linux/man/1-emacsclient/">emacsclient</a>(1) &lt;https://manpages.debian.org/emacsclient.1.html&gt;</b>, rather than <b><a href="/docs/linux/man/1-emacs/">emacs</a>(1) &lt;https://manpages.debian.org/emacs.1.html&gt;</b>. For <b><a href="/docs/linux/man/1-emacsclient/">emacsclient</a>(1) &lt;https://manpages.debian.org/emacsclient.1.html&gt;</b> to work, you need an already running Emacs with a server, or use <b>--auto-daemon</b>.</dd>
</dl><dl> 
<dt><b>--auto-daemon</b></dt> 
<dd>Automatically start Emacs in daemon mode, if the Emacs server is not running. Applicable with <b>--client</b>. Implies <b>--create-frame</b>.</dd>
</dl><dl> 
<dt><b>--create-frame</b></dt> 
<dd>Create a new frame instead of trying to use the current Emacs frame. Applicable with <b>--client</b>. This will be required when Emacs is running (or automatically started with <b>--auto-daemon</b>) in daemon mode.</dd>
</dl><dl> 
<dt><b>--print</b></dt> 
<dd>Output the resulting elisp to stdout instead of evaluating it.</dd>
</dl><p>The supported positional parameters and short options are a compatible subset of the <b><a href="/docs/linux/man/1-mutt/">mutt</a>(1) &lt;https://manpages.debian.org/mutt.1.html&gt;</b> MUA command-line options. The options and positional parameters modifying the message can't be combined with the mailto: URL.</p>
<p>Options may be specified multiple times.</p> <h2>ENVIRONMENT VARIABLES</h2> <dl> 
<dt><b>EMACS</b></dt> 
<dd>Name of emacs command to invoke. Defaults to &quot;emacs&quot;.</dd>
</dl><dl> 
<dt><b>EMACSCLIENT</b></dt> 
<dd>Name of emacsclient command to invoke. Defaults to &quot;emacsclient&quot;.</dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, <b><a href="/docs/linux/man/1-emacsclient/">emacsclient</a>(1) &lt;https://manpages.debian.org/emacsclient.1.html&gt;</b>, <b><a href="/docs/linux/man/1-mutt/">mutt</a>(1) &lt;https://manpages.debian.org/mutt.1.html&gt;</b></p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
