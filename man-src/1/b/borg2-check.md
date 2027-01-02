---
title: "borg2-check(1)"
name: "borg2-check"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-check/"
description: "borg-check – Checks repository consistency."
---

<p>borg-check - Checks repository consistency.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] check [options]</code></pre><h2>DESCRIPTION</h2>
<p>The check command verifies the consistency of a repository and its archives. It consists of two major steps:</p> <dl> 
<dt>1.</dt> 
<dd>Checking the consistency of the repository itself. The objects in the <b>index/</b> and <b>packs/</b> namespaces are named by the store hash of their content, so such an object is intact if and only if the hash of its content still equals its name. The check verifies the (small) index objects first and, only if they are intact, all packs. It also cross-checks the chunk index against the packs present in the repository to detect referenced but missing packs. Bit rot and other types of accidental damage can be detected this way, but as content-addressing is not a MAC, this step does not detect tampering of the packs. The index objects are also authenticated with the key when they are loaded for that cross-check. A corrupt index ends the check after this step, as the archives check needs it, unless <b>--repair</b> is given (see below). This step also verifies the repository defaults object (see <b>borg repo-create</b>): it must be present and authenticate with the key. Running the repository check can be split into multiple partial checks using <b>--max-duration</b>. For &lt;ssh://&gt; repositories, the server computes the hashes, so the pack contents do not have to travel over the network. For other remote backends, borg usually has to read (download) the objects to hash them.</dd> 
<dt>2.</dt> 
<dd>Checking consistency and correctness of the archive metadata and optionally archive data (requires <b>--verify-data</b>). This includes ensuring that the repository manifest exists, the archive metadata chunk is present, and that all chunks referencing files (items) in the archive exist. This requires reading archive and file metadata, but not data. To scan for archives whose entries were lost from the archive directory, pass <b>--find-lost-archives</b>. It has to look at the metadata of every object in the repository (only for the archive metadata objects it finds that way, it also reads the object data), so it is very time-consuming for big repositories. To additionally cryptographically verify the file (content) data integrity, pass <b>--verify-data</b>, which is even more time-consuming. <p>When checking archives of a remote repository, archive checks run on the client machine because they require decrypting data and therefore the encryption key.</p> </dd>
</dl><p>Both steps can also be run independently. Pass <b>--repository-only</b> to run the repository checks only, or pass <b>--archives-only</b> to run the archive checks only.</p>
<p><b>borg check</b> always needs the key, <b>--repository-only</b> included: it loads the key (asking for the passphrase, if needed) before it checks anything and aborts if the key can not be loaded.</p>
<p>The <b>--max-age</b> option makes the check reuse the results of previous repository checks: packs whose intact result is younger than the given timespan (e.g. <b>--max-age=4w</b> or <b>--max-age=12m</b>) are skipped, spreading the verification cost over repeated checks. The timespan uses the same markers as <b>--older</b>/<b>--newer</b>: <b>d</b>, <b>w</b>, <b>H</b>, <b>M</b>, <b>S</b> are exact spans, while <b>m</b> and <b>y</b> are calendar units counted from now (so <b>12m</b> equals <b>1y</b>). Check results are recorded in any case; <b>--max-age</b> only controls their reuse. Packs recorded corrupt are always re-verified. <b>--max-age</b> affects only the repository check and cannot be combined with <b>--archives-only</b> or <b>--repair</b>.</p>
<p>The <b>--max-duration</b> option splits a long-running repository check into several partial checks. After the given number of seconds, the check is interrupted. A partial check verifies the least-recently-checked packs first, so repeated runs cover the whole repository. Add <b>--max-age</b> to also skip packs whose result is still younger than the given age: once every pack has a recent result, further runs re-check each pack at most once per <b>--max-age</b>, and no faster than the per-run budget allows. Assuming a complete check would take 7 hours, running a daily check with <b>--max-duration=3600 --max-age=1w</b> (1 hour) results in one full repository verification per week. Partial repository checks run neither archive checks nor repair mode, so <b>--max-duration</b> requires <b>--repository-only</b> and cannot be combined with <b>--archives-only</b> or <b>--repair</b>.</p>
<p><b>Note:</b> A partial repository check verifies the repository files in exactly the same way as a full repository check does - the difference is only how many of them one run gets to. What a partial run does not do are the archive checks: because <b>--max-duration</b> requires <b>--repository-only</b>, neither the archive metadata checks nor the cryptographic data verification of <b>--verify-data</b> run. Partial checks are therefore mostly useful for very large repositories where a full check would take too long.</p>
<p>The <b>--verify-data</b> option will perform a full integrity verification of data, which means reading the data from the repository, decrypting and decompressing it. It is a complete cryptographic verification and hence very time-consuming, but will detect any accidental and malicious corruption. Tamper-resistance is only guaranteed for encrypted repositories against attackers without access to the keys. You cannot use <b>--verify-data</b> with <b>--repository-only</b>.</p>
<p><b>--verify-data</b> also always verifies that each chunk's content matches its chunk id, which normal reads do not do by default (see <b>BORG_ASSERT_ID</b>). Running it periodically is therefore recommended.</p>
<p>The <b>--find-lost-archives</b> option will also scan the whole repository, but tells Borg to search for lost archive metadata. If Borg encounters any archive metadata that does not match an archive directory entry (including soft-deleted archives), it means that an entry was lost. Unless <b>borg compact</b> is called, these archives can be fully restored with <b>--repair</b>. Please note that <b>--find-lost-archives</b> must look at every object in the repository and is thus very time-consuming. You cannot use <b>--find-lost-archives</b> with <b>--repository-only</b>.</p>
<p>You can influence how the archive part of the <b>Analyzing archive ...</b> output is formatted by giving a custom format using <b>--format</b> (see the <b>borg repo-list</b> description for more details about the format string).</p>
<p>If the <b>borg check</b> process receives a SIGINT signal (Ctrl-C), it stops at the next safe boundary, leaving the repository and its chunk index in a consistent state. The repository check stops after the current pack; <b>--verify-data</b> and <b>--find-lost-archives</b> stop after the current chunk; the archive check stops after the current archive item, with <b>--repair</b> between whole archives. Results recorded before the interrupt are kept, so a later check does not re-verify those packs until they are due again. With <b>--repair</b>, an interrupted archive check may leave some archives already repaired and others not yet processed, so run <b>borg check --repair</b> again to finish.</p>
<p><b>borg check</b> rebuilds the chunk index from the packs when <b>--repair</b> is given or when the stored index cannot be used. Ctrl-C stops that rebuild after the current object and discards the partial index: it lacks chunks that are still in the repository, so the check would report them as lost. After a <b>--repair</b> that stored or deleted chunks, borg re-reads the packs the repair wrote, makes the chunk index match them and stores it; that always runs to completion, also after a Ctrl-C.</p> <h3>About repair mode</h3>
<p>The check command is a read-only task by default. If any corruption is found, Borg will report the issue and proceed with checking. To actually repair the issues found, pass <b>--repair</b>.</p>
<p><b>Note:</b></p> <p><b>--repair</b> is a <b>POTENTIALLY DANGEROUS FEATURE</b> and might lead to data loss! This does not just include data that was previously lost anyway, but might include more data for kinds of corruption it is not capable of dealing with. <b>BE VERY CAREFUL!</b></p><p>Pursuant to the previous warning it is also highly recommended to test the reliability of the hardware running Borg with stress testing software. This especially includes storage and memory testers. Unreliable hardware might lead to additional data loss.</p>
<p>It is highly recommended to create a backup of your repository before running in repair mode (i.e. running it with <b>--repair</b>).</p>
<p>Repair mode will attempt to fix any corruptions found. Fixing corruptions does not mean recovering lost data: Borg cannot magically restore data lost due to e.g. a hardware failure. Repairing a repository means sacrificing some data for the sake of the repository as a whole and the remaining data. Hence it is, by definition, a potentially lossy task.</p>
<p>In practice, repair mode hooks into both the repository and archive checks:</p> <dl> 
<dt>1.</dt> 
<dd>When checking the repository's consistency, repair mode rebuilds the repository index from the packs if the index is corrupt, provided every pack matches its store hash. If any pack fails its store hash, the repository check leaves the index and the packs untouched and reports it; salvaging the intact objects of such a pack is not implemented yet (refs #8572). The rebuild authenticates each object's header and metadata with the key, leaves an object that fails this out of the index and reports it as an error. Repair mode also removes the index entries of the chunks stored in missing packs (packs the index references, but that are absent from the repository). Only a full <b>borg check --repair</b> repairs the archives that reference these chunks, <b>--repository-only</b> does not. A missing or corrupt repository defaults object is replaced by empty defaults, so the repository can be used again; the commands then use the built-in defaults.</dd> 
<dt>2.</dt> 
<dd>When checking the consistency and correctness of archives, repair mode might remove whole archives from the manifest if their archive metadata chunk is corrupt or lost. Borg will also report files that reference missing chunks.</dd>
</dl><p>If <b>--repair --find-lost-archives</b> is given, previously lost entries will be recreated in the archive directory. This is only possible before <b>borg compact</b> would remove the archives' data completely.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--repository-only</b></dt> 
<dd>only perform repository checks</dd> 
<dt><b>--archives-only</b></dt> 
<dd>only perform archive checks</dd> 
<dt><b>--verify-data</b></dt> 
<dd>perform cryptographic archive data integrity verification (conflicts with <b>--repository-only</b>)</dd> 
<dt><b>--repair</b></dt> 
<dd>attempt to repair any inconsistencies found</dd> 
<dt><b>--find-lost-archives</b></dt> 
<dd>attempt to find lost archives</dd> 
<dt><b>--max-age</b><i> TIMESPAN</i></dt> 
<dd>reuse intact-pack check results younger than TIMESPAN, e.g. 4w or 12m</dd> 
<dt><b>--max-duration</b><i> SECONDS</i></dt> 
<dd>perform only a partial repository check for at most SECONDS seconds (default: unlimited)</dd> 
<dt><b>--format</b><i> FORMAT</i></dt> 
<dd>specify format for the archive part (default: &quot;{archive} {time} {id}&quot;)</dd>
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
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
