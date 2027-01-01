---
title: "wtmpdb(8)"
name: "wtmpdb"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wtmpdb/"
description: "wtmpdb – display login, logout and reboot information"
---

<p>wtmpdb – display login, logout and reboot information</p> <h2>SYNOPSIS</h2>
<pre><code>wtmpdb COMMAND [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wtmpdb</b> displays the content of the wtmp login and boot times database and provides sub-commands for system scripts to create boot and shutdown entries and otherwise manipulate the wtmp database.</p>
<p>This command is year 2038-safe and uses sqlite3 to store the information.</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>last</b> [<i>option</i>...] [<i>username</i>...] [<i>tty</i>...]</p>
<p><b>wtmpdb last</b> goes through the /var/log/wtmp.db database (or the database designated by the <b>-f</b> option) and displays a list of of all users logged in and logged out. The output can be restricted to different patterns via various options. If one or more usernames and/or ttys are given <b>wtmpdb last</b> will only show the entries matching those arguments.</p><p>The login and logout times of the special user <b>reboot</b> are the boot and shutdown times of the system.</p>
<p><b>-a, --hostlast</b></p>
<p>Display hostnames in the last column.</p>
<p><b>-d, --dns</b></p>
<p>Translate IP addresses into a hostname.</p>
<p><b>-f, --file</b> <i>FILE</i></p>
<p>Use <i>FILE</i> as wtmpdb database.</p>
<p><b>-F, --fulltimes</b></p>
<p>Display full times and dates.</p>
<p><b>-i, --ip</b></p>
<p>Translate hostnames to IP addresses.</p>
<p><b>-n, --limit</b> <i>N</i>, <b>-</b><i>N</i></p>
<p>Display only the first <i>N</i> entries.</p>
<p><b>-p, --present</b> <i>TIME</i></p>
<p>Display who was present at <i>TIME</i>.</p>
<p><b>-R, --nohostname</b></p>
<p>Don't display any hostname or IP address.</p>
<p><b>-S, --service</b></p>
<p>Display PAM service used to login.</p>
<p><b>-s, --since</b> <i>TIME</i></p>
<p>Print only records more recent than <i>TIME</i>.</p>
<p><b>-t, --until</b> <i>TIME</i></p>
<p>Print only records until <i>TIME</i>.</p>
<p><b>-w, --fullnames</b></p>
<p>Display full IP addresses and user and domain names.</p>
<p><b>-x, --system</b></p>
<p>Display system shutdown entries.</p>
<p><b>--time-format</b> <i>FORMAT</i></p>
<p>Display timestamps in the specified <i>FORMAT</i>. The format can be <i>notime</i>, <i>short</i>, <i>full</i>, or <i>iso</i>. <i>notime</i> will not display times at all, <i>short</i> is the default option, <i>full</i> will display the full times and dates, and <i>iso</i> will display times in ISO-8601 format.</p>
<p><i>TIME</i> must be in the format <b>&quot;YYYYMMDDHHMMSS&quot;</b>, <b>&quot;YYYY-MM-DD HH:MM:SS&quot;</b>, <b>&quot;YYYY-MM-DD HH:MM&quot;</b>, <b>&quot;YYYY-MM-DD&quot;</b>, <b>&quot;HH:MM:SS&quot;</b>, <b>&quot;HH:MM&quot;</b>, <b>&quot;now&quot;</b>, <b>&quot;today&quot;</b>, <b>&quot;yesterday&quot;</b> or <b>&quot;tomorrow&quot;</b> (time will be set to 00:00:00 if not specified; the date to today's).</p> <p><b>boot</b> [<i>option</i>...]</p>
<p><b>wtmpdb boot</b> writes system boot times to the /var/log/wtmp.db database.</p><p><b>-f, --file</b> <i>FILE</i></p>
<p>Use <i>FILE</i> as wtmpdb database.</p>
<p><b>-q, --quiet</b></p>
<p>Don't print informative messages.</p> <p><b>shutdown</b> [<i>option</i>...]</p>
<p><b>wtmpdb shutdown</b> writes system shutdown requests to the /var/log/wtmp.db database.</p><p><b>-f, --file</b> <i>FILE</i></p>
<p>Use <i>FILE</i> as wtmpdb database.</p> <p><b>rotate</b> [<i>option</i>...]</p>
<p><b>wtmpdb rotate</b> exports old log entries to the /var/log/wtmp_yyyymmmdd.db database and removes these entries from the original one.</p><p><b>-f, --file</b> <i>FILE</i></p>
<p>Use <i>FILE</i> as wtmpdb database. The exported DB file will be on the same location.</p>
<p><b>-d, --days</b> <i>DAYS</i></p>
<p>Entries will be exported which are older than <i>DAYS</i> days. Default is 60 days.</p> <p><b>import</b> [<i>option</i>...] <i>file</i>...</p>
<p><b>wtmpdb import</b> imports legacy wtmp log files to the /var/log/wtmp.db database.</p><p><b>-f, --file</b> <i>FILE</i></p>
<p>Use <i>FILE</i> as wtmpdb database.</p> <p>global options</p> <p><b>-h, --help</b></p>
<p>Display help message and exit.</p>
<p><b>-v, --version</b></p>
<p>Print version number and exit.</p> <h2>FILES</h2>
<p>/var/log/wtmp.db</p>
<p>Wtmpdb logging database file</p>
<p>/var/lib/wtmpdb/wtmp.db</p>
<p>Symbolic link from the upstream location to the above database file</p> <h2>SEE ALSO</h2>
<p><b>pam_wtmpdb</b>(8),</p> <h2>AUTHOR</h2>
<p>wtmpdb was written by Thorsten Kukuk &lt;kukuk@suse.com&gt;.</p>
