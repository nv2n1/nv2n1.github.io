---

title: "aria_chk(1)"
name: "aria_chk"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aria_chk/"
description: "aria_chk – Aria table-maintenance utility"
---

<p>aria_chk – Aria table-maintenance utility</p> <h2>SYNOPSIS</h2>
<pre><code>aria_chk [OPTIONS] tables[.MAI]</code></pre><h2>DESCRIPTION</h2>
<p>Describe, check and repair of Aria tables. Used without options all tables on the command will be checked for errors</p> <h3>Global options</h3>
<dl> 
<dt><b>-#</b>, <b>--debug=</b>...</dt> 
<dd>Output debug log. Often this is 'd:t:o,filename'.</dd> 
<dt><b>-H</b>, <b>--HELP</b></dt> 
<dd>Print all argument options sorted alphabetically.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print all options by groups</dd> 
<dt><b>--datadir</b>=<i>path</i></dt> 
<dd>Path for control file (and logs if <b>--logdir</b> not used)</dd> 
<dt><b>--logdir</b>=<i>path</i></dt> 
<dd>Path for log files</dd> 
<dt><b>--ignore-control-file</b></dt> 
<dd>Don't open the control file. Only use this if you are sure the tables are not in use by another program!</dd> 
<dt><b>--require-control-file</b></dt> 
<dd>Abort if we can't find/read the maria_log_control file</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Only print errors. One can use two <b>-s</b> to make maria_chk very silent.</dd> 
<dt><b>-t</b>, <b>--tmpdir</b>=<i>path</i></dt> 
<dd>Path for temporary files. Multiple paths can be specified, separated by colon (:), they will be used in a round-robin fashion.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print more information. This can be used with <b>--description</b> and <b>--check</b>. Use many <b>-v</b> for more verbosity.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Wait if table is locked.</dd>
</dl> <h3>Check options (check is the default action for aria_chk)</h3>
<dl> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>Check table for errors.</dd> 
<dt><b>-e</b>, <b>--extend-check</b></dt> 
<dd>Check the table VERY thoroughly. Only use this in extreme cases as aria_chk should normally be able to find out if the table is ok even without this switch.</dd> 
<dt><b>-F</b>, <b>--fast</b></dt> 
<dd>Check only tables that haven't been closed properly.</dd> 
<dt><b>-C</b>, <b>--check-only-changed</b></dt> 
<dd>Check only tables that have changed since last check.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Restart with '-r' if there are any errors in the table. States will be updated as with '--update-state'.</dd> 
<dt><b>-i</b>, <b>--information</b></dt> 
<dd>Print statistics information about table that is checked.</dd> 
<dt><b>-m</b>, <b>--medium-check</b></dt> 
<dd>Faster than extend-check, but only finds 99.99% of all errors. Should be good enough for most cases.</dd> 
<dt><b>-T</b>, <b>--read-only</b></dt> 
<dd>Don't mark table as checked.</dd> 
<dt><b>-U</b>, <b>--update-state</b></dt> 
<dd>Mark tables as crashed if any errors were found and clean if check didn't find any errors but table was marked as 'not clean' before. This allows one to get rid of warnings like 'table not properly closed'. If table was updated, update also the timestamp for when the check was made. This option is on by default! Use <b>--skip-update-state</b> to disable.</dd>
</dl>
<p><b>--warning-for-wrong-transaction-id</b></p>
<dl> 
 
<dd>Give a warning if we find a transaction id in the table that is bigger than what exists in the control file. Use <b>--skip-</b>... to disable warning</dd>
</dl> <h3>Recover (repair)/ options (When using '--recover' or '--safe-recover')</h3>
<dl> 
<dt><b>-B</b>, <b>--backup</b></dt> 
<dd>Make a backup of the .MAD file as 'filename-time.BAK'.</dd> 
<dt><b>--correct-checksum</b></dt> 
<dd>Correct checksum information for table.</dd> 
<dt><b>-D</b>, <b>--data-file-length=</b>#</dt> 
<dd>Max length of data file (when recreating data file when it's full).</dd> 
<dt><b>-e</b>, <b>--extend-check</b></dt> 
<dd>Try to recover every possible row from the data file Normally this will also find a lot of garbage rows; Don't use this option if you are not totally desperate.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Overwrite old temporary files.</dd> 
<dt><b>-k</b>, <b>--keys-used=</b>#</dt> 
<dd>Tell Aria to update only some specific keys. # is a bit mask of which keys to use. This can be used to get faster inserts.</dd> 
<dt><b>--max-record-length=</b>#</dt> 
<dd>Skip rows bigger than this if aria_chk can't allocate memory to hold it.</dd> 
<dt><b>-r</b>, <b>--recover</b></dt> 
<dd>Can fix almost anything except unique keys that aren't unique.</dd> 
<dt><b>-n</b>, <b>--sort-recover</b></dt> 
<dd>Forces recovering with sorting even if the temporary file would be very big.</dd> 
<dt><b>-p</b>, <b>--parallel-recover</b></dt> 
<dd>Uses the same technique as '-r' and '-n', but creates all the keys in parallel, in different threads.</dd> 
<dt><b>-o</b>, <b>--safe-recover</b></dt> 
<dd>Uses old recovery method; Slower than '-r' but can handle a couple of cases where '-r' reports that it can't fix the data file.</dd> 
<dt><b>--transaction-log</b></dt> 
<dd>Log repair command to transaction log. This is needed if one wants to use the aria_read_log to repeat the repair</dd> 
<dt><b>--character-sets-dir=</b>...</dt> 
<dd>Directory where character sets are.</dd> 
<dt><b>--set-collation</b>=<i>name</i></dt> 
<dd>Change the collation used by the index.</dd> 
<dt><b>-q</b>, <b>--quick</b></dt> 
<dd>Faster repair by not modifying the data file. One can give a second '-q' to force aria_chk to modify the original datafile in case of duplicate keys. NOTE: Tables where the data file is corrupted can't be fixed with this option.</dd> 
<dt><b>-u</b>, <b>--unpack</b></dt> 
<dd>Unpack file packed with ariapack.</dd>
</dl> <h3>Other actions</h3>
<dl> 
<dt><b>-a</b>, <b>--analyze</b></dt> 
<dd>Analyze distribution of keys. Will make some joins in MariaDB faster. You can check the calculated distribution by using '--description <b>--verbose</b> table_name'.</dd> 
<dt><b>--stats_method</b>=<i>name</i></dt> 
<dd>Specifies how index statistics collection code should treat NULLs. Possible values of name are &quot;nulls_unequal&quot; (default for 4.1/5.0), &quot;nulls_equal&quot; (emulate 4.0), and &quot;nulls_ignored&quot;.</dd> 
<dt><b>-d</b>, <b>--description</b></dt> 
<dd>Prints some information about table.</dd> 
<dt><b>-A</b>, <b>--set-auto-increment</b>[=<i>value</i>]</dt> 
<dd>Force auto_increment to start at this or higher value If no value is given, then sets the next auto_increment value to the highest used value for the auto key + 1.</dd> 
<dt><b>-S</b>, <b>--sort-index</b></dt> 
<dd>Sort index blocks. This speeds up 'read-next' in applications.</dd> 
<dt><b>-R</b>, <b>--sort-records=</b>#</dt> 
<dd>Sort records according to an index. This makes your data much more localized and may speed up things (It may be VERY slow to do a sort the first time!).</dd> 
<dt><b>-b</b>, <b>--block-search=</b>#</dt> 
<dd>Find a record, a block at given offset belongs to.</dd> 
<dt><b>-z</b>, <b>--zerofill</b></dt> 
<dd>Fill empty space in data and index files with zeroes. This makes the data file movable between different servers.</dd> 
<dt><b>--zerofill-keep-lsn</b></dt> 
<dd>Like <b>--zerofill</b> but does not zero out LSN of data/index pages.</dd>
</dl> <h3>Variables</h3>
<dl> 
<dt><b>--page_buffer_size=</b>#</dt> 
<dd>Size of page buffer. Used by <b>--safe-repair</b></dd> 
<dt><b>--read_buffer_size=</b>#</dt> 
<dd>Read buffer size for sequential reads during scanning</dd> 
<dt><b>--sort_buffer_size=</b>#</dt> 
<dd>Size of sort buffer. Used by <b>--recover</b></dd> 
<dt><b>--sort_key_blocks=</b>#</dt> 
<dd>Internal buffer for sorting keys; Don't touch.</dd> 
<dt><b>--write_buffer_size=</b>#</dt> 
<dd>Write buffer size for sequential writes during repair</dd>
</dl>
<p>Default options are read from the following files in the given order: <b>/etc/my.cnf /etc/mysql/my.cnf ~/.my.cnf</b></p>
<p>The following groups are read: <b>aria_chk</b></p>
<p>The following options may be given as the first argument:</p>
<dl> 
<dt><b>--print-defaults</b></dt> 
<dd>Print the program argument list and exit.</dd> 
<dt><b>--no-defaults</b></dt> 
<dd>Don't read default options from any option file.</dd> 
<dt><b>--defaults-file=</b>#</dt> 
<dd>Only read default options from the given file #.</dd> 
<dt><b>--defaults-extra-file=</b>#</dt> 
<dd>Read this file after the global files are read.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-myisamchk/">myisamchk</a>(1)</b></p>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p>
