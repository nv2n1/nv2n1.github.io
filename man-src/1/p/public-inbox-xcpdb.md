---
title: "public-inbox-xcpdb(1)"
name: "public-inbox-xcpdb"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-xcpdb/"
description: "public-inbox-xcpdb – upgrade Xapian DB formats"
---

<p>public-inbox-xcpdb – upgrade Xapian DB formats</p> <h2>SYNOPSIS</h2>
<p>public-inbox-xcpdb [OPTIONS] INBOX_DIR</p><p>public-inbox-xcpdb [OPTIONS] --all</p><h2>DESCRIPTION</h2>
<p>public-inbox-xcpdb is similar to <b><a href="/docs/linux/man/1-copydatabase/">copydatabase</a></b>(1) for upgrading to the latest database format supported by Xapian (e.g. &quot;glass&quot; or &quot;honey&quot;), but is designed to tolerate and accept parallel Xapian database modifications from <b>public-inbox-watch</b>(1), <b>public-inbox-mda</b>(1), <b>public-inbox-learn</b>(1), and <b>public-inbox-index</b>(1).</p>
<p>This command is rarely used, as Xapian DB formats rarely change.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--all</dt> 
<dd>Copy all inboxes configured in ~/.public-inbox/config. This is an alternative to specifying individual inboxes directories on the command-line.</dd> 
<dt>-c</dt> 
 
<dt>--compact</dt> 
<dd>In addition to performing the copy operation, run <b><a href="/docs/linux/man/1-xapian-compact/">xapian-compact</a></b>(1) on each Xapian shard after copying but before finalizing it. Compared to the cost of copying a Xapian database, compacting a Xapian database takes only around 5% of the time required to copy. <p>Compared to <b>public-inbox-compact</b>(1), use of this option is preferable for gigantic inboxes where the coarse-grained lock currently required for <b>public-inbox-compact</b>(1) can cause the compaction to take hours at-a-time.</p> </dd> 
<dt>-R N</dt> 
 
<dt>--reshard=N</dt> 
<dd>Reshard the Xapian database on a v2 inbox to &quot;N&quot; shards . Since <b><a href="/docs/linux/man/1-xapian-compact/">xapian-compact</a></b>(1) is not suitable for merging, users can rely on this switch to reshard the existing Xapian database(s) to any positive value of &quot;N&quot;. <p>This is useful in case the Xapian DB was created with too few or too many shards given the capabilities of the current hardware.</p> </dd> 
<dt>--blocksize</dt> 
 
<dt>--no-full</dt> 
 
<dt>--fuller</dt> 
<dd>These options are passed directly to <b><a href="/docs/linux/man/1-xapian-compact/">xapian-compact</a></b>(1) when used with &quot;--compact&quot;.</dd> 
<dt>--no-fsync</dt> 
<dd>Disable <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2) and <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2). See &quot;--no-fsync&quot; in <b>public-inbox-index</b>(1) for caveats. <p>Available in public-inbox 1.6.0+.</p> </dd> 
<dt>--sequential-shard</dt> 
<dd>Copy each shard sequentially, ignoring &quot;--jobs&quot;. This also affects indexing done at the end of a run.</dd> 
<dt>--batch-size=BYTES</dt> 
 
<dt>--max-size=BYTES</dt> 
<dd>See <b>public-inbox-index</b>(1) for a description of these options. <p>These indexing options indexing at the end of a run. &quot;public-inbox-xcpdb&quot; may run in parallel with with <b>public-inbox-index</b>(1), and &quot;public-inbox-xcpdb&quot; needs to reindex changes made to the old Xapian DBs by <b>public-inbox-index</b>(1) while it was running.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>The default config file, normally &quot;~/.public-inbox/config&quot;. See <b>public-inbox-config</b>(5)</dd> 
<dt>XAPIAN_FLUSH_THRESHOLD</dt> 
<dd>The number of documents to update before committing changes to disk. This environment is handled directly by Xapian, refer to Xapian API documentation for more details. <p>Default: 10000</p> </dd>
</dl> <h2>UPGRADING</h2>
<p>This tool is intended for admins upgrading Xapian search databases used by public-inbox, NOT users upgrading public-inbox itself.</p>
<p>In particular, it DOES NOT upgrade the schema used by the PSGI search interface (see <b>public-inbox-index</b>(1)).</p> <h2>LIMITATIONS</h2>
<p>Do not use <b>public-inbox-purge</b>(1) or <b>public-inbox-edit</b>(1) while this is running; old (purged or edited data) may show up.</p>
<p>Normal invocations <b>public-inbox-index</b>(1) can safely run while this is running, too. However, reindexing via the &quot;--reindex&quot; in <b>public-inbox-index</b>(1) switch will be a waste of computing resources.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-copydatabase/">copydatabase</a></b>(1), <b><a href="/docs/linux/man/1-xapian-compact/">xapian-compact</a></b>(1), <b>public-inbox-index</b>(1)</p>
