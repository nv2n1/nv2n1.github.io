---
title: "public-inbox-init(1)"
name: "public-inbox-init"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-init/"
description: "public-inbox-init – create or reinitialize a public-inbox"
---

<p>public-inbox-init – create or reinitialize a public-inbox</p> <h2>SYNOPSIS</h2>
<pre><code>public-inbox-init [OPTIONS] NAME INBOX_DIR HTTP_URL ADDRESS [ADDRESS..]</code></pre><h2>DESCRIPTION</h2>
<p>Creates an empty public-inbox or reinitializes an existing one. It updates &quot;~/.public-inbox/config&quot; by creating a &quot;[publicinbox &quot;NAME&quot;]&quot; section where &quot;publicinbox.NAME.inboxdir&quot; is &quot;INBOX_DIR&quot;, &quot;publicinbox.NAME.url&quot; is &quot;HTTP_URL&quot;, and &quot;publicinbox.NAME.address&quot; is &quot;ADDRESS&quot;. Multiple addresses may be specified for inboxes with multiple addresses.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-V FORMAT_VERSION</dt> 
 
<dt>--version FORMAT_VERSION</dt> 
<dd>Specify 2 here to use the scalable <b>public-inbox-v2-format</b>(5) if you have DBD::SQLite installed. <p>The default is 1 for the old <b>public-inbox-v1-format</b>(5), but 2 is strongly recommended for scalability if you have DBD::SQLite.</p> <p>Default: 1</p> </dd> 
<dt>-L &lt;basic|medium|full&gt;</dt> 
 
<dt>--indexlevel &lt;basic|medium|full&gt;</dt> 
<dd>Controls the indexing level for <b>public-inbox-index</b>(1) <p>See <b>public-inbox-config</b>(5) for more information.</p> <p>Default: &quot;full&quot;</p> </dd> 
<dt>--ng NEWSGROUP</dt> 
 
<dt>--newsgroup NEWSGROUP</dt> 
<dd>The NNTP group name for use with <b>public-inbox-nntpd</b>(8). This may be any newsgroup name with hierarchies delimited by &quot;.&quot;. For example, the newsgroup for &lt;mailto:meta@public-inbox.org&gt; is: &quot;inbox.comp.mail.public-inbox.meta&quot; <p>This may be set after-the-fact via &quot;publicinbox.$NAME.newsgroup&quot; in the configuration file. See <b>public-inbox-config</b>(5) for more info.</p> <p>Available in public-inbox 1.6.0+.</p> <p>Default: none.</p> </dd> 
<dt>-c KEY=VALUE</dt> 
<dd>Allow setting arbitrary configs as &quot;publicinbox.$NAME.$KEY&quot;. This is idempotent for the same &quot;VALUE&quot;, but allows setting multiple values for keys such as &quot;publicinbox.$NAME.url&quot; and &quot;publicinbox.$NAME.watch&quot;.</dd> 
<dt>--skip-artnum</dt> 
<dd>This option allows archivists to publish incomplete archives with only new mail while allowing NNTP article numbers to be reserved for yet-to-be-archived old mail. <p>This is mainly intended for users of &quot;--skip-epoch&quot; (documented below) but may be of use to <b>public-inbox-v1-format</b>(5) users.</p> <p>There is no automatic way to use reserved NNTP article numbers when old mail is found, yet.</p> <p>Available in public-inbox 1.6.0+.</p> <p>Default: unset, no NNTP article numbers are skipped</p> </dd> 
<dt>-S</dt> 
 
<dt>--skip-epoch</dt> 
<dd>For &quot;-V2&quot; (<b>public-inbox-v2-format</b>(5)) inboxes only, this option allows archivists to publish incomplete archives with newer mail while allowing &quot;0.git&quot; (or &quot;1.git&quot; and so on) epochs to be added-after-the-fact (without affecting &quot;git clone&quot; followers). <p>Available since public-inbox 1.2.0.</p> <p>Default: unset, no epochs are skipped</p> </dd> 
<dt>-j JOBS</dt> 
 
<dt>--jobs=JOBS</dt> 
<dd>Control the number of Xapian index shards in a &quot;-V2&quot; (<b>public-inbox-v2-format</b>(5)) inbox. <p>It can be useful to use a single shard (&quot;-j1&quot;) for inboxes on high-latency storage (e.g. rotational HDD) unless the system has enough RAM to cache 5-10x the size of the git repository.</p> <p>Another approach for HDDs is to use the &quot;publicInbox.indexSequentialShard&quot; in <b>public-inbox-index</b>(1) option and many shards, so each shard may fit into the kernel page cache. Unfortunately, excessive shards slows down read-only query performance.</p> <p>For fast storage, it is generally not useful to specify higher values than the default due to the top-level producer process being a bottleneck.</p> <p>Default: the number of online CPUs, up to 4 (3 shard workers, 1 producer)</p> </dd> 
<dt>--skip-docdata</dt> 
<dd>Do not store document data in Xapian, reducing Xapian storage overhead by around 1.5%. <p>Warning: this option prevents rollbacks to public-inbox 1.5.0 and earlier.</p> <p>Available in public-inbox 1.6.0+.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>Used to override the default &quot;~/.public-inbox/config&quot; value.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Some of the options documented in <b>public-inbox-config</b>(5) require editing the config file. Old versions lack the &quot;--ng&quot;/&quot;--newsgroup&quot; parameter</p>
<p>See <b>public-inbox-config</b>(5) for all the options which may be applied to a given inbox.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1), <b>public-inbox-v1-format</b>(5), <b>public-inbox-v2-format</b>(5)</p>
