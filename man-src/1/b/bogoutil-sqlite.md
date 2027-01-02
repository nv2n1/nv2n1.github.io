---
title: "bogoutil-sqlite(1)"
name: "bogoutil-sqlite"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bogoutil-sqlite/"
description: "bogoutil – Dumps, loads, and maintains bogofilter database files"
---

<p>bogoutil – Dumps, loads, and maintains bogofilter database files</p> <h2>SYNOPSIS</h2>
<p>bogoutil {-h | -V}</p><p>bogoutil [options] {-d file | -H file | -l file | -m file | -w file | -p file}</p><p>bogoutil {-r file | -R file}</p><p>bogoutil {--db-print-leafpage-count file | --db-print-pagesize file | --db-verify file | --db-checkpoint directory [flag...] | --db-list-logfiles directory | --db-prune directory | --db-recover directory | --db-recover-harder directory | --db-remove-environment directory}</p><p>where options is</p><p>bogoutil [-v] [-n] [-C] [-D] [-a age] [-c count] [-s min,max] [-y date] [-I file] [-O file] [-x flags] [--config-file file]</p><h2>DESCRIPTION</h2>
<p>Bogoutil is part of the bogofilter Bayesian spam filter package.</p>
<p>It is used to dump and load bogofilter's Berkeley DB databases to and from text files, perform database maintenance functions, and to display the values for specific words.</p> <h2>OPTIONS</h2>
<p>The <b>-d </b><b></b><i>file</i> option tells bogoutil to print the contents of the database file to <b>stdout</b>.</p>
<p>The <b>-H </b><b></b><i>file</i> option tells bogoutil to print a histogram of the database file to <b>stdout</b>. The output is similar to bogofilter -vv. Finally, hapaxes (tokens which were only seen once) and pure tokens (tokens which were encountered only in ham or only in spam) are counted.</p>
<p>The <b>-l </b><b></b><i>file</i> option tells bogoutil to load the data from <b>stdin</b> into the database file. If the database file exists, <b>stdin</b> data is merged into the database file, with counts added up.</p>
<p>The <b>-m</b> option tells bogoutil to perform maintenance functions on the specified database, i.e. discard tokens that are older than desired, have counts that are too small, or sizes (lengths) that are too long or too short.</p>
<p>The <b>-w </b><b></b><i>file</i> option tells bogoutil to display token information from the database file. The option takes an argument, which is either the name of the wordlist (usually wordlist.db) or the name of the directory containing it. Tokens can be listed on the command line or piped to bogoutil. When there are extra arguments on the command line, bogoutil will use them as the tokens to lookup. If there are no extra arguments, bogoutil will read tokens from <b>stdin</b>.</p>
<p>The <b>-p </b><b></b><i>file</i> option tells bogoutil to display the database information for one or more tokens. The display includes a probability column with the token's spam score (computed using bogofilter's default values). Option <b>-p</b> takes the same arguments as option <b>-w</b> .</p>
<p>The <b>-r </b><b></b><i>file</i> option tells bogoutil to recalculate the ROBX value and print it as a six-digit fraction.</p>
<p>The <b>-R </b><b></b><i>file</i> option does the same as <b>-r</b>, but saves the result in the training database without printing it.</p>
<p>The <b>-I </b><b></b><i>file</i> option tells bogoutil to read its input from <i>file</i> rather than stdin.</p>
<p>The <b>-O </b><b></b><i>file</i> option tells bogoutil to write its output to <i>file</i> rather than stdout.</p>
<p>The <b>-v</b> option produces verbose output on <b>stderr</b>. This option is primarily useful for debugging.</p>
<p>The <b>-C</b> inhibits reading configuration files and lets bogoutil go with the defaults.</p>
<p>The <b>--config-file </b><b></b><i>file</i> option tells bogoutil to read <i>file</i> instead of the standard configuration file.</p>
<p>The <b>-D</b> redirects debug output to stdout (it usually goes to stderr).</p>
<p>The <b>-x </b><b></b><i>flags</i> option sets debugging flags.</p>
<p>Option <b>-n</b> stands for &quot;replace non-ascii characters&quot;. It will replace characters with the high bit (0x80) by question marks. This can be useful if a word list has lots of unreadable tokens, for example from Asian spam. The &quot;bad&quot; characters will be converted to question marks and matching tokens will be combined when used with <b>-m</b> or <b>-l</b>, but not with <b>-d</b>.</p>
<p>Option <b>-a age</b> indicates an acceptable token age, with older ones being discarded. The age can be a date (in form YYYYMMMDD) or a day count, i.e. discard tokens older than <b>age</b> days.</p>
<p>Option <b>-c value</b> indicates that tokens with counts less than or equal to <b>value</b> are to be discarded.</p>
<p>Option <b>-s min,max</b> is used to discard tokens based on their size, i.e. length. All tokens shorter than <b>min</b> or longer than <b>max</b> will be discarded.</p>
<p>Option <b>-y date</b> is specifies the date to give to tokens that don't have dates. The format is YYYYMMDD.</p>
<p>The <b>-h</b> option prints the help message and exits.</p>
<p>The <b>-V</b> option prints the version number and exits.</p> <h2>ENVIRONMENT MAINTENANCE</h2>
<p>The <b>--db-checkpoint </b><b></b><i>dir</i> option causes bogoutil to flush the buffer caches and checkpoint the database environment.</p>
<p>The <b>--db-list-logfiles </b><b></b><i>dir</i> option causes bogoutil to list the log files in the environment. Zero or more keywords can be added or combined (separated by whitespace) to modify the behavior of this mode. The default behavior is to list only inactive log files with relative paths. You can add <b>all</b> to list all log files (inactive and active). You can add <b>absolute</b> to switch the listing to absolute paths.</p>
<p>The <b>--db-prune </b><b></b><i>dir</i> option causes bogoutil to checkpoint the database environment and remove inactive log files.</p>
<p>The <b>--db-recover </b><b></b><i>dir</i> option runs a regular database recovery in the specified database directory. If that fails, it will retry with a (usually slower) catastrophic database recovery. If that fails, too, your database cannot be repaired and must be rebuilt from scratch. This is only supported when compiled with Berkeley DB support with transactions enabled. Trying recovery with QDBM or SQLite3 support will result in an error.</p>
<p>The <b>--db-recover-harder </b><b></b><i>dir</i> option runs a catastrophic data base recovery in the specified database directory. If that fails, your database cannot be repaired and must be rebuilt from scratch. This is only supported when compiled with Berkeley DB support with transactions enabled. Trying recovery with QDBM or SQLite3 support will result in an error.</p>
<p>The <b>--db-remove-environment </b><b></b><i>directory</i> option has no short option equivalent. It runs recovery in the given directory and then removes the database environment. Use this <i>before</i> upgrading to a new Berkeley DB version if the new version to be installed requires a log file format update.</p>
<p>The <b>--db-print-leafpage-count </b><b></b><i>file</i> option prints the number of leaf pages in the database file <i>file</i> as a decimal number, or UNKNOWN if the database does not support querying this figure.</p>
<p>The <b>--db-print-pagesize </b><b></b><i>file</i> option prints the size of a database page in <i>file</i> as a decimal number, or UNKNOWN for databases with variable page size or databases that do not allow a query of the database page size.</p>
<p>The <b>--db-verify </b><b></b><i>file</i> option requests that bogofilter verifies the database file. It prints only errors, unless in verbose mode.</p> <h2>DATA FORMAT</h2>
<p>Bogoutil reads and writes text files where each nonblank line consists of a word, any amount of horizontal whitespace, a numeric word count, more whitespace, and (optionally) a date in form YYYYMMDD. Blank lines are skipped.</p> <h2>RETURN VALUES</h2>
<p>0 for successful operation. 1 for most errors. 3 for I/O or other errors. Error 3 usually means that something is seriously wrong with the database files.</p> <h2>AUTHOR</h2>
<p>Gyepi Sam &lt;gyepi@praxis-sw.com&gt;.</p>
<p>Matthias Andree &lt;matthias.andree@gmx.de&gt;.</p>
<p>David Relson &lt;relson@osagesoftware.com&gt;.</p>
<p>For updates, see <b>the bogofilter project page</b>[1].</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bogofilter/">bogofilter</a>(1), <a href="/docs/linux/man/1-bogolexer/">bogolexer</a>(1), <a href="/docs/linux/man/1-bogotune/">bogotune</a>(1), <a href="/docs/linux/man/1-bogoupgrade/">bogoupgrade</a>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the bogofilter project page</dd>
</dl>
<p>http://bogofilter.sourceforge.net/</p>
