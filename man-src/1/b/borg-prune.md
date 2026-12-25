---
title: "borg-prune(1)"
name: "borg-prune"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-prune/"
description: "borg-prune – Prune repository archives according to specified rules"
---

<p>borg-prune - Prune repository archives according to specified rules</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] prune [options] [REPOSITORY]</code></pre><h2>DESCRIPTION</h2>
<p>The prune command prunes a repository by deleting all archives not matching any of the specified retention options.</p>
<p>Important: Repository disk space is <b>not</b> freed until you run <b>borg compact</b>.</p>
<p>This command is normally used by automated backup scripts wanting to keep a certain number of historic backups. This retention policy is commonly referred to as GFS &lt;https://en.wikipedia.org/wiki/Backup_rotation_scheme#Grandfather-father-son&gt; (Grandfather-father-son) backup rotation scheme.</p>
<p>Also, prune automatically removes checkpoint archives (incomplete archives left behind by interrupted backup runs) except if the checkpoint is the latest archive (and thus still needed). Checkpoint archives are not considered when comparing archive counts against the retention limits (<b>--keep-X</b>).</p>
<p>If a prefix is set with -P, then only archives that start with the prefix are considered for deletion and only those archives count towards the totals specified by the rules. Otherwise, <i>all</i> archives in the repository are candidates for deletion! There is no automatic distinction between archives representing different contents. These need to be distinguished by specifying matching prefixes.</p>
<p>If you have multiple sequences of archives with different data sets (e.g. from different machines) in one shared repository, use one prune call per data set that matches only the respective archives using the -P option.</p>
<p>The <b>--keep-within</b> option takes an argument of the form &quot;&lt;int&gt;&lt;char&gt;&quot;, where char is &quot;H&quot;, &quot;d&quot;, &quot;w&quot;, &quot;m&quot;, &quot;y&quot;. For example, <b>--keep-within 2d</b> means to keep all archives that were created within the past 48 hours. &quot;1m&quot; is taken to mean &quot;31d&quot;. The archives kept with this option do not count towards the totals specified by any other options.</p>
<p>A good procedure is to thin out more and more the older your backups get. As an example, <b>--keep-daily 7</b> means to keep the latest backup on each day, up to 7 most recent days with backups (days without backups do not count). The rules are applied from secondly to yearly, and backups selected by previous rules do not count towards those of later rules. The time that each backup starts is used for pruning purposes. Dates and times are interpreted in the local time zone, and weeks go from Monday to Sunday. Specifying a negative number of archives to keep means that there is no limit. As of Borg 1.2.0, Borg will retain the oldest archive if any of the secondly, minutely, hourly, daily, weekly, monthly, quarterly, or yearly rules was not otherwise able to meet its retention target. This enables the first chronological archive to continue aging until it is replaced by a newer archive that meets the retention criteria.</p>
<p>The <b>--keep-13weekly</b> and <b>--keep-3monthly</b> rules are two different strategies for keeping archives every quarter year.</p>
<p>The <b>--keep-last N</b> option is doing the same as <b>--keep-secondly N</b> (and it will keep the last N archives under the assumption that you do not create more than one backup archive in the same second).</p>
<p>When using <b>--stats</b>, you will get some statistics about how much data was deleted - the &quot;Deleted data&quot; deduplicated size there is most interesting as that is how much your repository will shrink. Please note that the &quot;All archives&quot; stats refer to the state after pruning. <b>--stats</b> can be slow - if you want something faster, use <b>--quick-stats</b> (this skips the repository-wide &quot;All archives&quot; statistics). The <b>--stats</b> / <b>--quick-stats</b> and <b>--dry-run</b> options are mutually exclusive.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY</b></dt> 
<dd>repository to prune</dd>
</dl><h3>options</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not change repository</dd> 
<dt><b>--force</b></dt> 
<dd>force pruning of corrupted archives, use <b>--force --force</b> in case <b>--force</b> does not work.</dd> 
<dt><b>-s<b>,</b><b> --stats</b></b></dt> 
<dd>print statistics for the deleted archive</dd> 
<dt><b>--quick-stats</b></dt> 
<dd>print only deletion statistics, skipping repository-wide statistics</dd> 
<dt><b>--list</b></dt> 
<dd>output verbose list of archives it keeps/prunes</dd> 
<dt><b>--keep-within</b><i> INTERVAL</i></dt> 
<dd>keep all archives within this time interval</dd> 
<dt><b>--keep-last<b>,</b><b> --keep-secondly</b></b></dt> 
<dd>number of secondly archives to keep</dd> 
<dt><b>--keep-minutely</b></dt> 
<dd>number of minutely archives to keep</dd> 
<dt><b>-H<b>,</b><b> --keep-hourly</b></b></dt> 
<dd>number of hourly archives to keep</dd> 
<dt><b>-d<b>,</b><b> --keep-daily</b></b></dt> 
<dd>number of daily archives to keep</dd> 
<dt><b>-w<b>,</b><b> --keep-weekly</b></b></dt> 
<dd>number of weekly archives to keep</dd> 
<dt><b>-m<b>,</b><b> --keep-monthly</b></b></dt> 
<dd>number of monthly archives to keep</dd> 
<dt><b>--keep-13weekly</b></dt> 
<dd>number of quarterly archives to keep (13 week strategy)</dd> 
<dt><b>--keep-3monthly</b></dt> 
<dd>number of quarterly archives to keep (3 month strategy)</dd> 
<dt><b>-y<b>,</b><b> --keep-yearly</b></b></dt> 
<dd>number of yearly archives to keep</dd> 
<dt><b>--save-space</b></dt> 
<dd>work slower, but using less space</dd> 
<dt><b>-c</b><i> SECONDS,<b></b></i><b><b> --checkpoint-interval</b></b><i><b> SECONDS</b></i></dt> 
<dd>write checkpoint every SECONDS seconds (Default: 1800)</dd>
</dl><h3>Archive filters</h3> <dl> 
<dt><b>-P</b><i> PREFIX,<b></b></i><b><b> --prefix</b></b><i><b> PREFIX</b></i></dt> 
<dd>only consider archive names starting with this prefix. (deprecated)</dd> 
<dt><b>-a</b><i> GLOB,<b></b></i><b><b> --glob-archives</b></b><i><b> GLOB</b></i></dt> 
<dd>only consider archive names matching the glob. sh: rules apply (without actually using the sh: prefix), see &quot;borg help patterns&quot;.</dd>
</dl><h2>EXAMPLES</h2>
<p>Be careful: prune is a potentially dangerous command; it will remove backup archives.</p>
<p>By default, prune applies to <b>all archives in the repository</b> unless you restrict its operation to a subset of the archives using <b>--glob-archives</b>. When using <b>--glob-archives</b>, be careful to choose a good matching pattern — for example, do not use &quot;foo*&quot; if you do not also want to match &quot;foobar&quot;.</p>
<p>It is strongly recommended to always run <b>prune -v --list --dry-run ...</b> first, so you can see what it would do without actually doing anything.</p> 
<pre># Keep 7 end-of-day and 4 additional end-of-week archives.
# Do a dry-run without actually deleting anything.
$ borg prune -v --list --dry-run --keep-daily=7 --keep-weekly=4 /path/to/repo
# Same as above but only apply to archive names starting with the hostname
# of the machine followed by a &quot;-&quot; character:
$ borg prune -v --list --keep-daily=7 --keep-weekly=4 --glob-archives='{hostname}-*' /path/to/repo
# Actually free disk space:
$ borg compact /path/to/repo
# Keep 7 end-of-day, 4 additional end-of-week archives,
# and an end-of-month archive for every month:
$ borg prune -v --list --keep-daily=7 --keep-weekly=4 --keep-monthly=-1 /path/to/repo
# Keep all backups in the last 10 days, 4 additional end-of-week archives,
# and an end-of-month archive for every month:
$ borg prune -v --list --keep-within=10d --keep-weekly=4 --keep-monthly=-1 /path/to/repo
</pre>
<p>There is also a visual example of pruning in <b>docs/misc/prune-example.txt</b>.</p> <h2>SEE ALSO</h2>
<p><i>borg-common(1)</i>, <i>borg-compact(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
