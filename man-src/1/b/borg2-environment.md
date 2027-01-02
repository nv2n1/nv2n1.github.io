---
title: "borg2-environment(1)"
name: "borg2-environment"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-environment/"
description: "borg-environment – Details regarding environment"
---

<p>borg-environment - Details regarding environment</p> <h2>DESCRIPTION</h2>
<p>Borg uses some environment variables for automation:</p> <dl> 
<dt><b>General:</b></dt> 

</dl> <dl> 
<dt><b>BORG_REPO</b></dt> 
<dd>When set, use the value to give the default repository location. Use this so you do not need to type <b>--repo /path/to/my/repo</b> all the time.</dd> 
<dt><b>BORG_OTHER_REPO</b></dt> 
<dd>Similar to BORG_REPO, but gives the default for <b>--other-repo</b>.</dd> 
<dt><b>BORG_PASSPHRASE (and BORG_NEW_PASSPHRASE, BORG_OTHER_PASSPHRASE)</b></dt> 
<dd>When set, use the value to answer the passphrase question for encrypted repositories. It is used when a passphrase is needed to access an encrypted repo as well as when a new passphrase should be initially set when initializing an encrypted repo. BORG_PASSPHRASE, BORG_PASSCOMMAND and BORG_PASSPHRASE_FD are mutually exclusive: if more than one of them is set, borg refuses to guess and aborts with &quot;More than one passphrase environment variable is set&quot;. The same applies to the <b>BORG_NEW_*</b> and <b>BORG_OTHER_*</b> variants (each of which is a separate, independent group). See also BORG_NEW_PASSPHRASE. borg removes the passphrase-related variables (BORG_PASSPHRASE, BORG_PASSCOMMAND, BORG_PASSPHRASE_FD and their <b>BORG_NEW_*</b> and <b>BORG_OTHER_*</b> variants) as well as BORGSTORE_REST_PASSWORD from the environment of the subprocesses it starts (like the command given in BORG_PASSCOMMAND, <b>--paths-from-command</b> / <b>--content-from-command</b> commands, tar filter commands and <b>borg with-lock</b> commands).</dd> 
<dt><b>BORG_PASSCOMMAND (and BORG_NEW_PASSCOMMAND, BORG_OTHER_PASSCOMMAND)</b></dt> 
<dd>When set, use the standard output of the command (trailing newlines are stripped) to answer the passphrase question for encrypted repositories. It is used when a passphrase is needed to access an encrypted repo as well as when a new passphrase should be initially set when initializing an encrypted repo. Note that the command is executed without a shell. So variables, like <b>$HOME</b> will work, but <b>~</b> won't. Mutually exclusive with BORG_PASSPHRASE and BORG_PASSPHRASE_FD, see there. See also BORG_NEW_PASSPHRASE.</dd> 
<dt><b>BORG_PASSPHRASE_FD (and BORG_NEW_PASSPHRASE_FD, BORG_OTHER_PASSPHRASE_FD)</b></dt> 
<dd>When set, specifies a file descriptor to read a passphrase from. Programs starting borg may choose to open an anonymous pipe and use it to pass a passphrase. This is safer than passing via BORG_PASSPHRASE, because on some systems (e.g. Linux) environment can be examined by other processes. Mutually exclusive with BORG_PASSPHRASE and BORG_PASSCOMMAND, see there.</dd> 
<dt><b>BORG_NEW_PASSPHRASE (and BORG_NEW_PASSCOMMAND, BORG_NEW_PASSPHRASE_FD)</b></dt> 
<dd>When set, use these to answer the passphrase question when a <b>new</b> passphrase is asked for: like BORG_PASSPHRASE, BORG_PASSCOMMAND and BORG_PASSPHRASE_FD, but for the new passphrase. The <b>BORG_NEW_*</b> group is checked first. If none of its variables is set, BORG_PASSPHRASE, BORG_PASSCOMMAND and BORG_PASSPHRASE_FD are checked (in that order). Main use case for this is to fully automate <b>borg key change-passphrase</b>.</dd> 
<dt><b>BORG_DISPLAY_PASSPHRASE</b></dt> 
<dd>When set, use the value to answer the &quot;display the passphrase for verification&quot; question when defining a new passphrase for encrypted repositories.</dd> 
<dt><b>BORG_DEBUG_PASSPHRASE</b></dt> 
<dd>When set to YES, display debugging information that includes passphrases used and passphrase related env vars set.</dd> 
<dt><b>BORG_EXIT_CODES</b></dt> 
<dd>When set to &quot;modern&quot;, the borg process will return more specific exit codes (rc). When set to &quot;legacy&quot;, the borg process will return rc 2 for all errors, 1 for all warnings, 0 for success. Default is &quot;modern&quot;.</dd> 
<dt><b>BORG_HOST_ID</b></dt> 
<dd>Borg usually computes a host id from the FQDN plus the results of <b>uuid.getnode()</b> (which usually returns a unique id based on the MAC address of the network interface. Except if that MAC happens to be all-zero - in that case it returns a random value, which is not what we want (because it kills automatic stale lock removal). So, if you have an all-zero MAC address or other reasons to better control the host id externally, just set this environment variable to a unique value. If all your FQDNs are unique, you can just use the FQDN. If not, use &lt;FQDN@uniqueid&gt;.</dd> 
<dt><b>BORG_HOSTNAME</b></dt> 
<dd>When set, use this value as the hostname (instead of the auto-detected one), e.g. to run borg on one host, but impersonate another host. This affects the hostname stored in newly created archives as well as the <b>{hostname}</b> placeholder.</dd> 
<dt><b>BORG_USERNAME</b></dt> 
<dd>When set, use this value as the username (instead of the auto-detected one), e.g. to run borg as one user, but impersonate another user. This affects the username stored in newly created archives as well as the <b>{user}</b> placeholder.</dd> 
<dt><b>BORG_LOCK_WAIT</b></dt> 
<dd>You can set the default value for the <b>--lock-wait</b> option with this, so you do not need to give it as a command line option.</dd> 
<dt><b>BORG_LOGGING_CONF</b></dt> 
<dd>When set, use the given filename as INI-style logging configuration (see &lt;https://docs.python.org/3/library/logging.config.html#configuration-file-format&gt;). A basic example conf can be found at <b>docs/misc/logging.conf</b>.</dd> 
<dt><b>BORG_RSH</b></dt> 
<dd>When set, use this command instead of <b>ssh</b>. This can be used to specify ssh options, such as a custom identity file <b>ssh -i /path/to/private/key</b>. See <b>man ssh</b> for other options. This is the replacement for the removed <b>--rsh CMD</b> command line option. borg also gives this to borgstore as <b>BORGSTORE_RSH</b>, except if that is already set.</dd> 
<dt><b>BORG_REMOTE_PATH</b></dt> 
<dd>When set, use the given path as borg executable on the remote (defaults to &quot;borg&quot; if unset). This is the replacement for the removed <b>--remote-path PATH</b> command line option.</dd> 
<dt><b>BORG_UNITS</b></dt> 
<dd>Determines how borg formats sizes in its human-readable output:</dd>
</dl> <ul> <li><b>si</b> (default): decimal units, e.g. <b>1.23 MB</b> (1kB = 1000B)</li> <li><b>iec</b>: binary units, e.g. <b>1.18 MiB</b> (1KiB = 1024B)</li> <li><b>raw</b>: exact byte counts, e.g. <b>1234567 B</b></li>
</ul>
<p>Use <b>raw</b> if you want to parse sizes with scripts (e.g. for monitoring), so you do not have to deal with scaled values and different units. Alternatively, use a command's <b>--json</b> output or, for the commands supporting <b>--format</b>, the size related format keys - sizes are given as byte counts there anyway.</p>
<p><b>BORG_UNITS=iec</b> is the replacement for the removed <b>BORG_IEC</b> environment variable (and for the <b>--iec</b> command line option removed before that).</p>
<dl> 
<dt><b>BORG_PROGRESS_FPS</b></dt> 
<dd>How often the <b>--progress</b> output is updated at most, in updates per second (default: 5). Fractional values are allowed, e.g. <b>BORG_PROGRESS_FPS=0.1</b> limits it to one update every 10 seconds. Lower values are useful when the output goes into a logfile rather than to an interactive terminal.</dd> 
<dt><b>BORG_SPINNER</b></dt> 
<dd>Controls the spinner borg animates on a terminal while doing work of unknown duration:</dd>
</dl> <ul> <li>unset (default): animate, using Unicode frames if the terminal can display them</li> <li><b>ascii</b>: animate, but only use ASCII frames (<b>|/-\</b>)</li> <li><b>off</b>: do not animate, only output the messages next to the spinner</li>
</ul>
<p>The spinner is animated only on an interactive terminal anyway (and never with <b>--log-json</b>), and its colour follows the usual <b>NO_COLOR</b> and <b>COLORTERM</b> conventions. See also <b>BORG_PROGRESS_FPS</b>: it also gives the spinner its frame rate.</p>
<dl> 
<dt><b>BORG_DEBUG_PROFILE</b></dt> 
<dd>When set to a filename, write an execution profile in Borg format into that file (see <i>debugging</i>). If the filename ends with <b>.pyprof</b>, a Python-compatible profile is written instead. This is the replacement for the removed <b>--debug-profile</b> command line option. Note: every borg invocation writes the profile, so unset it again when you are done.</dd> 
<dt><b>BORG_REPO_PERMISSIONS</b></dt> 
<dd>Set repository permissions, see also: <i>borg_serve</i></dd> 
<dt><b>BORG_FILES_CACHE_SUFFIX</b></dt> 
<dd>When set to a value at least one character long, instructs borg to use a specifically named (based on the suffix) alternative files cache. This can be used to avoid loading and saving cache entries for backup sources other than the current sources.</dd> 
<dt><b>BORG_FILES_CACHE_TTL</b></dt> 
<dd>When set to a numeric value, this determines the maximum &quot;time to live&quot; for the files cache entries (default: 2). The files cache is used to determine quickly whether a file is unchanged.</dd> 
<dt><b>BORG_STORE_CACHE</b></dt> 
<dd>When set, borg keeps a local writethrough cache of the repository's <b>packs/</b> namespace: on a cache miss the whole pack is fetched once and later reads of the objects inside that pack are served from the cache. Use this for slow or high-latency repositories. Set it to <b>1</b> to use <b>$BORG_CACHE_DIR/storecache</b>, or to a directory path to use that directory (it is created if it does not exist). Packs are named by content hash, so one cache directory can safely hold packs of multiple repositories. If it is not set, no such caching happens.</dd> 
<dt><b>BORG_PACK_CACHE_SIZE</b></dt> 
<dd>When set to a numeric value, limit the pack cache to that many bytes. Only has an effect if BORG_STORE_CACHE is set.</dd> 
<dt><b>BORG_PACK_MAX_SIZE</b></dt> 
<dd>When set to a numeric value, cap packs (the repository objects that batch up many chunks, see the internals documentation about pack files) at that many bytes instead of the default of 50000000. Smaller packs mean more (but smaller) repository objects and more fine-grained uploads; bigger packs mean fewer objects and fewer stores.</dd> 
<dt><b>BORG_PACK_MAX_COUNT</b></dt> 
<dd>When set to a numeric value, cap packs at that many objects per pack. If BORG_PACK_MAX_SIZE is not also set, packs are then bound by count only.</dd> 
<dt><b>BORG_PACK_ASYNC</b></dt> 
<dd>When set to <b>no</b>, disable the background thread that stores a finished pack while the next one is being assembled, and store packs synchronously instead. This is mainly a debugging aid.</dd> 
<dt><b>BORG_PACK_TRACE</b></dt> 
<dd>When set to <b>yes</b>, print one-character lifecycle markers of the background pack store-thread to stderr (<b>&lt;</b> thread started, <b>H</b> hashing starts, <b>S</b> storing starts, <b>&gt;</b> thread finished). This is a debugging aid to visualize how pack stores overlap with the assembly of the next pack.</dd> 
<dt><b>BORG_ASSERT_ID</b></dt> 
<dd>Comma-separated list of the places where borg shall verify that a chunk's content matches its chunk id (<b>chunkid == id_hash(content)</b>) after decrypting and decompressing it. Verifying costs a full hash pass over everything that is read at such a place. <p>Default (variable not set):</p> </dd>
</dl> 
<pre>BORG_ASSERT_ID=repair,transfer,rechunk
</pre>
<p>These are the place names that can be listed:</p> <dl> 
<dt><b>read</b></dt> 
<dd>Every read that decompresses a chunk: <b>borg extract</b>, <b>borg mount</b>, <b>borg export-tar</b>, <b>borg diff</b>, ... This is by far the most data borg reads, so this place is <b>not</b> in the default, see the explanation below.</dd> 
<dt><b>repair</b></dt> 
<dd><b>borg check --repair</b>. It rebuilds archives from the item metadata stream it reads, re-packing it into new chunks with freshly computed ids, and it recreates manifest and archives directory entries from what it reads.</dd> 
<dt><b>transfer</b></dt> 
<dd><b>borg transfer</b>, for everything it reads from the source repository. Transferring re-anchors the content in another repository, which is a trust boundary.</dd> 
<dt><b>rechunk</b></dt> 
<dd><b>borg recreate --chunker-params ...</b>, i.e. re-chunking reads. Re-chunking computes new chunk ids from the content it reads, so a violation would not be noticeable any more afterwards. (Re-chunking in <b>borg transfer</b> is covered by <b>transfer</b>.)</dd>
</dl>
<p>An unknown place name is an error. An empty value (<b>BORG_ASSERT_ID=</b>) verifies at none of these places, but still where borg always verifies (see below).</p>
<p>Why <b>read</b> is not in the default: the envelope already authenticates every read - the AEAD tag for the encrypted ciphersuites, the MAC for the (unencrypted) <b>authenticated-*</b> modes - and the chunk id is part of what that tag is computed over. So a successful decryption resp. tag check already proves that a holder of the borg key deliberately stored exactly this payload for exactly this chunk id, and a malicious or buggy <b>repository</b> can not swap, splice or substitute objects, whether the id is verified on read or not. What the id check adds is the detection of chunks whose content does not match their id, which only a malicious or compromised <b>borg client that had</b> <b>your borg key</b> could have written (e.g. to poison future deduplication). If that is in your threat model - e.g. because some machines writing into the repository are not fully trusted - add <b>read</b> to the list:</p> 
<pre>BORG_ASSERT_ID=read,repair,transfer,rechunk
</pre>
<p>Otherwise, running <b>borg check --verify-data</b> periodically is recommended: it is the audit that re-certifies the invariant for all chunks in the background, instead of on every read.</p>
<p>Independent of this variable, borg always verifies the chunk id:</p> <ul> <li>in <b>borg check --verify-data</b>. That audit is what makes not verifying elsewhere defensible, so it is not configurable (there is no <b>verify_data</b> place name).</li> <li>when reading borg 1.x repositories (<b>borg transfer --from-borg1</b>): their envelope does not cover the chunk id, so the id check is not optional there.</li>
</ul>
<dl> 
<dt><b>BORG_BLAKE3_MT_THRESHOLD</b></dt> 
<dd>When set to a numeric value, chunks of at least that many KiB get their id computed by multi-threaded BLAKE3, smaller ones single-threaded (default: 256, i.e. 256KiB). Only relevant for repositories using <b>--id-hash blake3</b>. Multi-threading only pays off for big enough chunks and the break-even point depends on the machine's core count, so the default is deliberately conservative. Run <b>scripts/blake3-optimize-mt-threshold.py</b> to measure the best value for your machine - it sweeps input sizes, prints the recommended threshold and the command to set it, and can optionally show a chart of the measurements in your browser (<b>--html --open</b>). 0 means &quot;always multi-threaded&quot;, a very large value effectively disables multi-threading.</dd> 
<dt><b>BORG_ZSTD_MT_WORKERS</b></dt> 
<dd>When set to a numeric value, use that many threads to zstd-compress a single chunk (default: the cpu count, but at most 4). If it is unset or empty, the default is used. 0 or 1 means single-threaded compression. Only relevant when compressing with <b>zstd</b>. Chunks below 768KiB are always compressed single-threaded: libzstd will not use a compression job smaller than 512KiB, so a small chunk gets split very unevenly and multi-threading it would be slower than not doing it at all. The default is capped at 4 because a chunk of the size the default chunker aims at (2MiB) splits into just 4 such jobs: threads beyond that get (nearly) no work, but the whole thread pool is created again for every chunk. Measured on a 12-core machine, 4 threads beat 12 on every test corpus at the default <b>zstd,-4</b> (+13% .. +37%). Raising the value only pays off if you configured the chunker for much bigger chunks. <b>borg export-tar</b> compresses one long stream instead of separate chunks and always defaults to the cpu count. Multi-threading trades a little compression ratio for speed (measured at <b>zstd,3</b>: +0.05% archive size for 1MiB chunks, +0.64% for 8MiB ones, more at higher levels), and it uses more cpu time in total to reduce the wallclock time. Set it to 1 if you would rather have the smaller archive, or if borg has to share the cpu with other work. Single-threaded can even be faster on data zstd races through anyway, e.g. already-compressed/incompressible data or long-repeat data like VM images.</dd> 
<dt><b>BORG_FASTCDC_KERNEL / BORG_BUZHASH64_KERNEL</b></dt> 
<dd>Select the scan kernel the <b>fastcdc</b> / <b>buzhash64</b> chunker uses. Accepted values are <b>avx512</b>, <b>avx2</b>, <b>neon</b>, <b>blockwise</b> and <b>scalar</b>. The default is whichever benchmarked fastest for the architecture: <b>scalar</b> (the plain sequential loop) on x86-64, where the compiler folds the rolling hash update into one or two instructions and thereby beats the vector kernels; on aarch64 <b>neon</b> for <b>fastcdc</b> and <b>blockwise</b> for <b>buzhash64</b>, whose NEON kernel loses to the portable multi-lane C kernel there. Other architectures get <b>blockwise</b>. All kernels chunk identically - same cut points, same chunk ids - and differ only in speed, so this is safe to change at any time, also for an existing repository. Which kernel is fastest is not predictable from the instruction set: it depends on the cpu and on the compiler that built borg, and the sequential loop wins on some machines. Measure on your own hardware with <b>borg benchmark cpu --chunking</b> before overriding the default. <b>avx512</b> and <b>avx2</b> exist only on x86-64, <b>neon</b> only on aarch64, and only if the compiler that built borg supported them; <b>scalar</b> and <b>blockwise</b> are portable C and always available. Requesting a kernel that this build or this cpu cannot run is an error rather than a silent fallback, so a benchmark can not accidentally measure a different kernel. <b>borg create --debug</b> logs the chunker and the kernel it was created with.</dd> 
<dt><b>BORG_AES_CHUNKER_KERNEL</b></dt> 
<dd>Select the scan kernel used by the AES based chunkers - one variable for all three of <b>toeplitz-aes</b>, <b>rabin-aes</b> and <b>goldilocks-aes</b>. Accepted values are <b>vaes</b>, <b>aes-ni</b>, <b>aes-arm64</b> and <b>evp</b>. Unlike the chunker kernels above, wider is simply faster here, so the default is the best path this build and cpu offer: <b>vaes</b>, else <b>aes-ni</b> on x86-64, <b>aes-arm64</b> on aarch64, and <b>evp</b> (the portable OpenSSL path) where there is no AES hardware path. As with the chunker kernels above, all of them chunk identically and differ only in speed, and a kernel that can not run here is an error rather than a silent fallback. <b>vaes</b> and <b>aes-ni</b> exist only on x86-64, <b>aes-arm64</b> only on aarch64. <b>vaes</b> additionally needs a compiler that knows it (gcc &gt;= 11 / clang &gt;= 14), so a cpu supporting VAES is not by itself enough to have that kernel available.</dd> 
<dt><b>BORG_SHOW_SYSINFO</b></dt> 
<dd>When set to no (default: yes), system information (like OS, Python version, ...) in exceptions is not shown. Please only use for good reasons as it makes issues harder to analyze.</dd> 
<dt><b>BORG_MSGPACK_VERSION_CHECK</b></dt> 
<dd>Controls whether Borg checks the <b>msgpack</b> version. The default is <b>yes</b> (strict check). Set to <b>no</b> to disable the version check and allow any installed <b>msgpack</b> version. Use this at your own risk; malfunctioning or incompatible <b>msgpack</b> versions may cause subtle bugs or repository data corruption.</dd> 
<dt><b>BORG_FUSE_IMPL</b></dt> 
<dd>Choose the low-level FUSE implementation borg shall use for <b>borg mount</b>. This is a comma-separated list of implementation names, they are tried in the given order, e.g.:</dd>
</dl> <ul> <li><b>mfusepy,pyfuse3,llfuse</b>: default, first try to load mfusepy, then pyfuse3, then llfuse.</li> <li><b>llfuse,pyfuse3</b>: first try to load llfuse, then try to load pyfuse3.</li> <li><b>mfusepy</b>: only try to load mfusepy</li> <li><b>pyfuse3</b>: only try to load pyfuse3</li> <li><b>llfuse</b>: only try to load llfuse</li> <li><b>none</b>: do not try to load an implementation</li>
</ul>
<dl> 
<dt><b>BORG_MOUNT_DATA_CACHE_ENTRIES</b></dt> 
<dd>Number of decrypted file content chunks <b>borg mount</b> and <b>borg webdav</b> keep in an in-memory cache, so that the many small, sequential reads a mounted file system does for a big file do not re-fetch and re-decrypt the same chunk over and over (default: the cpu count). Additional memory usage can be up to the chunk size times this number.</dd> 
<dt><b>BORG_SELFTEST</b></dt> 
<dd>This can be used to influence borg's built-in self-tests. The default is to execute the tests at the beginning of each borg command invocation. <p>BORG_SELFTEST=disabled can be used to switch off the tests and rather save some time. Disabling is not recommended for normal borg users, but large scale borg storage providers can use this to optimize production servers after at least doing a one-time test borg (with self-tests not disabled) when installing or upgrading machines/OS/Borg.</p> </dd> 
<dt><b>BORG_WORKAROUNDS</b></dt> 
<dd>A list of comma-separated strings that trigger workarounds in borg, e.g. to work around bugs in other software. <p>Currently known strings are:</p> </dd>
</dl> <dl> 
<dt><b>basesyncfile</b></dt> 
<dd>Use the more simple BaseSyncFile code to avoid issues with sync_file_range. You might need this to run borg on WSL (Windows Subsystem for Linux) or in systemd.nspawn containers on some architectures (e.g. ARM). Using this does not affect data safety, but might result in a more bursty write-to-disk behavior (not continuously streaming to disk).</dd> 
<dt><b>retry_erofs</b></dt> 
<dd>Retry opening a file without O_NOATIME if opening a file with O_NOATIME caused EROFS. You will need this to make archives from volume shadow copies in WSL1 (Windows Subsystem for Linux 1).</dd> 
<dt><b>authenticated_no_key</b></dt> 
<dd>Work around a lost passphrase or a lost borg key for an <b>authenticated-*</b> mode repository (these are only authenticated, but not encrypted). If a borg key is found - an object below <b>keys/</b> in the repository (repokey) resp. a key file in the keys directory (keyfile) - it is not unlocked, so the passphrase does not matter. If no borg key is found at all, borg proceeds anyway, without any key material. <p>Without the key, borg can not verify anything that needs it: neither the authentication tag of the repository objects nor the chunk ids. It therefore reads the repository <b>unverified</b> - a corrupted or tampered repository will not be detected.</p> <p>This workaround is <b>only</b> for emergencies and <b>only</b> to extract data from an affected repository (read-only access):</p> </dd>
</dl> 
<pre>BORG_WORKAROUNDS=authenticated_no_key borg extract --repo repo archive
</pre>
<p>After you have extracted all data you need, you MUST delete the repository:</p> 
<pre>BORG_WORKAROUNDS=authenticated_no_key borg repo-delete --repo repo
</pre>
<p>Now you can create a fresh repository with <b>borg repo-create</b>. Make sure you do not use the workaround any more.</p>
<dl> 
<dt><b>Output formatting:</b></dt> 

</dl> <dl> 
<dt><b>BORG_CHECK_FORMAT</b></dt> 
<dd>Giving the default value for <b>borg check --format=X</b>.</dd> 
<dt><b>BORG_DIFF_FORMAT</b></dt> 
<dd>Giving the default value for <b>borg diff --format=X</b>. Note: <b>borg diff --content-only</b> uses its own format and ignores this.</dd> 
<dt><b>BORG_FIND_FORMAT</b></dt> 
<dd>Giving the default value for <b>borg find --format=X</b>.</dd> 
<dt><b>BORG_LIST_FORMAT</b></dt> 
<dd>Giving the default value for <b>borg list --format=X</b>.</dd> 
<dt><b>BORG_REPO_LIST_FORMAT</b></dt> 
<dd>Giving the default value for <b>borg repo-list --format=X</b>.</dd> 
<dt><b>BORG_PRUNE_FORMAT</b></dt> 
<dd>Giving the default value for <b>borg prune --format=X</b>.</dd> 
<dt><b>BORG_MOUNT_ARCHIVE_DIR_FORMAT</b></dt> 
<dd>Giving the format of the archive directory names when <b>borg mount</b> or <b>borg webdav</b> show a whole repository, default: <b>{name}</b>. The placeholders are the ones of <b>borg repo-list --format</b>; names that are not unique get <b>-{id:.8}</b> appended. See <b>borg mount --help</b>.</dd> 
<dt><b>BORG_JSON_INDENT</b></dt> 
<dd>Indentation of the <b>--json</b> output (default: <b>4</b>). A number gives that many spaces per nesting level (<b>0</b> still puts every item on its own line), <b>none</b> gives compact single-line JSON, and any other value is used as the literal indent string (e.g. a tab or the empty string).</dd>
</dl>
<dl> 
<dt><b>Some automatic &quot;answerers&quot; (if set, they automatically answer confirmation questions):</b></dt> 

</dl> <dl> 
<dt><b>BORG_UNKNOWN_UNENCRYPTED_REPO_ACCESS_IS_OK=no (or =yes)</b></dt> 
<dd>For &quot;Warning: Attempting to access a previously unknown unencrypted repository&quot;</dd> 
<dt><b>BORG_RELOCATED_REPO_ACCESS_IS_OK=no (or =yes)</b></dt> 
<dd>For &quot;Warning: The repository at location ... was previously located at ...&quot;</dd> 
<dt><b>BORG_CHECK_I_KNOW_WHAT_I_AM_DOING=NO (or =YES)</b></dt> 
<dd>For &quot;This is a potentially dangerous function...&quot; (check --repair)</dd> 
<dt><b>BORG_DELETE_I_KNOW_WHAT_I_AM_DOING=NO (or =YES)</b></dt> 
<dd>For &quot;You requested to DELETE the repository completely <i>including</i> all archives it contains:&quot;</dd>
</dl>
<p>Note: answers are case sensitive. setting an invalid answer value might either give the default answer or ask you interactively, depending on whether retries are allowed (they by default are allowed). So please test your scripts interactively before making them a non-interactive script.</p>
<dl> 
<dt><b>Directories and files:</b></dt> 
<dd>Borg 2 uses the platformdirs library (&lt;https://pypi.org/project/platformdirs/&gt;) to determine default directory locations. This means that default paths are <b>platform-specific</b>:</dd>
</dl> <ul> <li>Linux: XDG Base Directory Specification paths are used (e.g. <b>~/.config/borg</b>, <b>~/.cache/borg</b>, <b>~/.local/share/borg</b>). <b>XDG_*</b> environment variables are honoured (see &lt;https://specifications.freedesktop.org/basedir/latest/&gt;).</li> <li>macOS: native macOS directories are used by default (e.g. <b>~/Library/Application Support/borg</b>, <b>~/Library/Caches/borg</b>). <b>XDG_*</b> environment variables are honoured if set.</li> <li>Windows: native Windows AppData directories are used. The configuration (including the keys) is stored in the roaming profile (<b>C:\Users\&lt;user&gt;\AppData\Roaming\borg</b>), so it follows the user in domain environments. Machine-specific data, cache and runtime files stay in the local (non-roaming) AppData (<b>C:\Users\&lt;user&gt;\AppData\Local\borg</b>). <b>XDG_*</b> environment variables are <b>not</b> honoured.</li>
</ul>
<p>On all platforms, you can override each directory individually using the specific environment variables described below. You can also set <b>BORG_BASE_DIR</b> to force borg to use <b>BORG_BASE_DIR/.config/borg</b>, <b>BORG_BASE_DIR/.cache/borg</b>, etc., regardless of the platform.</p>
<p>Default directory locations by platform (when no <b>BORG_*</b> environment variables are set):</p> 
<pre>Directory  Linux                 macOS                                 Windows
Config     ~/.config/borg        ~/Library/Application Support/borg    %APPDATA%\borg
Cache      ~/.cache/borg         ~/Library/Caches/borg                 %LOCALAPPDATA%\borg\Cache
Data       ~/.local/share/borg   ~/Library/Application Support/borg    %LOCALAPPDATA%\borg
Runtime    /run/user/&lt;uid&gt;/borg  ~/Library/Caches/TemporaryItems/borg  %LOCALAPPDATA%\Temp\borg
Keys       &lt;config_dir&gt;/keys     &lt;config_dir&gt;/keys                     &lt;config_dir&gt;\keys
Security   &lt;data_dir&gt;/security   &lt;data_dir&gt;/security                   &lt;data_dir&gt;\security
</pre>

<dl> 
<dt><b>BORG_BASE_DIR</b></dt> 
<dd>Not set by default - then the platform-specific directories shown in the table above are used. If you want to move all borg-specific folders to a custom path at once, all you need to do is to modify <b>BORG_BASE_DIR</b>: the other paths for cache, config etc. will adapt accordingly (assuming you didn't set them to a different custom value).</dd> 
<dt><b>BORG_CACHE_DIR</b></dt> 
<dd>Defaults to the platform-specific cache directory (see table above). If <b>BORG_BASE_DIR</b> is set, defaults to <b>$BORG_BASE_DIR/.cache/borg</b>. On Linux and macOS, <b>XDG_CACHE_HOME</b> is also honoured if <b>BORG_BASE_DIR</b> is not set. This directory contains the local cache and might need a lot of space for dealing with big repositories. Make sure you're aware of the associated security aspects of the cache location: <i>cache_security</i></dd> 
<dt><b>BORG_CONFIG_DIR</b></dt> 
<dd>Defaults to the platform-specific config directory (see table above). If <b>BORG_BASE_DIR</b> is set, defaults to <b>$BORG_BASE_DIR/.config/borg</b>. On Linux and macOS, <b>XDG_CONFIG_HOME</b> is also honoured if <b>BORG_BASE_DIR</b> is not set. This directory contains all borg configuration directories, see the FAQ for a security advisory about the data in this directory: <i>home_config_borg</i></dd> 
<dt><b>BORG_DATA_DIR</b></dt> 
<dd>Defaults to the platform-specific data directory (see table above). If <b>BORG_BASE_DIR</b> is set, defaults to <b>$BORG_BASE_DIR/.local/share/borg</b>. On Linux and macOS, <b>XDG_DATA_HOME</b> is also honoured if <b>BORG_BASE_DIR</b> is not set. This directory contains all borg data directories, see the FAQ for a security advisory about the data in this directory: <i>home_data_borg</i></dd> 
<dt><b>BORG_RUNTIME_DIR</b></dt> 
<dd>Defaults to the platform-specific runtime directory (see table above). If <b>BORG_BASE_DIR</b> is set, defaults to <b>$BORG_BASE_DIR/.cache/borg</b>. On Linux and macOS, <b>XDG_RUNTIME_DIR</b> is also honoured if <b>BORG_BASE_DIR</b> is not set. This directory contains borg runtime files, like e.g. the socket file.</dd> 
<dt><b>BORG_SECURITY_DIR</b></dt> 
<dd>Defaults to <b>$BORG_DATA_DIR/security</b>. This directory contains security relevant data.</dd> 
<dt><b>BORG_KEYS_DIR</b></dt> 
<dd>Defaults to <b>$BORG_CONFIG_DIR/keys</b>. This directory contains keys for encrypted repositories.</dd> 
<dt><b>BORG_KEY_FILE</b></dt> 
<dd>When set, use the given path as repository key file. Please note that this is only for rather special applications that externally fully manage the key files:</dd>
</dl> <ul> <li>this setting only applies to the keyfile modes (not to the repokey modes).</li> <li>using a full, absolute path to the key file is recommended.</li> <li>all directories in the given path must exist.</li> <li>this setting forces borg to use the key file at the given location.</li> <li>the key file must either exist (for most commands) or will be created (<b>borg repo-create</b>).</li> <li>you need to give a different path for different repositories.</li> <li>you need to point to the correct key file matching the repository the command will operate on.</li>
</ul>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>This is where temporary files are stored (might need a lot of temporary space for some operations), see &lt;https://docs.python.org/3/library/tempfile.html#tempfile.gettempdir&gt; for details.</dd>
</dl>
<dl> 
<dt><b>Building:</b></dt> 
<dd>These are only read by <b>setup.py</b> while building borg's C extensions. Each <b>BORG_*_PREFIX</b> variable names the install prefix of a library that borg links against: if it is set, <b>$PREFIX/include</b> and <b>$PREFIX/lib</b> are used unconditionally. If it is not set, the library is located via pkg-config, and if that does not find it either, the build fails - there is no bundled fallback implementation.</dd>
</dl> <dl> 
<dt><b>BORG_OPENSSL_PREFIX</b></dt> 
<dd>Prefix of the OpenSSL installation to build libcrypto against. On Windows, the libraries are expected in <b>$PREFIX</b> itself rather than in <b>$PREFIX/lib</b>. On OpenBSD, this defaults to <b>/usr/local</b>, pkg-config is not used and libcrypto is linked statically (borg needs AES-OCB via the EVP API, which LibreSSL does not have).</dd> 
<dt><b>BORG_OPENSSL_NAME</b></dt> 
<dd>OpenBSD only: the OpenSSL flavour to use, i.e. the <b>include/</b> and <b>lib/</b> subdirectory name below <b>BORG_OPENSSL_PREFIX</b> (default: <b>eopenssl35</b>).</dd> 
<dt><b>BORG_LIBLZ4_PREFIX</b></dt> 
<dd>Prefix of the liblz4 installation to build against.</dd> 
<dt><b>BORG_LIBACL_PREFIX</b></dt> 
<dd>Linux only: prefix of the libacl installation to build against.</dd>
</dl>
<dl> 
<dt><b>Automatic option environment variables:</b></dt> 
<dd>Borg uses jsonargparse (&lt;https://jsonargparse.readthedocs.io/&gt;) with <b>default_env=True</b>, which means that every command-line option can also be set via an environment variable. <p>The environment variable name is derived from the program name (<b>borg</b>), the subcommand (if any), and the option name, all converted to uppercase with dashes replaced by underscores.</p> <p>For <b>top-level options</b> (not specific to a subcommand), the pattern is:</p> </dd>
</dl> 
<pre>BORG_&lt;OPTION&gt;
</pre>
<p>For example, <b>--lock-wait</b> can be set via <b>BORG_LOCK_WAIT</b>.</p>
<p>For <b>subcommand options</b>, the subcommand and option are separated by a double underscore:</p> 
<pre>BORG_&lt;SUBCOMMAND&gt;__&lt;OPTION&gt;
</pre>
<p>For example, <b>borg create --comment</b> can be set via <b>BORG_CREATE__COMMENT</b>.</p><p>Please note:</p> <ul> <li>Be very careful when using the &quot;yes&quot; sayers, the warnings with prompt exist for your / your data's security/safety.</li> <li>Also be very careful when putting your passphrase into a script, make sure it has appropriate file permissions (e.g. mode 600, root:root).</li>
</ul><h2>Author</h2>
<p>The Borg Collective</p>
