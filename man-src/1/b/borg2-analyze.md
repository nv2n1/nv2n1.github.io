---
title: "borg2-analyze(1)"
name: "borg2-analyze"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-analyze/"
description: "borg-analyze – Analyzes archives."
---

<p>borg-analyze - Analyzes archives.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] analyze [options]</code></pre><h2>DESCRIPTION</h2>
<p>Analyze the archives matching the usual archive selection options (e.g. <b>-a series_name</b>), or decompose the whole repository into groups of archives, see <b>--group-by</b>.</p>
<p><b>Deduplicated size of a set of archives</b></p>
<p>For the considered (matching) set of archives, <b>borg analyze</b> reports the <i>source</i> (uncompressed source data) and <i>stored</i> (compressed, as stored in the repository) size, plus the <i>compression</i> factor relating the two (stored / source):</p> <ul> <li>the <i>deduplicated size of the set</i>: the summed size of the union of chunks the considered archives reference (chunks shared <i>within</i> the set are counted once);</li> <li>the <i>exclusive size of the set</i>: the summed size of chunks referenced <i>only</i> by the considered set and by no other archive - i.e. the space that deleting the whole set would free (assuming the other archives stay).</li>
</ul><p>Additionally, the <i>unreferenced chunks</i> are reported: chunks in the repository that no non-deleted archive references, i.e. what <b>borg compact</b> could free in the current state of the repository. Only their stored size is known - a chunk's source size is only recorded in the archives that reference it. Note that chunks belonging to soft-deleted archives count as unreferenced here, although <b>borg compact</b> keeps them when the repository is damaged (so <b>borg undelete</b> stays possible).</p>
<p>If no archive filter is given, all archives are considered - every referenced chunk is then trivially exclusive to them, so only the repository-wide deduplicated size is shown.</p>
<p>The stored sizes come from the repository's chunk index; the chunk membership and the source sizes come from the per-archive references cache that <b>borg compact</b> maintains, so unchanged archives usually do not need to be opened.</p>
<p><b>Decomposition by group of archives (--group-by)</b></p>
<p>With <b>--group-by</b>, the whole repository is decomposed into groups of archives instead. The groups are formed by the given comma-separated archive attributes <b>name</b>, <b>host</b>, <b>user</b> and <b>tags</b> - the same grouping <b>borg prune --group-by</b> uses, so the numbers below relate to the same units that prune applies its retention rules to.</p>
<p>Archives sharing a name form a series, so <b>--group-by name</b> usually groups all backups of one source. In a repository shared by multiple machines or users that is not specific enough, because they may use the same series name for their own, unrelated data - use <b>--group-by name,host</b> there.</p>
<p>Every chunk is counted in exactly one row, so the rows add up to the repository's deduplicated size:</p> <ul> <li>one row per group, showing what is <i>exclusive</i> to it: no archive of another group references these chunks, so deleting all archives of that group would free them;</li> <li>one row for the chunks shared by two or more groups;</li> <li>one row for the unreferenced chunks (see above).</li>
</ul><p>This answers &quot;which group costs how much, and what would I get back by dropping it&quot; for all groups at once, in a single pass over the archives. As the shared and unreferenced rows can only be determined by looking at every archive, <b>--group-by</b> always covers the whole repository and cannot be combined with archive filters.</p>
<p>Grouping by more attributes moves chunks from the group rows into the shared row: if two hosts back up identical content, <b>--group-by name</b> reports it as exclusive to that name, while <b>--group-by name,host</b> correctly shows that deleting either host's archives alone would not free it.</p>
<p><b>Hot spots</b></p>
<p>If at least two archives match, <b>borg analyze</b> additionally iterates over all matching archives, over all contained files, and collects information about chunks stored in all directories it encounters. It considers chunk IDs and their plaintext sizes and adds up the sizes of added and removed chunks per direct parent directory, and outputs a list of &quot;directory: size&quot;.</p>
<p>You can use that list to find directories with a lot of &quot;activity&quot; — maybe some of these are temporary or cache directories you forgot to exclude. To avoid including these unwanted directories in your backups, you can carefully exclude them in <b>borg create</b> (for future backups) or use <b>borg recreate</b> to recreate existing archives without them.</p>
<p><b>JSON output</b></p>
<p>With <b>--json</b>, the same numbers are emitted as a single JSON object instead of the text report, with raw byte values rather than formatted sizes. The default mode fills the <i>dedup_size</i> and <i>hotspots</i> keys, <b>--group-by</b> fills the <i>by_group</i> key. The compression factor is not included: it is <b>stored_size / source_size</b>.</p>
<p>See <i>json_output</i> for the object's structure.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--group-by</b><i> KEYS</i></dt> 
<dd>decompose the whole repository by groups of archives, grouped by the given comma-separated archive attributes (not combinable with archive filters); valid keys are: name, host, user, tags</dd> 
<dt><b>--json</b></dt> 
<dd>format output as JSON</dd>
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
