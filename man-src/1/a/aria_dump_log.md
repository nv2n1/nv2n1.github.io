---

title: "aria_dump_log(1)"
name: "aria_dump_log"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aria_dump_log/"
description: "aria_dump_log – Dump content of Aria log pages."
---

<p>aria_dump_log – Dump content of Aria log pages.</p> <h2>SYNOPSIS</h2>
<pre><code>aria_dump_log -f file OPTIONS</code></pre><h2>DESCRIPTION</h2>
<p>Dump content of Aria log pages.</p>
<dl> 
<dt><b>-#</b>, <b>--debug</b>[=<i>name</i>]</dt> 
<dd>Output debug log. Often the argument is 'd:t:o,filename'.</dd> 
<dt><b>-f</b>, <b>--file</b>=<i>name</i></dt> 
<dd>Path to file which will be read</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display this help and exit.</dd> 
<dt><b>-o</b>, <b>--offset=</b>#</dt> 
<dd>Start reading log from this offset</dd> 
<dt><b>-n</b>, <b>--pages=</b>#</dt> 
<dd>Number of pages to read</dd> 
<dt><b>-U</b>, <b>--unit-test</b></dt> 
<dd>Use unit test record table (for logs created by unittests</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit.</dd>
</dl>
<p>Default options are read from the following files in the given order: <b>/etc/my.cnf</b><b></b> <b></b><b>/etc/mysql/my.cnf</b><b></b> <b></b><b>~/.my.cnf</b><b></b></p>
<p>The following groups are read: <b>aria_dump_log</b></p>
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
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
