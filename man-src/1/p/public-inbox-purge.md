---
title: "public-inbox-purge(1)"
name: "public-inbox-purge"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-purge/"
description: "public-inbox-purge – erase messages from a public inbox and its history"
---

<p>public-inbox-purge – erase messages from a public inbox and its history</p> <h2>SYNOPSIS</h2>
<pre><code>        # requires ~/.public-inbox/config
        public-inbox-purge --all &lt;/path/to/message-to-purge
        # for testing with unconfigured inboxes:
        public-inbox-purge $INBOX_DIR &lt;/path/to/message-to-purge</code></pre><h2>DESCRIPTION</h2>
<p>public-inbox-purge allows removing entire messages in a given inbox from history. It is only intended as a last resort, as it will cause discontiguous git history and draw more attention to the sensitive data in mirrors.</p>
<p>For removing spam, <b>public-inbox-learn</b>(1) is preferable as it preserves contiguous git history.</p>
<p>For editing sensitive information out of messages, consider <b>public-inbox-edit</b>(1), instead, but keep in mind it still leads to discontiguous git history.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--all</dt> 
<dd>Purge the message in all inboxes configured in ~/.public-inbox/config. This is an alternative to specifying individual inboxes directories on the command-line.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>The default config file, normally &quot;~/.public-inbox/config&quot;. See <b>public-inbox-config</b>(5)</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Only <b>public-inbox-v2-format</b>(5) inboxes are supported.</p>
<p>This is safe to run while normal inbox writing tools (<b>public-inbox-mda</b>(1), <b>public-inbox-watch</b>(1), <b>public-inbox-learn</b>(1)) are active.</p>
<p>Running this in parallel with <b>public-inbox-xcpdb</b>(1) or &quot;public-inbox-index --reindex&quot; can lead to errors or purged data remaining indexed.</p>
<p>Incremental <b>public-inbox-index</b>(1) (without &quot;--reindex&quot;) is fine.</p>
<p>Keep in mind this is a last resort, as it will be disruptive to anyone using <b><a href="/docs/linux/man/1-git/">git</a></b>(1) to mirror the inbox being purged.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>public-inbox-edit</b>(1), <b>public-inbox-learn</b>(1)</p>
