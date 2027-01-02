---
title: "public-inbox-watch(1)"
name: "public-inbox-watch"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-watch/"
description: "public-inbox-watch – mailbox watcher for public-inbox"
---

<p>public-inbox-watch – mailbox watcher for public-inbox</p> <h2>SYNOPSIS</h2>
<pre><code>        public-inbox-watch</code></pre><p>In ~/.public-inbox/config:</p><pre><code>        [publicinbox "test"]
                ; generic public-inbox-config keys:
                address = test@example.com
                url = http://example.com/test
                inboxdir = /path/to/test.example.com.git
                ; config keys specific to public-inbox-watch:
                watch = maildir:/path/to/maildirs/.INBOX.test/
                ; optional, emails that don't have a header matching
                ; value will be skipped
                watchheader = List-Id:&lt;test.example.com&gt;
        [publicinboxwatch]
                ; optional, enable use of spamc(1) for checking:
                spamcheck = spamc
                ; optional, emails marked as read which appear
                ; here will be trained as spam and deleted from
                ; the inboxdirs of any public-inboxes which are
                ; configured for watch.
                ; This is global for all publicinbox.* sections
                watchspam = maildir:/path/to/maildirs/.INBOX.spam</code></pre><h2>DESCRIPTION</h2>
<p>public-inbox-watch allows watching a mailbox or newsgroup for the arrival of new messages and automatically importing them into public-inbox git repositories and indices. public-inbox-watch is useful in situations when a user wishes to mirror an existing mailing list, but has no access to run <b>public-inbox-mda</b>(1) on a server. Unlike public-inbox-mda which is invoked once per-message, public-inbox-watch is a persistent process, making it faster for after-the-fact imports of large Maildirs.</p>
<p>Upon startup, it scans the mailbox for new messages to be imported while it was not running.</p>
<p>As of public-inbox 1.6.0, Maildirs, IMAP folders, and NNTP newsgroups are supported. Previous versions of public-inbox only supported Maildirs.</p>
<p>public-inbox-watch should be run inside a <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1) session or as a <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) service. Errors are emitted to stderr.</p> <h2>OPTIONS</h2>
<p>public-inbox-watch takes no command-line options.</p> <h2>CONFIGURATION</h2>
<p>These configuration knobs should be used in the <b>public-inbox-config</b>(5) file</p>
<dl> 
<dt>publicinbox.&lt;name&gt;.watch</dt> 
<dd>A location to watch. public-inbox 1.5.0 and earlier only supported &quot;maildir:&quot; paths:  <pre>        [publicinbox &quot;test&quot;]
                watch = maildir:/path/to/maildirs/.INBOX.test/
    </pre> <p>public-inbox 1.6.0 supports &quot;nntp://&quot;, &quot;nntps://&quot;, &quot;imap://&quot; and &quot;imaps://&quot; URLs:</p>  <pre>                watch = nntp://news.example.com/inbox.test.group
                watch = imaps://user@mail.example.com/INBOX.test
    </pre> <p>This may be specified multiple times to combine several mailboxes into a single public-inbox. URLs requiring authentication will require <b><a href="/docs/linux/man/5-netrc/">netrc</a></b>(5) and/or <b><a href="/docs/linux/man/1-git-credential/">git-credential</a></b>(1) (preferred) to fill in the username and password.</p> <p>Default: none</p> </dd> 
<dt>publicinbox.&lt;name&gt;.watchheader</dt> 
<dd> <pre>        [publicinbox &quot;test&quot;]
                watchheader = List-Id:&lt;test.example.com&gt;
    </pre> <p>If specified, <b>public-inbox-watch</b>(1) will only process mail matching the given header. If specified multiple times in public-inbox 1.5 or later, mail will be processed if it matches any of the values. Only the last value was used in public-inbox 1.4 and earlier.</p> <p>Default: none</p> </dd> 
<dt>publicinboxwatch.spamcheck</dt> 
<dd>This may be set to &quot;spamc&quot; to enable the use of SpamAssassin <b><a href="/docs/linux/man/1-spamc/">spamc</a></b>(1) for filtering spam before it is imported into git history. Other spam filtering backends may be supported in the future. <p>Default: none</p> </dd> 
<dt>publicinboxwatch.watchspam</dt> 
<dd>A Maildir to watch for confirmed spam messages to appear in. Messages which appear in this folder with the (S)een flag will be hidden from all configured inboxes based on Message-ID and content matching. <p>Messages without the (S)een flag are not considered for hiding. This hiding affects all configured public-inboxes in PI_CONFIG.</p> <p>As with &quot;publicinbox.$NAME.watch&quot;, &quot;imap://&quot; and &quot;imaps://&quot; URLs are supported in public-inbox 1.6.0+.</p> <p>Default: none; only for <b>public-inbox-watch</b>(1) users</p> </dd> 
<dt>imap.Starttls / imap.$URL.Starttls</dt> 
<dd>Whether or not to use &quot;STARTTLS&quot; on plain &quot;imap://&quot; connections. <p>May be specified for certain URLs via &quot;--get-urlmatch&quot; in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) in <a href="/docs/linux/man/1-git/">git</a>(1) 1.8.5+.</p> <p>Default: &quot;true&quot;</p> </dd> 
<dt>imap.Compress / imap.$URL.Compress</dt> 
<dd>Whether or not to use the IMAP COMPRESS (RFC4978) extension to save bandwidth. This is not supported by all IMAP servers and some advertising this feature may not implement it correctly. <p>May be specified only for certain URLs if <b><a href="/docs/linux/man/1-git/">git</a></b>(1) 1.8.5+ is installed to use &quot;--get-urlmatch&quot; in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)</p> <p>Default: &quot;false&quot;</p> </dd> 
<dt>nntp.Starttls / nntp.$URL.Starttls</dt> 
<dd>Whether or not to use &quot;STARTTLS&quot; on plain &quot;nntp://&quot; connections. <p>May be specified for certain URLs via &quot;--get-urlmatch&quot; in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) in <a href="/docs/linux/man/1-git/">git</a>(1) 1.8.5+.</p> <p>Default: &quot;false&quot; if the hostname is a Tor &quot;.onion&quot;, &quot;true&quot; otherwise</p> </dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt>SIGHUP</dt> 
<dd>Reload the config file (default: ~/.public-inbox/config)</dd> 
<dt>SIGUSR1</dt> 
<dd>Rescan all watched mailboxes. This is done automatically after startup.</dd> 
<dt>SIGQUIT / SIGTERM / SIGINT</dt> 
<dd>Gracefully shut down. In-flight messages will be stored and indexed.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>config file. default: ~/.public-inbox/config See <b>public-inbox-config</b>(5)</dd> 
<dt>PERL_INLINE_DIRECTORY</dt> 
<dd>This may affect any public-inbox processes, but is intended for long-lived ones such as &quot;public-inbox-watch&quot; or network daemons. See <b>public-inbox-daemon</b>(8).</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>public-inbox-config</b>(5)</p>
