---
title: "lei-mail-sync-overview(7)"
name: "lei-mail-sync-overview"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lei-mail-sync-overview/"
description: "lei – an overview of lei mail synchronization"
---

<p>lei – an overview of lei mail synchronization</p> <h2>DESCRIPTION</h2>
<p><b>lei</b>(1) provides several plumbing-level commands to synchronize mail and keywords (flags) between lei/store and existing IMAP and Maildir stores. Nothing documented in this manpage is required for day-to-day use against externals.</p>
<p>Mail and keyword synchronization is currently a clunky process. Future work will be done to improve it and add IMAP IDLE support.</p> <h2>TYPICAL WORKFLOW</h2>
<pre>  # import mail from a user's IMAP inbox and give it the &quot;inbox&quot; label:
  lei import +L:inbox imaps://user@example.com/INBOX
  # dump &quot;inbox&quot; labeled files from the past week to a Maildir
  lei q L:inbox rt:last.week.. -o /tmp/results
  # open /tmp/results in your favorite mail agent.  If inotify or kevent
  # works, keyword changes (e.g. marking messages as `seen') are
  # synchronized automatically.
  # If the inotify queue overflows, or if lei-daemon crashes,
  # &quot;lei index&quot; will tell lei about keyword changes:
  lei index /tmp/results
  # Optional: cleanup stale entries from mail_sync.sqlite3
  lei refresh-mail-sync /tmp/results
  # to export keyword changes back to IMAP
  lei export-kw imaps://user@example.com/INBOX
</pre> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-import</b>(1), <b>lei-q</b>(1), <b>lei-index</b>(1), <b>lei-refresh-mail-sync</b>(1), <b>lei-export-kw</b>(1)</p>
