---

title: "aria_chk(1)"
name: "aria_chk"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aria_chk/"
description: "aria_chk – Aria table-maintenance utility"
---

<p> aria_chk &#8211; Aria table-maintenance utility</p>
<h2>SYNOPSIS</h2>
<p> <code>aria_chk</code> [<i>OPTIONS</i>] <i>tables</i>[<i>.MAI</i>]</p>
<h2>DESCRIPTION</h2>
<p> Describe, check and repair of Aria tables. Used without options all tables on the command will be checked for errors</p>
<h3>Global options</h3>
<dl>
<dt><code>-#</code>, <code>--debug=</code>&#8230;</dt>
<dd> Output debug log. Often this is &#8216;d:t:o,filename&#8217;.</dd>
<dt><code>-H</code>, <code>--HELP</code></dt>
<dd> Print all argument options sorted alphabetically.</dd>
<dt><code>-?</code>, <code>--help</code></dt>
<dd> Print all options by groups</dd>
<dt><code>--datadir</code>=<i>path</i></dt>
<dd> Path for control file (and logs if <code>--logdir</code> not used)</dd>
<dt><code>--logdir</code>=<i>path</i></dt>
<dd> Path for log files</dd>
<dt><code>--ignore-control-file</code></dt>
<dd> Don&#8217;t open the control file. Only use this if you are sure the tables are not in use by another program!</dd>
<dt><code>--require-control-file</code></dt>
<dd> Abort if we can&#8217;t find/read the maria_log_control file</dd>
<dt><code>-s</code>, <code>--silent</code></dt>
<dd> Only print errors. One can use two <code>-s</code> to make maria_chk very silent.</dd>
<dt><code>-t</code>, <code>--tmpdir</code>=<i>path</i></dt>
<dd> Path for temporary files. Multiple paths can be specified, separated by colon (:), they will be used in a round-robin fashion.</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> Print more information. This can be used with <code>--description</code> and <code>--check</code>. Use many <code>-v</code> for more verbosity.</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> Print version and exit.</dd>
<dt><code>-w</code>, <code>--wait</code></dt>
<dd> Wait if table is locked.</dd></dl>
<h3>Check options (check is the default action for aria_chk)</h3>
<dl>
<dt><code>-c</code>, <code>--check</code></dt>
<dd> Check table for errors.</dd>
<dt><code>-e</code>, <code>--extend-check</code></dt>
<dd> Check the table VERY throughly. Only use this in extreme cases as aria_chk should normally be able to find out if the table is ok even without this switch.</dd>
<dt><code>-F</code>, <code>--fast</code></dt>
<dd> Check only tables that haven&#8217;t been closed properly.</dd>
<dt><code>-C</code>, <code>--check-only-changed</code></dt>
<dd> Check only tables that have changed since last check.</dd>
<dt><code>-f</code>, <code>--force</code></dt>
<dd> Restart with &#8216;-r&#8217; if there are any errors in the table. States will be updated as with &#8216;&#8211;update-state&#8217;.</dd>
<dt><code>-i</code>, <code>--information</code></dt>
<dd> Print statistics information about table that is checked.</dd>
<dt><code>-m</code>, <code>--medium-check</code></dt>
<dd> Faster than extend-check, but only finds 99.99% of all errors. Should be good enough for most cases.</dd>
<dt><code>-T</code>, <code>--read-only</code></dt>
<dd> Don&#8217;t mark table as checked.</dd>
<dt><code>-U</code>, <code>--update-state</code></dt>
<dd> Mark tables as crashed if any errors were found and clean if check didn&#8217;t find any errors but table was marked as &#8216;not clean&#8217; before. This allows one to get rid of warnings like &#8216;table not properly closed&#8217;. If table was updated, update also the timestamp for when the check was made. This option is on by default! Use <code>--skip-update-state</code> to disable.</dd>
<dt> <code>--warning-for-wrong-transaction-id</code></dt>
<dd>Give a warning if we find a transaction id in the table that is bigger than what exists in the control file. Use <code>--skip-</code>&#8230; to disable warning</dd></dl>
<h3>Recover (repair)/ options (When using &#8216;&#8211;recover&#8217; or &#8216;&#8211;safe-recover&#8217;)</h3>
<dl>
<dt><code>-B</code>, <code>--backup</code></dt>
<dd> Make a backup of the .MAD file as &#8216;filename-time.BAK&#8217;.</dd>
<dt><code>--correct-checksum</code></dt>
<dd> Correct checksum information for table.</dd>
<dt><code>-D</code>, <code>--data-file-length=</code>#</dt>
<dd> Max length of data file (when recreating data file when it&#8217;s full).</dd>
<dt><code>-e</code>, <code>--extend-check</code></dt>
<dd> Try to recover every possible row from the data file Normally this will also find a lot of garbage rows; Don&#8217;t use this option if you are not totally desperate.</dd>
<dt><code>-f</code>, <code>--force</code></dt>
<dd> Overwrite old temporary files.</dd>
<dt><code>-k</code>, <code>--keys-used=</code>#</dt>
<dd> Tell Aria to update only some specific keys. # is a bit mask of which keys to use. This can be used to get faster inserts.</dd>
<dt><code>--max-record-length=</code>#</dt>
<dd> Skip rows bigger than this if aria_chk can&#8217;t allocate memory to hold it.</dd>
<dt><code>-r</code>, <code>--recover</code></dt>
<dd> Can fix almost anything except unique keys that aren&#8217;t unique.</dd>
<dt><code>-n</code>, <code>--sort-recover</code></dt>
<dd> Forces recovering with sorting even if the temporary file would be very big.</dd>
<dt><code>-p</code>, <code>--parallel-recover</code></dt>
<dd> Uses the same technique as &#8216;-r&#8217; and &#8216;-n&#8217;, but creates all the keys in parallel, in different threads.</dd>
<dt><code>-o</code>, <code>--safe-recover</code></dt>
<dd> Uses old recovery method; Slower than &#8216;-r&#8217; but can handle a couple of cases where &#8216;-r&#8217; reports that it can&#8217;t fix the data file.</dd>
<dt><code>--transaction-log</code></dt>
<dd> Log repair command to transaction log. This is needed if one wants to use the aria_read_log to repeat the repair</dd>
<dt><code>--character-sets-dir=</code>&#8230;</dt>
<dd> Directory where character sets are.</dd>
<dt><code>--set-collation</code>=<i>name</i></dt>
<dd> Change the collation used by the index.</dd>
<dt><code>-q</code>, <code>--quick</code></dt>
<dd> Faster repair by not modifying the data file. One can give a second &#8216;-q&#8217; to force aria_chk to modify the original datafile in case of duplicate keys. NOTE: Tables where the data file is currupted can&#8217;t be fixed with this option.</dd>
<dt><code>-u</code>, <code>--unpack</code></dt>
<dd> Unpack file packed with ariapack.</dd></dl>
<h3>Other actions</h3>
<dl>
<dt><code>-a</code>, <code>--analyze</code></dt>
<dd> Analyze distribution of keys. Will make some joins in MariaDB faster. You can check the calculated distribution by using &#8216;&#8211;description <code>--verbose</code> table_name&#8217;.</dd>
<dt><code>--stats_method</code>=<i>name</i></dt>
<dd> Specifies how index statistics collection code should treat NULLs. Possible values of name are &quot;nulls_unequal&quot; (default for 4.1/5.0), &quot;nulls_equal&quot; (emulate 4.0), and &quot;nulls_ignored&quot;.</dd>
<dt><code>-d</code>, <code>--description</code></dt>
<dd> Prints some information about table.</dd>
<dt><code>-A</code>, <code>--set-auto-increment</code>[=<i>value</i>]</dt>
<dd> Force auto_increment to start at this or higher value If no value is given, then sets the next auto_increment value to the highest used value for the auto key + 1.</dd>
<dt><code>-S</code>, <code>--sort-index</code></dt>
<dd> Sort index blocks. This speeds up &#8216;read-next&#8217; in applications.</dd>
<dt><code>-R</code>, <code>--sort-records=</code>#</dt>
<dd> Sort records according to an index. This makes your data much more localized and may speed up things (It may be VERY slow to do a sort the first time!).</dd>
<dt><code>-b</code>, <code>--block-search=</code>#</dt>
<dd> Find a record, a block at given offset belongs to.</dd>
<dt><code>-z</code>, <code>--zerofill</code></dt>
<dd> Fill empty space in data and index files with zeroes. This makes the data file movable between different servers.</dd>
<dt><code>--zerofill-keep-lsn</code></dt>
<dd> Like <code>--zerofill</code> but does not zero out LSN of data/index pages.</dd></dl>
<h3>Variables</h3>
<dl>
<dt><code>--page_buffer_size=</code>#</dt>
<dd> Size of page buffer. Used by <code>--safe-repair</code></dd>
<dt><code>--read_buffer_size=</code>#</dt>
<dd> Read buffer size for sequential reads during scanning</dd>
<dt><code>--sort_buffer_size=</code>#</dt>
<dd> Size of sort buffer. Used by <code>--recover</code></dd>
<dt><code>--sort_key_blocks=</code>#</dt>
<dd> Internal buffer for sorting keys; Don&#8217;t touch.</dd>
<dt><code>--write_buffer_size=</code>#</dt>
<dd> Write buffer size for sequential writes during repair</dd></dl>
<p> Default options are read from the following files in the given order: <code>/etc/my.cnf /etc/mysql/my.cnf ~/.my.cnf</code> </p>
<p> The following groups are read: <code>aria_chk</code> </p>
<p> The following options may be given as the first argument:</p>
<dl>
<dt><code>--print-defaults</code></dt>
<dd> Print the program argument list and exit.</dd>
<dt><code>--no-defaults</code></dt>
<dd> Don&#8217;t read default options from any option file.</dd>
<dt><code>--defaults-file=</code>#</dt>
<dd> Only read default options from the given file #.</dd>
<dt><code>--defaults-extra-file=</code>#</dt>
<dd> Read this file after the global files are read.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-myisamchk/">myisamchk</a>(1)</code> </p>
<p> For more information, please refer to the MariaDB Knowledge Base, available online at <a rel="nofollow" href="https://mariadb.com/kb/">https://mariadb.com/kb/</a> </p>
