---
title: "duply(1)"
name: "duply"
section: "1"
letter: "d"
url: "/docs/linux/man/1-duply/"
description: "duply – a shell frontend to duplicity for simplified backups"
---

<p>duply – a shell frontend to duplicity for simplified backups</p> <h2>SYNOPSIS</h2>
<p>duply profile create</p><p>duply profile command [options ...]</p><p>duply profile command[_command_...] [options ...]</p><h2>DESCRIPTION</h2>
<p><b>Duply</b> deals as a wrapper for the mighty duplicity magic. It simplifies running duplicity with cron or on command line by:</p>

<pre>  - keeping recurring settings in profiles per backup job 
  - enabling batch operations eg. backup_verify+purge
  - executing pre/post scripts (different actions possible 
    depending on previous or next command or it's exit status)
  - precondition checking for flawless duplicity operation
</pre>
<p>For each backup job one configuration profile must be created. The profile folder will be stored under <i>~/.duply/«profile»</i> (where '~' is the current users home directory).</p>
<p><i>Hint</i>: If the folder <i>/etc/duply</i> exists, the profiles for the superuser root will be searched and created there.</p> <h2>USAGE</h2>
<p>First time usage (profile creation):</p>

<pre>    duply &lt;profile&gt; create
</pre>
<p>General usage in single mode (see EXAMPLES):</p>

<pre>    duply &lt;profile&gt; &lt;command&gt; [&lt;options&gt; ...]
</pre>
<p>General usage in batch mode joining commands with '_' (see EXAMPLES):</p>

<pre>    duply &lt;profile&gt; &lt;command&gt;[[_|+|-]&lt;command&gt;[_|+|-]...] [&lt;options&gt; ...]
</pre>
<p>For batches the conditional separators can also be written as pseudo commands and(+), or(-). See SEPARATORS for details.</p>
<p>Non <b>duply</b> options are passed on to duplicity (see OPTIONS). All config parameters can also be defined in the environment instead.</p> <h2>SEPARATORS</h2>
<dl> 
<dt><b>_ (underscore)</b></dt> 
<dd>neutral separator</dd> 
<dt><b>+ (plus sign), _and_</b></dt> 
<dd>conditional AND; the next command will only be executed if the previous succeeded</dd> 
<dt><b>- (minus sign), _or_</b></dt> 
<dd>conditional OR; the next command will only be executed if the previous failed</dd> 
<dt><b>[] (square brackets), _groupIn_/_groupOut_</b></dt> 
<dd>enables grouping of commands</dd>
</dl>
<p>Example: 'pre+[bkp-verify]_post' translates to 'pre_and_groupIn_bkp_or_verify_groupOut_post'</p> <h2>PROFILE</h2> <h3>location for profiles</h3>
<p>Indicated by a path or a profile name i.e. <i>myprofile</i>, which is resolved to <i>~/.duply/myprofile</i> ('~' expands to environment variable $HOME).</p>
<p>Superuser root can place profiles under <i>/etc/duply</i>. Simply create the folder manually before running duply as superuser.</p>
<p>ATTENTION: Already existing profiles in home folder of root will cease to work unless they are moved to the new location manually.</p> <h3>using profiles</h3>
<p>Usually only the profile name (here: 'humbug') will be used:</p>

<pre>    duply humbug backup
</pre>
<p>Alternatively a <i>path</i> might be used. This might be useful for quick testing, restoring or exotic locations. Shell expansion should work as usual:</p>

<pre>    duply ~/.duplytest/humbug backup
</pre>
<p>ATTENTION: The path must contain at least one path separator '/', e.g. <i>./test</i> instead of only <i>test</i>.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>usage</b></dt> 
<dd>Get usage help text.</dd> 
<dt><b>and/or/groupIn/groupOut </b></dt> 
<dd>Pseudo commands for better batch cmd readability (see SEPARATORS).</dd> 
<dt><b>create</b></dt> 
<dd>Creates a configuration profile.</dd> 
<dt><b>backup</b></dt> 
<dd>Backup with pre/post script execution (as batch the same as: pre_bkp_post)</dd>
</dl> <ul> <li>as <i>full</i> backup if parameter full_if_older matches or no earlier backup is found.</li> <li>as <i>incremental</i> backup in all other cases.</li>
</ul> 
<dl> 
<dt><b>bkp</b></dt> 
<dd>As above but without executing pre/post scripts.</dd> 
<dt><b>full</b></dt> 
<dd>Force full backup.</dd> 
<dt><b>incr</b></dt> 
<dd>Force incremental backup.</dd> 
<dt><b>pre</b></dt> 
<dd>Execute only script '&lt;profile&gt;/pre' (for debugging purposes).</dd> 
<dt><b>post</b></dt> 
<dd>Execute only script '&lt;profile&gt;/post' (for debugging purposes).</dd> 
<dt><b>list</b> <i>[«age»]</i></dt> 
<dd>List all files in backup (as it was at <i>age</i>, default: now).</dd> 
<dt><b>status</b></dt> 
<dd>Print backup sets and chains currently in repository.</dd> 
<dt><b>verify</b> <i>[«age»]</i> <i>[--compare-data]</i></dt> 
<dd>List files changed, since <i>age</i> if given.</dd> 
<dt><b>verifyPath</b> <i>[«rel_path_in_bkp»]</i> <i>[«local_path»]</i> <i>[«age»]</i> <i>[--compare-data]</i></dt> 
<dd>List changes of a file or folder path in backup compared to a local path, since <i>age</i> if given.</dd> 
<dt><b>restore</b> <i>«target_path»</i> <i>[«age»]</i></dt> 
<dd>Restore the complete backup to <i>target_path</i> (as it was at <i>age</i>).</dd> 
<dt><b>fetch</b> <i>src_path target_path</i> <i>[«age»]</i></dt> 
<dd>Fetch single file/folder from backup (as it was at <i>age</i>).</dd> 
<dt><b>purge</b> <i>[«max_age»]</i> <i>[--force]</i></dt> 
<dd>List outdated backup archives (older than <i>max_age</i>). Use option <i>--force</i> to actually delete these files.</dd> 
<dt><b>purgeFull</b> <i>[«max_full_backups»]</i> <i>[--force]</i></dt> 
<dd>List outdated backup files. <i>max_full_backups</i> being the number of full backups and associated incrementals to keep, counting in reverse chronological order. Use option <i>--force</i> to actually delete these files.</dd> 
<dt><b>purgeIncr</b> <i>[«max_fulls_with_incrs»]</i> <i>[--force]</i></dt> 
<dd>List outdated incremental backup files. <i>max_fulls_with_incrs</i> being the number of full backups which associated incrementals will be kept, counting in reverse chronological order. Use option <i>--force</i> to actually delete these files.</dd> 
<dt><b>purgeAuto</b> <i>[--force]</i></dt> 
<dd>Convenience batch wrapper for all purge commands above. purge, purgeFull, purgeIncr are added if their conf vars were set. E.g.  <pre>  MAX_AGE=1Y
  MAX_FULL_BACKUPS=6
  MAX_FULLS_WITH_INCR=3
    </pre> <p>in profile config file would result in [purge_purgeFull_purgeIncr].</p> </dd> 
<dt><b>cleanup</b> <i>[--force]</i></dt> 
<dd>List broken backup chain files archives (e.g. after unfinished run). Use option <i>--force</i> to actually delete these files.</dd> 
<dt><b>changelog</b></dt> 
<dd>Print the last changes of duply.</dd> 
<dt><b>version</b></dt> 
<dd>Show version information of <b>duply</b> and needed programs.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
<dd>Passed to duplicity (see commands: purge, purge-full, purge-incr, cleanup).</dd> 
<dt><b>--preview</b></dt> 
<dd>Do nothing but print out generated duplicity command lines.</dd> 
<dt><b>--disable-encryption</b></dt> 
<dd>Disable encryption, override profile settings.</dd>
</dl> <h2>TIME FORMATS</h2>
<p>For all time related parameters like age, max_age etc. Refer to the duplicity manpage for all available formats. Here some examples:</p>

<pre>  · 2002-01-25T07:00:00+02:00 (full date time format string)
  · 2002/3/5 (date string YYYY/MM/DD)
  · 12D (interval, 12 days ago)
  · 1h78m (interval, 1 hour 78 minutes ago)
</pre> <h2>PRE/POST SCRIPTS</h2>
<p>Some useful internal duply variables are exported to the scripts:</p>

<pre>   PROFILE, CONFDIR, SOURCE, TARGET_URL_&lt;PROT|HOSTPATH|USER|PASS&gt;,
   GPG_&lt;KEYS_ENC|KEY_SIGN|PW&gt;, CMD_ERR, RUN_START,
   CMD_&lt;PREV|NEXT&gt; (previous/next command),
   CND_&lt;PREV|NEXT&gt; (condition before/after)
</pre>
<p>The CMD_* variables were introduced to allow different actions according to the command the scripts were attached to e.g. 'pre_bkp_post_pre_verify_post' will call the pre script two times, with CMD_NEXT variable set to 'bkp' on the first and to 'verify' on the second run. CMD_ERR holds the exit code of the CMD_PREV.</p> <h2>EXAMPLES</h2>
<p>Create profile 'humbug':</p>

<pre>    duply humbug create
</pre>
<p>and then edit the resulting <i>conf</i> file of this profile.</p>
<p>Backup 'humbug' now:</p>

<pre>    duply humbug backup
</pre>
<p>List available backup sets of profile 'humbug':</p>

<pre>    duply humbug status
</pre>
<p>List and delete outdated backups of 'humbug':</p>

<pre>    duply humbug purge --force
</pre>
<p>Restore latest backup of 'humbug' to /mnt/restore:</p>

<pre>    duply humbug restore /mnt/restore
</pre>
<p>Restore /etc/passwd of 'humbug' from 4 days ago to /root/pw:</p>

<pre>    duply humbug fetch etc/passwd /root/pw 4D
</pre>
<p>See <i>man duplicity</i>, section TIME FORMATS for the time format.</p>
<p>A one line <i>batch job</i> on 'humbug' for cron execution:</p>

<pre>    duply humbug backup_verify_purge --force
</pre>
<p>Batch job to run a full backup with pre/post scripts:</p>

<pre>    duply humbug pre_full_post
</pre> <h2>FILES</h2>
<p>Files in profile folder '~/.duply/&lt;profile&gt;' or '/etc/duply':</p>

<pre>  conf .......... profile configuration file
  pre ........... pre script (see above for details)
  post .......... post script (see above for details)
  gpgkey.*.asc .. exported GnuPG key files
  exclude ....... a globbing list of included or excluded files/folders
</pre>
<p>The rules for the <i>exclude</i> file can be found in <i>man duplicity</i>, section FILE SELECTION).</p> <h2>IMPORTANT</h2>
<p>Copy the <i>whole</i> profile folder after the first backup to a safe place. It contains everything needed to restore your backups. You will need it if you have to restore the backup from another system (e.g. after a system crash).</p>
<p>Pay attention to (possibly later added) external files such as credentials or auth files (e.g. netrc, .megarc, ssh keys) or environment variables (e.g. DPBX_ACCESS_TOKEN).</p>
<p>It is good policy to place those in the profile folder if possible at all. e.g. in case of 'multi://' target the config .json file Env vars should be added to duply profiles' conf file.</p>
<p>Keep access to these files restricted as they contain <i>all</i> information (gpg data, ftp data) to access and modify your backups.</p>
<p>Finally: You should attempt a restore from an unrelated host to be sure you really have everything needed for restoration.</p>
<p>Repeat these step after <i>all</i> configuration changes. Some configuration options are crucial for restoration.</p> <h2>BUGS</h2>
<p>This program is still in development. If you find bugs write a bug report on: http://duply.net/.</p> <h2>AVAILABILITY</h2>
<p>For newer versions see http://sourceforge.net/projects/ftplicity/.</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (C) 2006 Christiane Ruetten, 2008-2017 Edgar Soldin</p>
<p>This package is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>On Debian systems, the complete text of the GNU General Public License version 2 can be found in the file `/usr/share/common-licenses/GPL-2'.</p> <h2>AUTHOR</h2>
<p>Duply was written by Christiane Ruetten (initial version, named ftplicity) and Edgar Soldin.</p>
<p>This manual page was written by Joachim Wiedorn &lt;joodebian at joonet.de&gt; for the Debian project (and may be used by others).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-duplicity/">duplicity</a></b>(1)</p>
