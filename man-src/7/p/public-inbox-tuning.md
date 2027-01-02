---
title: "public-inbox-tuning(7)"
name: "public-inbox-tuning"
section: "7"
letter: "p"
url: "/docs/linux/man/7-public-inbox-tuning/"
description: "public-inbox-tuning – tuning public-inbox"
---

<p>public-inbox-tuning – tuning public-inbox</p> <h2>DESCRIPTION</h2>
<p>public-inbox intends to support a wide variety of hardware. While we strive to provide the best out-of-the-box performance possible, tuning knobs are an unfortunate necessity in some cases.</p>
<dl> 
<dt>1.</dt> 
<dd>New inboxes: public-inbox-init -V2</dd> 
<dt>2.</dt> 
<dd>Optional Inline::C use</dd> 
<dt>3.</dt> 
<dd>Performance on rotational hard disk drives</dd> 
<dt>4.</dt> 
<dd>Btrfs (and possibly other copy-on-write filesystems)</dd> 
<dt>5.</dt> 
<dd>Performance on solid state drives</dd> 
<dt>6.</dt> 
<dd>Read-only daemons</dd> 
<dt>7.</dt> 
<dd>Other OS tuning knobs</dd> 
<dt>8.</dt> 
<dd>Scalability to many inboxes</dd>
</dl> <h3>New inboxes: public-inbox-init -V2</h3>
<p>If you're starting a new inbox (and not mirroring an existing one), the -V2 requires DBD::SQLite, but is orders of magnitude more scalable than the original &quot;-V1&quot; format.</p> <h3>Optional Inline::C use</h3>
<p>Our optional use of Inline::C speeds up subprocess spawning from large daemon processes.</p>
<p>To enable Inline::C, either set the &quot;PERL_INLINE_DIRECTORY&quot; environment variable to point to a writable directory, or create &quot;~/.cache/public-inbox/inline-c&quot; for any user(s) running public-inbox processes.</p>
<p>If libgit2 development files are installed and Inline::C is enabled (described above), per-inbox &quot;git cat-file --batch&quot; processes are replaced with a single <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) process running &quot;PublicInbox::Gcf2::loop&quot; in read-only daemons. libgit2 use will be available in public-inbox 1.7.0+</p>
<p>More (optional) Inline::C use will be introduced in the future to lower memory use and improve scalability.</p>
<p>Note: Inline::C is required for <b>lei</b>(1), but not public-inbox-*</p> <h3>Performance on rotational hard disk drives</h3>
<p>Random I/O performance is poor on rotational HDDs. Xapian indexing performance degrades significantly as DBs grow larger than available RAM. Attempts to parallelize random I/O on HDDs leads to pathological slowdowns as inboxes grow.</p>
<p>While &quot;-V2&quot; introduced Xapian shards as a parallelization mechanism for SSDs; enabling &quot;publicInbox.indexSequentialShard&quot; repurposes sharding as mechanism to reduce the kernel page cache footprint when indexing on HDDs.</p>
<p>Initializing a mirror with a high &quot;--jobs&quot; count to create more shards (in &quot;-V2&quot; inboxes) will keep each shard smaller and reduce its kernel page cache footprint. Keep in mind excessive sharding imposes a performance penalty for read-only queries.</p>
<p>Users with large amounts of RAM are advised to set a large value for &quot;publicinbox.indexBatchSize&quot; as documented in <b>public-inbox-index</b>(1).</p>
<p>&quot;dm-crypt&quot; users on Linux 4.0+ are advised to try the &quot;--perf-same_cpu_crypt&quot; &quot;--perf-submit_from_crypt_cpus&quot; switches of <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) to reduce I/O contention from kernel workqueue threads.</p> <h3>Btrfs (and possibly other copy-on-write filesystems)</h3>
<p><b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5) performance degrades from fragmentation when using large databases and random writes. The Xapian + SQLite indices used by public-inbox are no exception to that.</p>
<p>public-inbox 1.6.0+ disables copy-on-write (CoW) on Xapian and SQLite indices on btrfs to achieve acceptable performance (even on SSD). Disabling copy-on-write also disables checksumming, thus &quot;raid1&quot; (or higher) configurations may be corrupt after unsafe shutdowns.</p>
<p>Fortunately, these SQLite and Xapian indices are designed to recoverable from git if missing.</p>
<p>Disabling CoW does not prevent all fragmentation. Large values of &quot;publicInbox.indexBatchSize&quot; also limit fragmentation during the initial index.</p>
<p>Avoid snapshotting subvolumes containing Xapian and/or SQLite indices. Snapshots use CoW despite our efforts to disable it, resulting in fragmentation.</p>
<p><b><a href="/docs/linux/man/8-filefrag/">filefrag</a></b>(8) can be used to monitor fragmentation, and &quot;btrfs filesystem defragment -fr $INBOX_DIR&quot; may be necessary.</p>
<p>Large filesystems benefit significantly from the &quot;space_cache=v2&quot; mount option documented in <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5).</p>
<p>Older, non-CoW filesystems are generally work well out-of-the-box for our Xapian and SQLite indices.</p> <h3>Performance on solid state drives</h3>
<p>While SSD read performance is generally good, SSD write performance degrades as the drive ages and/or gets full. Issuing &quot;TRIM&quot; commands via <b><a href="/docs/linux/man/8-fstrim/">fstrim</a></b>(8) or similar is required to sustain write performance.</p>
<p>Users of the Flash-Friendly File System F2FS &lt;https://en.wikipedia.org/wiki/F2FS&gt; may benefit from optimizations found in SQLite 3.21.0+. Benchmarks are greatly appreciated.</p> <h3>Read-only daemons</h3>
<p><b>public-inbox-httpd</b>(1), <b>public-inbox-imapd</b>(1), and <b>public-inbox-nntpd</b>(1) are all designed for C10K (or higher) levels of concurrency from a single process. SMP systems may use &quot;--worker-processes=NUM&quot; as documented in <b>public-inbox-daemon</b>(8) for parallelism.</p>
<p>The open file descriptor limit (&quot;RLIMIT_NOFILE&quot;, &quot;ulimit -n&quot; in <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), &quot;LimitNOFILE=&quot; in <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5)) may need to be raised to accommodate many concurrent clients.</p>
<p>Transport Layer Security (IMAPS, NNTPS, or via STARTTLS) significantly increases memory use of client sockets, sure to account for that in capacity planning.</p> <h3>Other OS tuning knobs</h3>
<p>Linux users: the &quot;sys.vm.max_map_count&quot; sysctl may need to be increased if handling thousands of inboxes (with <b>public-inbox-extindex</b>(1)) to avoid out-of-memory errors from git.</p>
<p>Other OSes may have similar tuning knobs (patches appreciated).</p> <h3>Scalability to many inboxes</h3>
<p><b>public-inbox-extindex</b>(1) allows any number of public-inboxes to share the same Xapian indices.</p>
<p>git 2.33+ startup time is orders-of-magnitude faster and uses less memory when dealing with thousands of alternates required for thousands of inboxes with <b>public-inbox-extindex</b>(1).</p>
<p>Frequent packing (via <b><a href="/docs/linux/man/1-git-gc/">git-gc</a></b>(1)) both improves performance and reduces the need to increase &quot;sys.vm.max_map_count&quot;.</p> <h2>CONTACT</h2>
<p>Feedback encouraged via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>Information for *BSDs and non-traditional filesystems especially welcome.</p>
<p>Our archives are hosted at &lt;https://public-inbox.org/meta/&gt;, &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;, and other places</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p>
