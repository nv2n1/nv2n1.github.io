---

title: "cdb(1)"
name: "cdb"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdb/"
description: "cdb – Constant DataBase manipulation tool"
---

<p>cdb – Constant DataBase manipulation tool</p> <h2>SYNOPSYS</h2>
<p><b>cdb</b> -q [-m] [-n <i>num</i>] <i>dbname</i> <i>key</i> <br/> <b>cdb</b> -d [-m] [<i>dbname</i>|-] <br/> <b>cdb</b> -l [-m] [<i>dbname</i>|-] <br/> <b>cdb</b> -s [<i>dbname</i>|-] <br/> <b>cdb</b> -c [-m] [-t <i>tmpname</i>|-] [-p <i>perms</i>] [-weru0] <i>dbname</i> [<i>infile</i>...]</p>
 <h2>DESCRIPTION</h2>
<p><b>cdb</b> used to query, dump, list, analyze or create CDB (Constant DataBase) files. Format of cdb described in <i><a href="/docs/linux/man/5-cdb/">cdb</a></i>(5) manpage. This manual page corresponds to version <b>0.81</b> of <b>tinycdb</b> package.</p>
 <h3>Query</h3>
<p><b>cdb -q</b> finds given <i>key</i> in a given <i>dbname</i> cdb file, and writes associated value to standard output if found (and exits with zero), or exits with non-zero if not found. <i>dbname</i> must be seekable file, and stdin can not be used as input. By default, <b>cdb</b> will print <i>all</i> records found. Options recognized in query mode:</p>

<dl> 
<dt><b>-n</b><i>num</i></dt> 
<dd>causes <b>cdb</b> to find and write a record with a given number <i>num</i> starting with 1 — when there are many records with a given key.  </dd> 
<dt><b>-m</b></dt> 
<dd>newline will be added after every value printed. By default, multiple values will be written without any delimiter.  </dd>
</dl> <h3>Dump/List</h3>
<p><b>cdb -d</b> dumps contents, and <b>cdb -l</b> lists keys of <i>cdbfile</i> (or standard input if not specified) to standard output, in format controlled by presence of <b>-m</b> option. See subsection &quot;Formats&quot; below. Output from <b>cdb -d</b> can be used as an input for <b>cdb -c</b>.</p>
 <h3>Create</h3>
<p>Cdb database created in two stages: temporary database is created, and after it is complete, it gets atomically renamed to permanent place. This avoids requirements for locking between readers and writers (or creaters). <b>cdb -c</b> will attempt to create cdb in file <i>tmpname</i> (or <i>dbname</i> with &quot;.tmp&quot; appended if no -t option given) and then rename it to <i>dbname</i>. It will read supplied <i>infile</i>s (or standard input if none specified). Options recognized in create mode:</p>

<dl> 
<dt><b>-t </b><i>tmpname</i></dt> 
<dd>use given <i>tmpname</i> as temporary file. Defaults to <i>dbname</i>.tmp (i.e. with output file with .tmp added). Note <i>tmpname</i> must be in the same filesystem as output file, as <b>cdb</b> uses <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) to finalize the database creation procedure. If <i>tmpname</i> is a single dash (-), no temp file will be created, database will be built in-place. This mode is useful when the final renaming is done by the caller.  </dd> 
<dt><b>-p </b><i>perms</i></dt> 
<dd>permissions for the newly created file (usually an octal number, like 0644). By default the permissions are 0666 (with current process umask applied). If this option is specified, current umask value has no effect.  </dd> 
<dt><b>-w</b></dt> 
<dd>warn about duplicate keys.  </dd> 
<dt><b>-e</b></dt> 
<dd>abort on duplicate keys (implies -w).  </dd> 
<dt><b>-r</b></dt> 
<dd>replace existing key with new one in case of duplicate. This may require database file rewrite to remove old records, and can be slow.  </dd> 
<dt><b>-0</b></dt> 
<dd>zero-fill existing records when duplicate records are added. This is faster than <b>-r</b>, but leaves extra zeros in the database file in case of duplicates.  </dd> 
<dt><b>-u</b></dt> 
<dd>do not add duplicate records.  </dd> 
<dt><b>-m</b></dt> 
<dd>interpret input as a sequence of lines, one record per line, with value separated from a key by space or tab characters, instead of native cdb format (see &quot;Input/Output Format&quot; below).  </dd>
</dl>
<p>Note that using any option that requires duplicate checking will slow creation process <i>significantly</i>, especially for large databases.</p>
 <h3>Statistics</h3>
<p><b>cdb -s</b> will analyze <i>dbfile</i> and print summary to standard output. Statistics include: total number of rows in a file, minimum, average and maximum key and value lengths, hash tables (max 256) and entries used, number of hash collisions (that is, more than one key point to the same hash table entry), minimum, average and maximum hash table size (of non-empty tables), and number of keys that sits at 10 different distances from it's calculated hash table index — keys in distance 0 requires only one hash table lookup, 1 — two and so on; more keys at greater distance means slower database search.</p>
 <h3>Input/Output Format</h3>
<p>By default, <b>cdb</b> expects (for create operation) or writes (for dump/list) native cdb format data. Cdb native format is a sequence of records in a form: <br/> +<i>klen</i>,<i>vlen</i>:<i>key</i>-&gt;<i>val</i>\n <br/> where &quot;+&quot;, &quot;,&quot;, &quot;:&quot;, &quot;-&quot;, &quot;&gt;&quot; and &quot;\n&quot; (newline) are literal characters, <i>klen</i> and <i>vlen</i> are length of key and value as decimal numbers, and <i>key</i> and <i>val</i> are key and value themselves. Series of records terminated by an empty line. This is the only format where key and value may contain any character including newline, zero (\0) and so on.</p>
<p>When <b>-l</b> option requested (list keys mode), <b>cdb</b> will produce slightly modified output in a form: <br/> +<i>klen</i>:<i>key</i>\n <br/> (note <i>vlen</i> and <i>val</i> are omitted, together with surrounding delimiters).</p>
<p>If <b>-m</b> option is given, <b>cdb</b> will expect or produce one line for every record (newline is a record delimiter), and every line should contain optional whitespace, key, whitespace and value up to end of line. Lines started with hash character (#) and empty lines are ignored. This is the same format as <b>mkmap</b>(1) utility expects.</p>
 <h2>OPTIONS SUMMARY</h2>
<p>Here is a short summary of all options accepted by <b>cdb</b> utility:</p>

<dl> 
<dt><b>-0</b></dt> 
<dd>zero-fill duplicate records in create (<b>-c</b>) mode.</dd> 
<dt><b>-c</b></dt> 
<dd>create mode.</dd> 
<dt><b>-d</b></dt> 
<dd>dump mode.</dd> 
<dt><b>-e</b></dt> 
<dd>abort (error) on duplicate key in create (<b>-c</b>) mode.</dd> 
<dt><b>-h</b></dt> 
<dd>print short help and exit.</dd> 
<dt><b>-l</b></dt> 
<dd>list mode.</dd> 
<dt><b>-m</b></dt> 
<dd>input or output is in &quot;map&quot; format, not in native cdb format. In query mode, add a newline after every value written.</dd> 
<dt><b>-n</b><i>num</i></dt> 
<dd>find and print <i>num</i>th record in query (<b>-q</b>) mode.</dd> 
<dt><b>-q</b></dt> 
<dd>query mode.</dd> 
<dt><b>-r</b></dt> 
<dd>replace duplicate keys in create (<b>-c</b>) mode.</dd> 
<dt><b>-s</b></dt> 
<dd>statistics mode.</dd> 
<dt><b>-t</b> <i>tempfile</i></dt> 
<dd>specify temporary file when creating (<b>-c</b>) cdb file (use single dash (-) as <i>tempfile</i> to stop using temp file).</dd> 
<dt><b>-u</b></dt> 
<dd>do not insert duplicate keys (unique) in create (<b>-c</b>) mode.</dd> 
<dt><b>-w</b></dt> 
<dd>warn about duplicate keys in create (<b>-c</b>) mode.  </dd>
</dl> <h2>AUTHOR</h2>
<p>The <b>tinycdb</b> package written by Michael Tokarev &lt;mjt+cdb@corpit.ru&gt;, based on ideas and shares file format with original cdb library by Dan Bernstein.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-cdb/">cdb</a>(5), <a href="/docs/linux/man/3-cdb/">cdb</a>(3).</p>
 <h2>LICENCE</h2>
<p>Tinycdb is licensed under MIT license.</p>
