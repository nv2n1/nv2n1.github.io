---
title: "public-inbox-learn(1)"
name: "public-inbox-learn"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-learn/"
description: "public-inbox-learn – spam trainer and remover for public-inbox"
---

<p>public-inbox-learn – spam trainer and remover for public-inbox</p> <h2>SYNOPSIS</h2>
<pre><code>  public-inbox-learn &lt;spam|ham|rm&gt; &lt;/path/to/RFC2822_message</code></pre><h2>DESCRIPTION</h2>
<p>public-inbox-learn can remove spam or inject ham messages into an inbox while training a SpamAssassin instance.</p>
<p>It is intended for users of <b>public-inbox-mda</b>(1) or <b>public-inbox-watch</b>(1), but not users relying on <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) to mirror inboxes.</p>
<p>It reads one message from standard input and operates on it depending on the command given:</p> <h2>COMMANDS</h2>
<p>public-inbox-learn takes one of the following commands as its first and only argument:</p>
<dl> 
<dt>spam</dt> 
<dd>Treat the message as spam. This will mark the message as removed so it becomes inaccessible via NNTP or WWW endpoints for all configured inboxes. <p>The message remains accessible in git history.</p> <p>It will also be fed to <b><a href="/docs/linux/man/1-spamc/">spamc</a></b>(1) for training purposes unless &quot;publicinboxmda.spamcheck&quot; is &quot;none&quot; in <b>public-inbox-config</b>(5).</p> </dd> 
<dt>ham</dt> 
<dd>Treat standard input as ham. This is useful for manually injecting messages into the archives which failed the spam check run by <b>public-inbox-mda</b>(1) or <b>public-inbox-watch</b>(1). <p>It relies on the &quot;To:&quot;, &quot;Cc:&quot;, and &quot;List-ID:&quot; headers to match configured inbox addresses and &quot;listid&quot; directives.</p> <p>It will also be fed to <b><a href="/docs/linux/man/1-spamc/">spamc</a></b>(1) for training purposes unless &quot;publicinboxmda.spamcheck&quot; is &quot;none&quot; in <b>public-inbox-config</b>(5).</p> </dd> 
<dt>rm</dt> 
<dd>This is similar to the &quot;spam&quot; command above, but does not feed the message to <b><a href="/docs/linux/man/1-spamc/">spamc</a></b>(1) and only removes messages which match on any of the &quot;To:&quot;, &quot;Cc:&quot;, and &quot;List-ID:&quot; headers. <p>The &quot;--all&quot; option may be used match &quot;spam&quot; semantics in removing the message from all configured inboxes. &quot;--all&quot; is only available in public-inbox 1.6.0+.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>Per-user config file parseable by <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). See <b>public-inbox-config</b>(5). <p>Default: ~/.public-inbox/config</p> </dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-spamc/">spamc</a></b>(1), <b>public-inbox-mda</b>(1), <b>public-inbox-watch</b>(1)</p>
