---
title: "public-inbox-overview(7)"
name: "public-inbox-overview"
section: "7"
letter: "p"
url: "/docs/linux/man/7-public-inbox-overview/"
description: "public-inbox-overview – an overview of public-inbox"
---

<p>public-inbox-overview – an overview of public-inbox</p> <h2>DESCRIPTION</h2>
<p>public-inbox consists of many pieces which may be used independently or in conjunction of each other for:</p>
<dl> 
<dt>1.</dt> 
<dd>Mirroring existing public-inboxes.</dd> 
<dt>2.</dt> 
<dd>Mirroring mailing lists.</dd> 
<dt>3.</dt> 
<dd>Hosting standalone inboxes.</dd>
</dl> <h3>Mirroring existing public-inboxes</h3>
<p>Mirroring existing public-inboxes is the easiest way to get started. Your mirror will remain dependent on the REMOTE_URL you are mirroring and you only need to use two new commands in addition to common <b><a href="/docs/linux/man/1-git/">git</a></b>(1) commands.</p>
<p>Instructions are different depending on whether the inbox is <b>public-inbox-v1-format</b>(5) or <b>public-inbox-v2-format</b>(5). See the &quot;Archives are clonable:&quot; part of the WWW interface of a given inbox for cloning instructions specific to that inbox. The instructions are roughly:</p>

<pre>  # for v1 inboxes:
  git clone --mirror URL INBOX_DIR
  # for v2 inboxes (each epoch needs to be cloned):
  git clone --mirror URL/EPOCH INBOX_DIR/git/EPOCH.git
  # The following should create the necessary entry in
  # ~/.public-inbox/config, use &quot;-V2&quot; only for v2 inboxes:
  public-inbox-init [-V2] NAME INBOX_DIR MY_URL LIST_ADDRESS
  # Optional but strongly recommended for hosting HTTP
  # (and required for NNTP)
  # enable overview (requires DBD::SQLite) and, if Search::Xapian is
  # available, search:
  public-inbox-index INBOX_DIR
  # Periodically fetch the repo using git-fetch(1)
  # for v1 inboxes:
  git --git-dir=INBOX_DIR fetch
  # for v2 (in most cases, only the newest epoch needs to be fetched):
  git --git-dir=INBOX_DIR/git/EPOCH.git fetch
  # index new messages after fetching:
  public-inbox-index INBOX_DIR
</pre>
<p>See &quot;Serving public-inboxes&quot; below for info on how to expose your mirror to other readers.</p> <h3>Mirroring mailing lists</h3>
<p>Mirroring mailing lists may be done by any reader of a mailing list using <b>public-inbox-watch</b>(1).</p>

<pre>        # This will create a new v2 inbox:
        public-inbox-init -V2 NAME INBOX_DIR MY_URL LIST_ADDRESS
</pre>
<p>Then, see the <b>public-inbox-watch</b>(1) manual for configuring &quot;watch&quot;, &quot;watchheader&quot;, &quot;listid&quot; and the optional &quot;spamcheck&quot; and &quot;watchspam&quot; entries.</p>
<p>You will need to leave <b>public-inbox-watch</b>(1) running to keep the mailbox up-to-date as messages are delivered to the mailing list.</p>
<p>Running <b>public-inbox-index</b>(1) to create search indices is recommended. <b>public-inbox-watch</b>(1) will automatically maintain the indices if they were created by <b>public-inbox-index</b>(1)</p>

<pre>        public-inbox-index INBOX_DIR
</pre>
<p>Instead of using <b>public-inbox-watch</b>(1), using <b>public-inbox-mda</b>(1) with the &quot;--no-precheck&quot; option and relying on the &quot;listid&quot; directive in <b>public-inbox-config</b>(5) is also an option.</p> <h3>Hosting standalone inboxes</h3>
<p>Using <b>public-inbox-init</b>(1) to initialize the inbox as in the other methods is recommended. See <b>public-inbox-mda</b>(1) for more details; but this also requires MTA-specific knowledge.</p> <h3>Serving public-inboxes</h3>
<p>Since public-inboxes are git repositories, they may be served to remote clients via <b><a href="/docs/linux/man/1-git-daemon/">git-daemon</a></b>(1) as well as specialized HTTP and NNTP daemons distributed with public-inbox.</p>
<p>See <b>public-inbox-httpd</b>(1) and <b>public-inbox-nntpd</b>(1) for more information on using these daemons.</p>
<p>Hosting a public-inbox over HTTP or NNTP will never require write access to any files in the inbox directory.</p>
<p>Users familiar with PSGI and Plack may also use PublicInbox::WWW with the preferred server instead of <b>public-inbox-httpd</b>(1)</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p>
