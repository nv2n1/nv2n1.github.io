---
title: "lei-overview(7)"
name: "lei-overview"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lei-overview/"
description: "lei – an overview of lei"
---

<p>lei – an overview of lei</p> <h2>DESCRIPTION</h2>
<p><b>lei</b>(1) is a local email interface for public-inbox and personal mail. This document provides some basic examples.</p> <h2>LEI STORE</h2>
<p>lei has writable local storage based on <b>public-inbox-v2-format</b>(5). Commands will automatically initialize the store behind the scenes if needed, but you can call <b>lei-init</b>(1) directly if you want to use a store location other than the default &quot;$XDG_DATA_HOME/lei/store&quot;.</p>
<p>The <b>lei-import</b>(1) command provides the primary interface for importing messages into the local storage. In addition, other commands, such as <b>lei-q</b>(1) and <b>lei-blob</b>(1), use the local store to memoize messages from remotes.</p> <h3>EXAMPLES</h3>
<dl> 
<dt>$ lei import mboxrd:t.mbox.gz</dt> 
<dd>Import the messages from a gzipped mboxrd into the local storage.</dd> 
<dt>$ lei blob 59ec517f9</dt> 
<dd>Show message with the git blob OID of 59ec517f9. If a message with that OID isn't found, check if the current git repository has the blob, trying to reconstruct it from a message if needed.</dd> 
<dt>$ lei blob 59ec517f9 | lei tag -F eml +kw:flagged +L:next</dt> 
<dd>Set the &quot;flagged&quot; keyword and &quot;next&quot; label on the message with the blob OID of 59ec517f9.</dd>
</dl> <h2>EXTERNALS</h2>
<p>In addition to the above store, lei can make read-only queries to &quot;externals&quot;: inboxes and external indices. An external can be registered by passing a URL or local path to <b>lei-add-external</b>(1). For existing local paths, the external needs to be indexed with <b>public-inbox-index</b>(1) (in the case of a regular inbox) or <b>public-inbox-extindex</b>(1) (in the case of an external index).</p> <h2>SYNCHRONIZATION</h2>
<p>lei currently has primitive mail synchronization abilities; see <b>lei-mail-sync-overview</b>(7) for more details.</p> <h3>EXAMPLES</h3>
<dl> 
<dt>$ lei add-external https://public-inbox.org/meta/</dt> 
<dd>Add a remote external for public-inbox's inbox.</dd> 
<dt>$ lei add-external --mirror https://public-inbox.org/meta/ path</dt> 
<dd>Clone &lt;https://public-inbox.org/meta/&gt; to &quot;path&quot;, index it with <b>public-inbox-index</b>(1), and add it as a local external.</dd>
</dl> <h2>SEARCHING</h2>
<p>The <b>lei-q</b>(1) command searches the local store and externals. The search prefixes match those available via <b>public-inbox-httpd</b>(1).</p> <h3>EXAMPLES</h3>
<dl> 
<dt>$ lei q s:lei s:skeleton</dt> 
<dd>Search for messages whose subject includes &quot;lei&quot; and &quot;skeleton&quot;.</dd> 
<dt>$ lei q -t s:lei s:skeleton</dt> 
<dd>Do the same, but also report unmatched messages that are in the same thread as a matched message.</dd> 
<dt>$ lei q -t -o /tmp/mdir --mua=mutt s:lei s:skeleton</dt> 
<dd>Write results to a Maildir at &quot;mdir&quot;. Mutt will be invoked to open mfolder (&quot;mutt -f %f&quot;) while results are being fetched and written.</dd> 
<dt>$ lei q kw:flagged L:next</dt> 
<dd>Search for all flagged messages that also have a &quot;next&quot; label.</dd> 
<dt>$ lei p2q HEAD | lei q -tt -o /tmp/mdir</dt> 
<dd>Search for messages that have post-image git blob IDs that match those of the current repository's HEAD commit, writing them to the Maildir directory &quot;mdir&quot; and flagging the messages that were an exact match.</dd> 
<dt>$ git show -s HEAD | lei lcat</dt> 
<dd>Display a local message for the public-inbox link contained in a commit message.</dd> 
<dt>$ lei q -f text m:MESSAGE-ID | lei rediff -U5</dt> 
<dd>Feed a message containing a diff to <b>lei-rediff</b>(1) to regenerate its diff with five context lines. Unless &quot;--git-dir&quot; is specified, this requires the current working directory to be within the associated code repository.</dd>
</dl> <h2>PERFORMANCE NOTES</h2>
<p>Inline::C is required, lei runs as a background daemon to reduce startup costs and can provide real-time <b><a href="/docs/linux/man/2-kqueue/">kqueue</a></b>(2)/<b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) Maildir monitoring. IO::KQueue (p5-IO-KQueue on FreeBSD) and Linux::Inotify2 (liblinux-inotify2-perl and perl-Linux-Inotify2 in .deb and .rpm-based distros, respectively) are recommended.</p>
<p>Socket::MsgHdr is optional (libsocket-msghdr-perl in Debian), and further improves startup performance. Its effect is most felt when using shell completion.</p> <h2>BASH COMPLETION</h2>
<p>Preliminary Bash completion for lei is provided in &quot;contrib/completion/&quot;. Contributions adding support for other shells, as well as improvements to the existing Bash completion, are welcome.</p> <h2>UPGRADING</h2>
<p>Since lei runs as a daemon, <b>lei-daemon-kill</b>(1) is required to kill the daemon so it can load new code. It will be restarted with the next invocation of any lei command.</p> <h2>CAVEATS</h2>
<p>IMAP and NNTP client performance is poor on high-latency connections. It will hopefully be fixed in 2022.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-mail-sync-overview</b>(7)</p>
