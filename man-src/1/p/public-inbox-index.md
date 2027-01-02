---
title: "public-inbox-index(1)"
name: "public-inbox-index"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-index/"
description: "public-inbox-index – create and update search indices"
---

<p>public-inbox-index – create and update search indices</p> <h2>SYNOPSIS</h2>
<p>public-inbox-index [OPTIONS] INBOX_DIR...</p><p>public-inbox-index [OPTIONS] --all</p><h2>DESCRIPTION</h2>
<p>public-inbox-index creates and updates the search, overview and NNTP article number database used by the read-only public-inbox HTTP and NNTP interfaces. Currently, this requires DBD::SQLite and DBI Perl modules. Search::Xapian is optional, only to support the PSGI search interface.</p>
<p>Once the initial indices are created by public-inbox-index, <b>public-inbox-mda</b>(1) and <b>public-inbox-watch</b>(1) will automatically maintain them.</p>
<p>Running this manually to update indices is only required if relying on <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) to mirror an existing public-inbox; or if upgrading to a new version of public-inbox using the &quot;--reindex&quot; option.</p>
<p>Having the overview and article number database is essential to running the NNTP interface, and strongly recommended for the HTTP interface as it provides thread grouping in addition to normal search functionality.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-j JOBS</dt> 
 
<dt>--jobs=JOBS</dt> 
<dd>Influences the number of Xapian indexing shards in a (<b>public-inbox-v2-format</b>(5)) inbox. <p>See &quot;--jobs&quot; in <b>public-inbox-init</b>(1) for a full description of sharding.</p> <p>&quot;--jobs=0&quot; is accepted as of public-inbox 1.6.0 to disable parallel indexing regardless of the number of pre-existing shards.</p> <p>If the inbox has not been indexed or initialized, &quot;JOBS - 1&quot; shards will be created (one job is always needed for indexing the overview and article number mapping).</p> <p>Default: the number of existing Xapian shards</p> </dd> 
<dt>-c</dt> 
 
<dt>--compact</dt> 
<dd>Compacts the Xapian DBs after indexing. This is recommended when using &quot;--reindex&quot; to avoid running out of disk space while indexing multiple inboxes. <p>While option takes a negligible amount of time compared to &quot;--reindex&quot;, it requires temporarily duplicating the entire contents of the Xapian DB.</p> <p>This switch may be specified twice, in which case compaction happens both before and after indexing to minimize the temporal footprint of the (re)indexing operation.</p> <p>Available since public-inbox 1.4.0.</p> </dd> 
<dt>--reindex</dt> 
<dd>Forces a re-index of all messages in the inbox. This can be used for in-place upgrades and bugfixes while NNTP/HTTP server processes are utilizing the index. Keep in mind this roughly doubles the size of the already-large Xapian database. Using this with &quot;--compact&quot; or running <b>public-inbox-compact</b>(1) afterwards is recommended to release free space. <p>public-inbox protects writes to various indices with <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), so it is safe to reindex (and rethread) while <b>public-inbox-watch</b>(1), <b>public-inbox-mda</b>(1) or <b>public-inbox-learn</b>(1) run.</p> <p>This does not touch the NNTP article number database. It does not affect threading unless &quot;--rethread&quot; is used.</p> </dd> 
<dt>--all</dt> 
<dd>Index all inboxes configured in ~/.public-inbox/config. This is an alternative to specifying individual inboxes directories on the command-line.</dd> 
<dt>--rethread</dt> 
<dd>Regenerate internal THREADID and message thread associations when reindexing. <p>This fixes some bugs in older versions of public-inbox. While it is possible to use this without &quot;--reindex&quot;, it makes little sense to do so.</p> <p>Available in public-inbox 1.6.0+.</p> </dd> 
<dt>--prune</dt> 
<dd>Run <b><a href="/docs/linux/man/1-git-gc/">git-gc</a></b>(1) to prune and expire reflogs if discontiguous history is detected. This is intended to be used in mirrors after running <b>public-inbox-edit</b>(1) or <b>public-inbox-purge</b>(1) to ensure data is expunged from mirrors. <p>Available since public-inbox 1.2.0.</p> </dd> 
<dt>--max-size SIZE</dt> 
<dd>Sets or overrides &quot;publicinbox.indexMaxSize&quot; on a per-invocation basis. See &quot;publicinbox.indexMaxSize&quot; below. <p>Available since public-inbox 1.5.0.</p> </dd> 
<dt>--batch-size SIZE</dt> 
<dd>Sets or overrides &quot;publicinbox.indexBatchSize&quot; on a per-invocation basis. See &quot;publicinbox.indexBatchSize&quot; below. <p>When using rotational storage but abundant RAM, using a large value (e.g. &quot;500m&quot;) with &quot;--sequential-shard&quot; can significantly speed up and reduce fragmentation during the initial index and full &quot;--reindex&quot; invocations (but not incremental updates).</p> <p>Available in public-inbox 1.6.0+.</p> </dd> 
<dt>--no-fsync</dt> 
<dd>Disables <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2) and <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2) operations on SQLite and Xapian. This is only effective with Xapian 1.4+. This is primarily intended for systems with low RAM and the small (default) &quot;--batch-size=1m&quot;. Users of large &quot;--batch-size&quot; may even find disabling <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2) causes too much dirty data to accumulate, resulting on latency spikes from writeback. <p>Available in public-inbox 1.6.0+.</p> </dd> 
<dt>--dangerous</dt> 
<dd>Speed up initial index by using in-place updates and denying support for concurrent readers. This is only effective with Xapian 1.4+. <p>Available in public-inbox 1.8.0+</p> </dd> 
<dt>--sequential-shard</dt> 
<dd>Sets or overrides &quot;publicinbox.indexSequentialShard&quot; on a per-invocation basis. See &quot;publicinbox.indexSequentialShard&quot; below. <p>Available in public-inbox 1.6.0+.</p> </dd> 
<dt>--skip-docdata</dt> 
<dd>Stop storing document data in Xapian on an existing inbox. <p>See &quot;--skip-docdata&quot; in <b>public-inbox-init</b>(1) for description and caveats.</p> <p>Available in public-inbox 1.6.0+.</p> </dd> 
<dt>-E EXTINDEX</dt> 
 
<dt>--update-extindex=EXTINDEX</dt> 
<dd>Update the given external index (<b>public-inbox-extindex-format</b>(5). Either the configured section name (e.g. &quot;all&quot;) or a directory name may be specified. <p>Defaults to &quot;all&quot; if &quot;[extindex &quot;all&quot;]&quot; is configured, otherwise no external indices are updated.</p> <p>May be specified multiple times in rare cases where multiple external indices are configured.</p> </dd> 
<dt>--no-update-extindex</dt> 
<dd>Do not update the &quot;all&quot; external index by default. This negates all uses of &quot;-E&quot; / &quot;--update-extindex=&quot; on the command-line.</dd> 
<dt>--since=DATESTRING</dt> 
 
<dt>--after=DATESTRING</dt> 
 
<dt>--until=DATESTRING</dt> 
 
<dt>--before=DATESTRING</dt> 
<dd>Passed directly to <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) to limit changes for &quot;--reindex&quot;</dd>
</dl> <h2>FILES</h2>
<p>For v1 (ssoma) repositories described in <b>public-inbox-v1-format</b>(5). All public-inbox-specific files are contained within the &quot;$GIT_DIR/public-inbox/&quot; directory.</p>
<p>v2 inboxes are described in <b>public-inbox-v2-format</b>(5).</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>publicinbox.indexMaxSize</dt> 
<dd>Prevents indexing of messages larger than the specified size value. A single suffix modifier of &quot;k&quot;, &quot;m&quot; or &quot;g&quot; is supported, thus the value of &quot;1m&quot; to prevents indexing of messages larger than one megabyte. <p>This is useful for avoiding memory exhaustion in mirrors via git. It does not prevent <b>public-inbox-mda</b>(1) or <b>public-inbox-watch</b>(1) from importing (and indexing) a message.</p> <p>This option is only available in public-inbox 1.5 or later.</p> <p>Default: none</p> </dd> 
<dt>publicinbox.indexBatchSize</dt> 
<dd>Flushes changes to the filesystem and releases locks after indexing the given number of bytes. The default value of &quot;1m&quot; (one megabyte) is low to minimize memory use and reduce contention with parallel invocations of <b>public-inbox-mda</b>(1), <b>public-inbox-learn</b>(1), and <b>public-inbox-watch</b>(1). <p>Increase this value on powerful systems to improve throughput at the expense of memory use. The reduction of lock granularity may not be noticeable on fast systems. With SSDs, values above &quot;4m&quot; have little benefit.</p> <p>For <b>public-inbox-v2-format</b>(5) inboxes, this value is multiplied by the number of Xapian shards. Thus a typical v2 inbox with 3 shards will flush every 3 megabytes by default unless parallelism is disabled via &quot;--sequential-shard&quot; or &quot;--jobs=0&quot;.</p> <p>This influences memory usage of Xapian, but it is not exact. The actual memory used by Xapian and Perl has been observed in excess of 10x this value.</p> <p>This option is available in public-inbox 1.6 or later. public-inbox 1.5 and earlier used the current default, &quot;1m&quot;.</p> <p>Default: 1m (one megabyte)</p> </dd> 
<dt>publicinbox.indexSequentialShard</dt> 
<dd>For <b>public-inbox-v2-format</b>(5) inboxes, setting this to &quot;true&quot; allows indexing Xapian shards in multiple passes. This speeds up indexing on rotational storage with high seek latency by allowing individual shards to fit into the kernel page cache. <p>Using a higher-than-normal number of &quot;--jobs&quot; with <b>public-inbox-init</b>(1) may be required to ensure individual shards are small enough to fit into cache.</p> <p>Warning: interrupting &quot;public-inbox-index(1)&quot; while this option is in use may leave the search indices out-of-date with respect to SQLite databases. WWW and IMAP users may notice incomplete search results, but it is otherwise non-fatal. Using &quot;--reindex&quot; will bring everything back up-to-date.</p> <p>Available in public-inbox 1.6.0+.</p> <p>This is ignored on <b>public-inbox-v1-format</b>(5) inboxes.</p> <p>Default: false, shards are indexed in parallel</p> </dd> 
<dt>publicinbox.&lt;name&gt;.indexSequentialShard</dt> 
<dd>Identical to &quot;publicinbox.indexSequentialShard&quot;, but only affect the inbox matching &lt;name&gt;.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>Used to override the default &quot;~/.public-inbox/config&quot; value.</dd> 
<dt>XAPIAN_FLUSH_THRESHOLD</dt> 
<dd>The number of documents to update before committing changes to disk. This environment is handled directly by Xapian, refer to Xapian API documentation for more details. <p>For public-inbox 1.6 and later, use &quot;publicinbox.indexBatchSize&quot; instead.</p> <p>Setting &quot;XAPIAN_FLUSH_THRESHOLD&quot; or &quot;publicinbox.indexBatchSize&quot; for a large &quot;--reindex&quot; may cause <b>public-inbox-mda</b>(1), <b>public-inbox-learn</b>(1) and <b>public-inbox-watch</b>(1) tasks to wait long and unpredictable periods of time during &quot;--reindex&quot;.</p> <p>Default: none, uses &quot;publicinbox.indexBatchSize&quot;</p> </dd>
</dl> <h2>UPGRADING</h2>
<p>Occasionally, public-inbox will update it's schema version and require a full index by running this command.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p>Search::Xapian, DBD::SQLite, <b>public-inbox-extindex-format</b>(5)</p>
