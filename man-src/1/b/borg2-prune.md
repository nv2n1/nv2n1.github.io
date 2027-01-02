---
title: "borg2-prune(1)"
name: "borg2-prune"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-prune/"
description: "borg-prune – Prune archives according to specified rules."
---

<p>borg-prune - Prune archives according to specified rules.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] prune [options] [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>The prune command prunes a repository by soft-deleting all archives not matching any of the specified retention options.</p>
<p>Important:</p> <ul> <li>The prune command will only mark archives for deletion (&quot;soft-deletion&quot;), repository disk space is <b>not</b> freed until you run <b>borg compact</b>.</li> <li>You can use <b>borg undelete</b> to undelete archives, but only until you run <b>borg compact</b>.</li>
</ul><p>This command is normally used by automated backup scripts wanting to keep a certain number of historic backups. This retention policy is commonly referred to as GFS &lt;https://en.wikipedia.org/wiki/Backup_rotation_scheme#Grandfather-father-son&gt; (Grandfather-father-son) backup rotation scheme.</p>
<p>Two separate mechanisms decide what prune does: the archive <i>selection</i> determines which archives are considered at all, and <b>--group-by</b> determines how the retention rules subdivide the selected archives.</p>
<p>Without NAME and without --match-archives (-a), <i>all</i> archives in the repository are selected. Give the archive series name via the NAME argument (assuming you have the same name for all archives in a series) or use --match-archives (-a) to only consider a subset. NAME is just another way of saying <b>-a NAME</b>, so it can be combined with --match-archives (-a). All given patterns must match (they are ANDed), thus giving both narrows down the selection.</p>
<p>The retention rules are applied to each group of selected archives separately, so that unrelated backup sets do not compete for the same retention slots. By default, archives are grouped by their series name and the host they were made on (<b>--group-by name,host</b>): <b>--keep-daily 7</b> keeps 7 daily archives <i>per series and</i> <i>host</i>. Archive series names are not unique in a repository shared by multiple machines or users - different machines may well use the same series name for their own, unrelated data - so grouping by the name alone would let one machine's archives push another machine's archives out of the retention slots.</p>
<p><b>--group-by</b> accepts a comma-separated list of the archive attributes <b>name</b>, <b>host</b>, <b>user</b> and <b>tags</b>. Archives without <b>host</b> / <b>user</b> metadata (e.g. archives transferred from a borg 1.x repository) form their own group. Borg's internal tags (starting with <b>@</b>) do not affect grouping. Give <b>--group-by &quot;&quot;</b> to not group at all and apply the rules to all selected archives at once.</p>
<p>Use <b>--group-by name</b> if several machines back up the same data to the same archive series on purpose and you want one retention policy for all of them. Add <b>user</b> if one machine backs up the same series as different users and each of them should get their own retention.</p>
<p>So, to prune every series of every host in one call, the default is all you need:</p> 
<pre>borg prune --keep-daily 7 --keep-weekly 4
</pre>
<p>To only consider your own archives, select them - the grouping then applies to the selection only:</p> 
<pre>borg prune -a host:myhost --keep-daily 7 --keep-weekly 4
</pre>
<p>Note: the <b>host:</b> / <b>user:</b> metadata is what the client wrote into the archive; it is not a permission mechanism. Any client with delete permission for the repository can prune any archive in it.</p>
<p>Beware of grouping by an attribute that is not stable over time: if e.g. the hostname changes for every backup run (as it might for containers), each archive ends up in a group of its own and the retention rules will keep all of them. Set <b>BORG_HOSTNAME</b> to a stable value in that case, or use <b>--group-by name</b>. Running prune with <b>--info</b> shows one summary line per group, which makes such a situation visible.</p>
<p>The <b>--keep</b> option is the simplest way to specify a basic retention policy. It accepts a count or a time interval for retention (e.g. <b>10</b> or <b>7d</b>, <b>4w</b>). With a count it keeps at most that many recent archives; with an interval it keeps all archives created within that time window. When <b>--from</b> is given together with an interval retention, the interval is measured backwards from that timestamp instead of from the current time. See <b>Date and Time</b> docs for exact INTERVAL format.</p>
<p>The <b>--keep-secondly</b>, <b>--keep-minutely</b>, <b>--keep-hourly</b>, <b>--keep-daily</b>, <b>--keep-weekly</b>, <b>--keep-monthly</b>, <b>--keep-13weekly</b>, <b>--keep-3monthly</b>, and <b>--keep-yearly</b> options specify time period retention policies. They accept either a count N for retention or a time interval INTERVAL for retention, same as for <b>--keep</b>. With a retention count, they keep at most that many archives (one per period, e.g. one per day or one per month until the retention count is met). With a retention interval, they keep one archive per period within that time span (e.g. at most one per day in a span of seven days, even if some days had none) -- measured from <b>--from</b> if given, otherwise from the current time. Specifying a count of <b>-1</b> (or the word <b>all</b>) means no limit. A zero count or zero-length interval keeps nothing.</p>
<p>The <b>--from</b> option restricts pruning to archives older than the given TIMESTAMP. Archives made at or after this timestamp are kept unconditionally as a pre-filter. When <b>--from</b> is used together with interval-based <b>--keep-*</b> options (e.g. <b>--keep-daily 7d</b>), the interval is measured backwards from the given timestamp rather than from the current time. Count-based retention does not count the unconditionally kept archives.</p>
<p>The <b>--keep-13weekly</b> and <b>--keep-3monthly</b> rules are two different strategies for keeping archives every quarter year.</p>
<p>The oldest archive is kept as long as the coarsest retention rule covers it -- <b>--keep-yearly=3</b> will keep the oldest archive if it couldn't otherwise find three candidates, <b>--keep-yearly=5y</b> will keep the oldest archive as long as it is at or within the 5y interval. This is useful for rolling tiered backup schemes, where the earliest backup in a retention window should survive until the next tier's interval naturally replaces it.</p>
<p>When using interval-based pruning with multiple <b>--keep-*</b> options, the intervals must be specified in increasing length matching the periods chosen. For example, <b>--keep-daily 7d --keep-weekly 4w</b> is valid, but <b>--keep-daily 30d --keep-weekly 7d</b> is not, because the weekly interval is already covered by the daily one and so the weekly interval is effectively useless. An error is emitted upon running <b>borg prune</b> if such a combination of flags is given. The order of flags on the command line is not significant.</p>
<p>A practical approach for recurring backups is to use rules with increasing coarseness so that most of recent history is kept and older history gradually thins out with time. For example, <b>--keep-daily 7d --keep-weekly 4w --keep-monthly 6</b> keeps an archive per day for the past week, per week for the past month, and one per month for six months after that. Combine this with <b>--from</b> to align time windows to calendar boundaries rather than the exact moment you run prune for more predictable behavior of coarser rules: <b>--keep-daily 7d --keep-weekly 4w --from $(date +%F)</b>.</p>
<p>Count-based retention keeps archives less bound to time. For instance, <b>--keep-yearly 3</b> retains 3 yearly archives however far back they span and <b>--keep-daily 20</b> keeps 20 archives no matter if you missed a week in between. This can be useful for less regular archive creation, or if your use case does not map well to specific time intervals, or if you simply prefer to think of archive retention in numbers rather than intervals.</p>
<p>For count-based retention, backups selected by more granular rules do not count towards those of coarser rules. <b>--keep 3 --keep-monthly 2</b> will first keep the 3 latest archives and then keep 2 monthly archives, skipping ones that were already kept by <b>--keep 3</b>.</p>
<p>The time that each archive creation started is used to match archives to pruning periods. Dates and times are interpreted in the local timezone of your system. Weeks go from Monday to Sunday.</p>
<p>You can influence how the <b>--list</b> output is formatted by using the <b>--short</b> option (less wide output) or by giving a custom format using <b>--format</b> (see the <b>borg repo-list</b> description for more details about the format string).</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>NAME</b></dt> 
<dd>specify the archive name</dd>
</dl><h3>options</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not change the repository</dd> 
<dt><b>--list</b></dt> 
<dd>output a verbose list of archives it keeps/prunes</dd> 
<dt><b>--short</b></dt> 
<dd>use a less wide archive part format</dd> 
<dt><b>--list-pruned</b></dt> 
<dd>output verbose list of archives it prunes</dd> 
<dt><b>--list-kept</b></dt> 
<dd>output verbose list of archives it keeps</dd> 
<dt><b>--format</b><i> FORMAT</i></dt> 
<dd>specify format for the archive part (default: &quot;{archive:&lt;36} {time} [{id}]&quot;)</dd> 
<dt><b>--json</b></dt> 
<dd>Format output as JSON. The form of <b>--format</b> is ignored, but keys used in it are added to the JSON output. Some keys are always present. Note: JSON can only represent text.</dd> 
<dt><b>--from</b><i> TIMESTAMP</i></dt> 
<dd>only consider archives older than this for pruning</dd> 
<dt><b>--group-by</b><i> KEYS</i></dt> 
<dd>comma-separated list of archive attributes to group the archives by before applying the retention rules to each group separately; valid keys are: name, host, user, tags; default is: name,host; use &quot;&quot; (or &quot;none&quot;) to not group at all</dd> 
<dt><b>--keep</b></dt> 
<dd>number or time interval of archives to keep</dd> 
<dt><b>--keep-secondly</b></dt> 
<dd>number or time interval of secondly archives to keep</dd> 
<dt><b>--keep-minutely</b></dt> 
<dd>number or time interval of minutely archives to keep</dd> 
<dt><b>-H<b>,</b><b> --keep-hourly</b></b></dt> 
<dd>number or time interval of hourly archives to keep</dd> 
<dt><b>-d<b>,</b><b> --keep-daily</b></b></dt> 
<dd>number or time interval of daily archives to keep</dd> 
<dt><b>-w<b>,</b><b> --keep-weekly</b></b></dt> 
<dd>number or time interval of weekly archives to keep</dd> 
<dt><b>-m<b>,</b><b> --keep-monthly</b></b></dt> 
<dd>number or time interval of monthly archives to keep</dd> 
<dt><b>--keep-13weekly</b></dt> 
<dd>number or time interval of quarterly archives to keep (13 week strategy)</dd> 
<dt><b>--keep-3monthly</b></dt> 
<dd>number or time interval of quarterly archives to keep (3 month strategy)</dd> 
<dt><b>-y<b>,</b><b> --keep-yearly</b></b></dt> 
<dd>number or time interval of yearly archives to keep</dd>
</dl><h3>Archive filters</h3> <dl> 
<dt><b>-a</b><i> PATTERN,<b></b></i><b><b> --match-archives</b></b><i><b> PATTERN</b></i></dt> 
<dd>only consider archives matching all patterns. See &quot;borg help match-archives&quot;.</dd>
</dl><h2>EXAMPLES</h2>
<p>Be careful: prune is a potentially dangerous command that removes backup archives.</p>
<p>By default, prune applies to <b>all archives in the repository</b> unless you restrict its operation to a subset of the archives.</p>
<p>The recommended way to name archives (with <b>borg create</b>) is to use the identical archive name within a series of archives. Then you can simply give that name to prune as well, so it operates only on that series of archives.</p>
<p>Alternatively, you can use <b>-a</b>/<b>--match-archives</b> to match archive names and select a subset of them. When using <b>-a</b>, be careful to choose a good pattern — for example, do not use a prefix &quot;foo&quot; if you do not also want to match &quot;foobar&quot;.</p>
<p>It is strongly recommended to always run <b>prune -v --list --dry-run ...</b> first, so you will see what it would do without it actually doing anything.</p>
<p>Do not forget to run <b>borg compact -v</b> after prune to actually free disk space.</p>
<p>The <b>--keep-*</b> options accept either a <b>count</b> (e.g. <b>--keep-daily 7</b>) or a <b>time interval</b> (e.g. <b>--keep-daily 7d</b>). A count keeps up to <i>N</i> archives per period (e.g. the last 7 daily archives), while an interval keeps one archive per period within that time span (e.g. one daily archive per day in the last 7-day window). When using intervals, you may also specify <b>--from</b> to set the reference timestamp for interval calculation.</p> 
<pre># Keep 7 end of day and 4 additional end of week archives.
# Do a dry-run without actually deleting anything.
$ borg prune -v --list --dry-run --keep-daily=7 --keep-weekly=4
# Similar to the above, but only apply to the archive series named '{hostname}':
$ borg prune -v --list --keep-daily=7 --keep-weekly=4 '{hostname}'
# Similar to the above, but apply to archive names starting with the hostname
# of the machine followed by a '-' character:
$ borg prune -v --list --keep-daily=7 --keep-weekly=4 -a 'sh:{hostname}-*'
# Keep 7 end of day, 4 additional end of week archives,
# and an end of month archive for every month:
$ borg prune -v --list --keep-daily=7 --keep-weekly=4 --keep-monthly=-1
# Keep all backups in the last 10 days, 4 additional end of week archives,
# and an end of month archive for every month:
$ borg prune -v --list --keep=10d --keep-weekly=4 --keep-monthly=-1
# Keep daily archives from the last 7 days:
$ borg prune -v --list --dry-run --keep-daily=7d
# Same as above, but with a fixed reference timestamp:
$ borg prune -v --list --dry-run --from 2025-12-01T00:00:00+02:00 --keep-daily=7d
# Keep the last 14 archives using `--keep`:
$ borg prune -v --list --dry-run --keep 14
# Keep all archives from the last 30 days using `--keep`:
$ borg prune -v --list --dry-run --keep 30d
</pre>
<p>There are also visualized prune examples in <b>docs/misc/prune-example.txt</b> and <b>docs/misc/prune-example-interval.txt</b>:</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-compact/">borg-compact</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
