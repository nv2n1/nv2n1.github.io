---
title: "borg2-transfer(1)"
name: "borg2-transfer"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-transfer/"
description: "borg-transfer – archives transfer from other repository, optionally upgrade data format"
---

<p>borg-transfer - archives transfer from other repository, optionally upgrade data format</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] transfer [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command transfers archives from one repository to another repository. Optionally, it can also upgrade the transferred data. Optionally, it can also recompress the transferred data. Optionally, it can also re-chunk the transferred data using different chunker parameters.</p>
<p>It is easiest (and fastest) to give <b>--compression=COMPRESSION --recompress=never</b> using the same COMPRESSION mode as in the SRC_REPO - borg will use that COMPRESSION for metadata (in any case) and keep data compressed &quot;as is&quot; (saves time as no data compression is needed).</p>
<p>If you want to globally change compression while transferring archives to the DST_REPO, give <b>--compression=WANTED_COMPRESSION --recompress=always</b>.</p>
<p>The default is to transfer all archives.</p>
<p>You could use the misc. archive filter options to limit which archives it will transfer, e.g. using the <b>-a</b> option. This is recommended for big repositories with multiple data sets to keep the runtime per invocation lower.</p> <h3>Incremental transfer</h3>
<p>Transfer only copies what is missing in the DST_REPO, so you can run the same command repeatedly (e.g. from a cron job) to keep DST_REPO up to date - each run will only transfer what was added to SRC_REPO since the previous run.</p>
<p>This works on two levels:</p> <ul> <li>archive level: if the DST_REPO already has an archive with the same name and timestamp (or the same name and archive ID), that archive is skipped and borg prints &quot;archive is already present in destination repo, skipping.&quot;.</li> <li>chunk level: for archives that are copied, only the chunks not yet present in the DST_REPO are read from the SRC_REPO and stored - deduplication works against everything transferred before.</li>
</ul><p>The archive filter options can be used as usual, so multiple invocations with different filters are fine, e.g.:</p> 
<pre>borg --repo=DST_REPO transfer --other-repo=SRC_REPO -a 'sh:daily-*'
borg --repo=DST_REPO transfer --other-repo=SRC_REPO -a 'sh:myserver-*'
</pre>
<p>Some things to keep in mind:</p> <ul> <li>Interrupting a transfer is safe: an archive only becomes visible in the DST_REPO after it was copied completely, so an interrupted archive is simply transferred again by the next run. The chunks stored by the interrupted run are reused, so the retry is cheap - unless you run <b>borg compact</b> on the DST_REPO in between, which would remove the chunks that are not (yet) referenced by an archive.</li> <li>Transfer only adds archives, it never deletes any. If you want old archives to expire in the DST_REPO, run <b>borg prune</b> (and <b>borg compact</b>) against the DST_REPO separately.</li>
</ul><h3>General purpose archive transfer</h3>
<p>Transfer borg2 archives into a related other borg2 repository:</p> 
<pre># create a related DST_REPO (reusing key material from SRC_REPO), so that
# chunking and chunk id generation will work in the same way as before.
borg --repo=DST_REPO repo-create --encryption=DST_ENC --other-repo=SRC_REPO
# transfer archives from SRC_REPO to DST_REPO
borg --repo=DST_REPO transfer --other-repo=SRC_REPO --dry-run  # check what it would do
borg --repo=DST_REPO transfer --other-repo=SRC_REPO            # do it!
borg --repo=DST_REPO transfer --other-repo=SRC_REPO --dry-run  # check! anything left?
</pre>
<h3>Data migration / upgrade from Borg 1.x</h3>
<p>To migrate your Borg 1.x archives into a related, new Borg 2 repository, usage is quite similar to the above, but you need the <b>--from-borg1</b> option:</p> 
<pre>borg --repo=DST_REPO repo-create --encryption=DST_ENC --other-repo=SRC_REPO --from-borg1
# to continue using lz4 compression as you did in SRC_REPO:
borg --repo=DST_REPO transfer --other-repo=SRC_REPO --from-borg1 \
     --compression=lz4 --recompress=never
# alternatively, to recompress everything to zstd,3:
borg --repo=DST_REPO transfer --other-repo=SRC_REPO --from-borg1 \
     --compression=zstd,3 --recompress=always
# to re-chunk using different chunker parameters:
borg --repo=DST_REPO transfer --other-repo=SRC_REPO \
     --chunker-params=buzhash,19,23,21,4095
</pre>
<h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not change repository, just check</dd> 
<dt><b>--other-repo</b><i> SRC_REPOSITORY</i></dt> 
<dd>transfer archives from the other repository</dd> 
<dt><b>--from-borg1</b></dt> 
<dd>other repository is borg 1.x</dd> 
<dt><b>--upgrader</b><i> UPGRADER</i></dt> 
<dd>use the upgrader to convert transferred data (default: no conversion)</dd> 
<dt><b>-C</b><i> COMPRESSION,<b></b></i><b><b> --compression</b></b><i><b> COMPRESSION</b></i></dt> 
<dd>select compression algorithm, see the output of the &quot;borg help compression&quot; command for details. Default: the repository default (see borg repo-create), else lz4.</dd> 
<dt><b>--recompress</b><i> MODE</i></dt> 
<dd>recompress data chunks according to <i>MODE</i> and <b>--compression</b>. Possible modes are <i>always</i>: recompress unconditionally; and <i>never</i>: do not recompress (faster: re-uses compressed data chunks w/o change).If no MODE is given, <i>always</i> will be used. Not passing --recompress is equivalent to &quot;--recompress never&quot;.</dd> 
<dt><b>--chunker-params</b><i> PARAMS</i></dt> 
<dd>rechunk using given chunker parameters: buzhash,CHUNK_MIN_EXP,CHUNK_MAX_EXP,HASH_MASK_BITS,WINDOW_SIZE or buzhash64,CHUNK_MIN_EXP,CHUNK_MAX_EXP,HASH_MASK_BITS,WINDOW_SIZE,NC_LEVEL or fastcdc,CHUNK_MIN_EXP,CHUNK_MAX_EXP,HASH_MASK_BITS,NC_LEVEL or <i>default</i> to use the repository default (see borg repo-create), else the built-in chunker defaults. default: do not rechunk</dd>
</dl><h3>Archive filters</h3> <dl> 
<dt><b>-a</b><i> PATTERN,<b></b></i><b><b> --match-archives</b></b><i><b> PATTERN</b></i></dt> 
<dd>only consider archives matching all patterns. See &quot;borg help match-archives&quot;.</dd> 
<dt><b>--sort-by</b><i> KEYS</i></dt> 
<dd>Comma-separated list of sorting keys; valid keys are: timestamp, archive, name, id, tags, host, user; default is: timestamp</dd> 
<dt><b>--first</b><i> N</i></dt> 
<dd>consider the first N archives after other filters are applied</dd> 
<dt><b>--last</b><i> N</i></dt> 
<dd>consider the last N archives after other filters are applied</dd> 
<dt><b>--oldest</b><i> TIMESPAN</i></dt> 
<dd>consider archives between the oldest archive's timestamp and (oldest + TIMESPAN), e.g., 7d or 12m.</dd> 
<dt><b>--newest</b><i> TIMESPAN</i></dt> 
<dd>consider archives between the newest archive's timestamp and (newest - TIMESPAN), e.g., 7d or 12m.</dd> 
<dt><b>--older</b><i> TIMESPAN</i></dt> 
<dd>consider archives older than (now - TIMESPAN), e.g., 7d or 12m.</dd> 
<dt><b>--newer</b><i> TIMESPAN</i></dt> 
<dd>consider archives newer than (now - TIMESPAN), e.g., 7d or 12m.</dd>
</dl><h2>EXAMPLES</h2>
<p>To keep the following examples short and readable, we export the repository locations and passphrases first:</p> 
<pre># The destination is a Borg 2 repository, the source is a legacy Borg 1.x repository
# (accessed via the legacy protocol due to --from-borg1).
export BORG_REPO=ssh://borg2@borgbackup/tests/b20
export BORG_PASSPHRASE='your-borg2-repo-passphrase'
export BORG_OTHER_REPO=ssh://borg2@borgbackup/./tests/b1x
export BORG_OTHER_PASSPHRASE='your-borg1-repo-passphrase'
</pre>

<pre># Borg 1.x repository -&gt; Borg 2.0 repository (hmac-sha256 -&gt; hmac-sha256, keeping the same chunk ID algorithm)
# 0. Have Borg 2.0 installed on the client AND server; have a Borg 1.x repository copy for testing.
# 1. Create a new &quot;related&quot; repository:
# Here, the existing Borg 1.x repository used repokey (and AES-CTR mode),
# thus we use aes256-ocb for the new Borg 2.0 repository.
# Staying with the same chunk ID algorithm (hmac-sha256) and with the same
# key material (via BORG_OTHER_REPO) will make deduplication work
# between old archives (copied with borg transfer) and future ones.
# The AEAD cipher does not matter (everything must be re-encrypted and
# re-authenticated anyway); you could also choose chacha20-poly1305.
# --from-borg1 is required so the other repository is opened as a Borg 1.x repository.
$ borg repo-create --from-borg1 -e aes256-ocb
# 2. Check what and how much it would transfer:
$ borg transfer --from-borg1 --dry-run
# 3. Transfer (copy) archives from the old repository into the new repository (takes time and space!):
$ borg transfer --from-borg1
# 4. Check whether we have everything (same as step 2):
$ borg transfer --from-borg1 --dry-run
</pre>

<pre># Borg 1.x repository -&gt; Borg 2.0 repository (blake2 -&gt; blake3, changing the chunk ID algorithm)
# 0. Have Borg 2.0 installed on the client AND server; have a Borg 1.x repository copy for testing.
# 1. Create a new &quot;related&quot; repository:
# Here, the existing Borg 1.x repository used repokey-blake2 (and AES-CTR mode),
# thus we use aes256-ocb with --id-hash blake3 for the new Borg 2.0 repository.
# We need to change from blake2 to blake3, because blake2 is not supported
# for borg2 repos (blake3 is much faster). Because we change how chunk IDs are
# computed, we need to re-chunk everything while doing the transfer.
# The chunker parameters you provide here should be the same as you will
# use for all future Borg 2.0 archives.
# The AEAD cipher does not matter (everything must be re-encrypted and
# re-authenticated anyway); you could also choose -e chacha20-poly1305 -i blake3.
# --from-borg1 is required so the other repository is opened as a Borg 1.x repository.
$ borg repo-create --from-borg1 -e aes256-ocb -i blake3
$ export CHUNKER_PARAMS=&quot;fastcdc,19,23,21,2&quot;
# 2. Check what and how much it would transfer:
$ borg transfer --from-borg1 --chunker-params=$CHUNKER_PARAMS --dry-run
# 3. Transfer (copy) archives from the old repository into the new repository (takes time and space!):
$ borg transfer --from-borg1 --chunker-params=$CHUNKER_PARAMS
# 4. Check whether we have everything (same as step 2):
$ borg transfer --from-borg1 --chunker-params=$CHUNKER_PARAMS --dry-run
</pre>
<p>A Borg 1.x repository in <b>none</b> mode (not encrypted, unkeyed sha256 chunk IDs) is transferred like in the second example, re-chunking with <b>--chunker-params</b>: all Borg 2 modes use keyed chunk IDs. Such a repository has no key material to copy, so create the new repository without giving the Borg 1.x repository as <b>--other-repo</b>.</p> <h3>Keyfile considerations when upgrading from Borg 1.x</h3>
<p>If you are using a <b>keyfile</b> encryption mode (not <b>repokey</b>), Borg 2 may not automatically find your Borg 1.x key file, because the default key file directory has changed on some platforms due to the switch to the platformdirs &lt;https://pypi.org/project/platformdirs/&gt; library.</p>
<p>On <b>Linux</b>, there is typically no change -- both Borg 1.x and Borg 2 use <b>~/.config/borg/keys/</b>.</p>
<p>On <b>macOS</b>, Borg 1.x stored key files in <b>~/.config/borg/keys/</b>, but Borg 2 defaults to <b>~/Library/Application Support/borg/keys/</b>.</p>
<p>On <b>Windows</b>, Borg 1.x used XDG-style paths (e.g. <b>~/.config/borg/keys/</b>), while Borg 2 defaults to <b>C:\Users\&lt;user&gt;\AppData\Roaming\borg\keys\</b>.</p>
<p>If Borg 2 cannot find your key file, you have several options:</p> <dl> 
<dt>1.</dt> 
<dd><b>Copy the key file</b> from the old location to the new one.</dd> 
<dt>2.</dt> 
<dd><b>Set BORG_KEYS_DIR</b> to point to the old key file directory:</dd>
</dl> 
<pre>export BORG_KEYS_DIR=~/.config/borg/keys
</pre>
<dl> 
<dt>3.</dt> 
<dd><b>Set BORG_KEY_FILE</b> to point directly to the specific key file:</dd>
</dl> 
<pre>export BORG_KEY_FILE=~/.config/borg/keys/your_key_file
</pre>
<dl> 
<dt>4.</dt> 
<dd><b>Set BORG_BASE_DIR</b> to force Borg 2 to use the same base directory as Borg 1.x:</dd>
</dl> 
<pre>export BORG_BASE_DIR=$HOME
</pre>
<p>This makes Borg 2 use <b>$HOME/.config/borg</b>, <b>$HOME/.cache/borg</b>, etc., matching Borg 1.x behavior on all platforms.</p><p>See <i>env_vars</i> for more details on directory environment variables.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
