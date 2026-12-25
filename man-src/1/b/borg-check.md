---
title: "borg-check(1)"
name: "borg-check"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-check/"
description: "borg-check – Check repository consistency"
---

<p>borg-check - Check repository consistency</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] check [options] [REPOSITORY_OR_ARCHIVE]</code></pre><h2>DESCRIPTION</h2>
<p>The check command verifies the consistency of a repository and its archives. It consists of two major steps:</p> <dl> 
<dt>1.</dt> 
<dd>Checking the consistency of the repository itself. This includes checking the segment magic headers, and both the metadata and data of all objects in the segments. The read data is checked by size and CRC. Bit rot and other types of accidental damage can be detected this way. Running the repository check can be split into multiple partial checks using <b>--max-duration</b>. When checking a remote repository, please note that the checks run on the server and do not cause significant network traffic.</dd> 
<dt>2.</dt> 
<dd>Checking consistency and correctness of the archive metadata and optionally archive data (requires <b>--verify-data</b>). This includes ensuring that the repository manifest exists, the archive metadata chunk is present, and that all chunks referencing files (items) in the archive exist. This requires reading archive and file metadata, but not data. To cryptographically verify the file (content) data integrity pass <b>--verify-data</b>, but keep in mind that this requires reading all data and is hence very time consuming. When checking archives of a remote repository, archive checks run on the client machine because they require decrypting data and therefore the encryption key.</dd>
</dl><p>Both steps can also be run independently. Pass <b>--repository-only</b> to run the repository checks only, or pass <b>--archives-only</b> to run the archive checks only.</p>
<p>The <b>--max-duration</b> option can be used to split a long-running repository check into multiple partial checks. After the given number of seconds the check is interrupted. The next partial check will continue where the previous one stopped, until the full repository has been checked. Assuming a complete check would take 7 hours, then running a daily check with <b>--max-duration=3600</b> (1 hour) would result in one full repository check per week. Doing a full repository check aborts any previous partial check; the next partial check will restart from the beginning. With partial repository checks you can run neither archive checks, nor enable repair mode. Consequently, if you want to use <b>--max-duration</b> you must also pass <b>--repository-only</b>, and must not pass <b>--archives-only</b>, nor <b>--repair</b>.</p>
<p><b>Warning:</b> Please note that partial repository checks (i.e. running it with <b>--max-duration</b>) can only perform non-cryptographic checksum checks on the segment files. A full repository check (i.e. without <b>--max-duration</b>) can also do a repository index check. Enabling partial repository checks excludes archive checks for the same reason. Therefore partial checks may be useful with very large repositories only where a full check would take too long.</p>
<p>The <b>--verify-data</b> option will perform a full integrity verification (as opposed to checking the CRC32 of the segment) of data, which means reading the data from the repository, decrypting and decompressing it. It is a complete cryptographic verification and hence very time consuming, but will detect any accidental and malicious corruption. Tamper-resistance is only guaranteed for encrypted repositories against attackers without access to the keys. You cannot use <b>--verify-data</b> with <b>--repository-only</b>.</p> <h3>About repair mode</h3>
<p>The check command is a read-only task by default. If any corruption is found, Borg will report the issue and proceed with checking. To actually repair the issues found, pass <b>--repair</b>.</p>
<p><b>Note:</b></p> <p><b>--repair</b> is a <b>POTENTIALLY DANGEROUS FEATURE</b> and might lead to data loss! This does not just include data that was previously lost anyway, but might include more data for kinds of corruption it is not capable of dealing with. <b>BE VERY CAREFUL!</b></p><p>Pursuant to the previous warning it is also highly recommended to test the reliability of the hardware running Borg with stress testing software. This especially includes storage and memory testers. Unreliable hardware might lead to additional data loss.</p>
<p>It is highly recommended to create a backup of your repository before running in repair mode (i.e. running it with <b>--repair</b>).</p>
<p>Repair mode will attempt to fix any corruptions found. Fixing corruptions does not mean recovering lost data: Borg can not magically restore data lost due to e.g. a hardware failure. Repairing a repository means sacrificing some data for the sake of the repository as a whole and the remaining data. Hence it is, by definition, a potentially lossy task.</p>
<p>In practice, repair mode hooks into both the repository and archive checks:</p> <dl> 
<dt>1.</dt> 
<dd>When checking the repository's consistency, repair mode will try to recover as many objects from segments with integrity errors as possible, and ensure that the index is consistent with the data stored in the segments.</dd> 
<dt>2.</dt> 
<dd>When checking the consistency and correctness of archives, repair mode might remove whole archives from the manifest if their archive metadata chunk is corrupt or lost. On a chunk level (i.e. the contents of files), repair mode will replace corrupt or lost chunks with a same-size replacement chunk of zeroes. If a previously zeroed chunk reappears, repair mode will restore this lost chunk using the new chunk. Lastly, repair mode will also delete orphaned chunks (e.g. caused by read errors while creating the archive).</dd>
</dl><p>Most steps taken by repair mode have a one-time effect on the repository, like removing a lost archive from the repository. However, replacing a corrupt or lost chunk with an all-zero replacement will have an ongoing effect on the repository: When attempting to extract a file referencing an all-zero chunk, the <b>extract</b> command will distinctly warn about it. The FUSE filesystem created by the <b>mount</b> command will reject reading such a &quot;zero-patched&quot; file unless a special mount option is given.</p>
<p>As mentioned earlier, Borg might be able to &quot;heal&quot; a &quot;zero-patched&quot; file in repair mode, if all its previously lost chunks reappear (e.g. via a later backup). This is achieved by Borg not only keeping track of the all-zero replacement chunks, but also by keeping metadata about the lost chunks. In repair mode Borg will check whether a previously lost chunk reappeared and will replace the all-zero replacement chunk by the reappeared chunk. If all lost chunks of a &quot;zero-patched&quot; file reappear, this effectively &quot;heals&quot; the file. Consequently, if lost chunks were repaired earlier, it is advised to run <b>--repair</b> a second time after creating some new backups.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY_OR_ARCHIVE</b></dt> 
<dd>repository or archive to check consistency of</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--repository-only</b></dt> 
<dd>only perform repository checks</dd> 
<dt><b>--archives-only</b></dt> 
<dd>only perform archives checks</dd> 
<dt><b>--verify-data</b></dt> 
<dd>perform cryptographic archive data integrity verification (conflicts with <b>--repository-only</b>)</dd> 
<dt><b>--repair</b></dt> 
<dd>attempt to repair any inconsistencies found</dd> 
<dt><b>--save-space</b></dt> 
<dd>work slower, but using less space</dd> 
<dt><b>--max-duration</b><i> SECONDS</i></dt> 
<dd>do only a partial repo check for max. SECONDS seconds (Default: unlimited)</dd>
</dl><h3>Archive filters</h3> <dl> 
<dt><b>-P</b><i> PREFIX,<b></b></i><b><b> --prefix</b></b><i><b> PREFIX</b></i></dt> 
<dd>only consider archive names starting with this prefix. (deprecated)</dd> 
<dt><b>-a</b><i> GLOB,<b></b></i><b><b> --glob-archives</b></b><i><b> GLOB</b></i></dt> 
<dd>only consider archive names matching the glob. sh: rules apply (without actually using the sh: prefix), see &quot;borg help patterns&quot;.</dd> 
<dt><b>--sort-by</b><i> KEYS</i></dt> 
<dd>Comma-separated list of sorting keys; valid keys are: timestamp, archive, name, id; default is: timestamp</dd> 
<dt><b>--first</b><i> N</i></dt> 
<dd>consider first N archives after other filters were applied</dd> 
<dt><b>--last</b><i> N</i></dt> 
<dd>consider last N archives after other filters were applied</dd>
</dl><h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
