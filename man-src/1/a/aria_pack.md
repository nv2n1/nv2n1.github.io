---

title: "aria_pack(1)"
name: "aria_pack"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aria_pack/"
description: "aria_pack – generate compressed, read-only Aria tables"
---

<p>aria_pack – generate compressed, read-only Aria tables</p> <h2>SYNOPSIS</h2>
<pre><code>aria_pack [OPTIONS] filename...</code></pre><h2>DESCRIPTION</h2>
<p>Pack a Aria-table to take much less space. Keys are not updated, you must run <b>aria_chk -rq</b> on the index (.MAI) file afterwards to update the keys. You should give the .MAI file as the filename argument. To unpack a packed table, run <b>aria_chk -u</b> on the table</p>
<dl> 
<dt><b>-b</b>, <b>--backup</b></dt> 
<dd>Make a backup of the table as table_name.OLD.</dd> 
<dt><b>--character-sets-dir</b>=<i>name</i></dt> 
<dd>Directory where character sets are.</dd> 
<dt><b>-#</b>, <b>--debug</b>[=<i>name</i>]</dt> 
<dd>Output debug log. Often this is 'd:t:o,filename'.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force packing of table even if it gets bigger or if tempfile exists.</dd> 
<dt><b>-j</b>, <b>--join</b>=<i>name</i></dt> 
<dd>Join all given tables into 'new_table_name'. All tables MUST have identical layouts.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display this help and exit.</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Be more silent.</dd> 
<dt><b>-T</b>, <b>--tmpdir</b>=<i>name</i></dt> 
<dd>Use temporary directory to store temporary table.</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>Don't pack table, only test packing it.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Write info about progress and packing result. Use many <b>-v</b> for more verbosity!</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Wait and retry if table is in use.</dd>
</dl>
<p>Default options are read from the following files in the given order: <b>/etc/my.cnf /etc/mysql/my.cnf ~/.my.cnf</b></p>
<p>The following groups are read: <b>ariapack</b></p>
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
<p><b><a href="/docs/linux/man/1-myisampack/">myisampack</a>(1)</b></p>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p>
