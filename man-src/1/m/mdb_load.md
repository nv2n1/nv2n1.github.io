---

title: "mdb_load(1)"
name: "mdb_load"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb_load/"
description: "mdb_load – LMDB environment import tool"
---

<p>mdb_load – LMDB environment import tool</p> <h2>SYNOPSIS</h2>
<pre><code>mdb_load [-V] [-a] [-f file] [-n] [-s subdb] [-N] [-Q] [-T] envpath</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mdb_load</b> utility reads from the standard input and loads it into the LMDB environment <b>envpath</b>.</p>
<p>The input to <b>mdb_load</b> must be in the output format specified by the <b><a href="/docs/linux/man/1-mdb_dump/">mdb_dump</a></b>(1) utility or as specified by the <b>-T</b> option below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Write the library version number to the standard output, and exit.</dd> 
<dt><b>-a</b></dt> 
<dd>Append all records in the order they appear in the input. The input is assumed to already be in correctly sorted order and no sorting or checking for redundant values will be performed. This option must be used to reload data that was produced by running <b>mdb_dump</b> on a database that uses custom compare functions.</dd> 
<dt><b>-f</b> file</dt> 
<dd>Read from the specified file instead of from the standard input.</dd> 
<dt><b>-n</b></dt> 
<dd>Load an LMDB database which does not use subdirectories.</dd> 
<dt><b>-s</b> subdb</dt> 
<dd>Load a specific subdatabase. If no database is specified, data is loaded into the main database.</dd> 
<dt><b>-N</b></dt> 
<dd>Don't overwrite existing records when loading into an already existing database; just skip them.</dd> 
<dt><b>-Q</b></dt> 
<dd>Quick mode, uses MDB_NOSYNC for faster loading. Forces sync with mdb_env_sync() before exiting.</dd> 
<dt><b>-T</b></dt> 
<dd>Load data from simple text files. The input must be paired lines of text, where the first line of the pair is the key item, and the second line of the pair is its corresponding data item. <p>A simple escape mechanism, where newline and backslash (\) characters are special, is applied to the text input. Newline characters are interpreted as record separators. Backslash characters in the text will be interpreted in one of two ways: If the backslash character precedes another backslash character, the pair will be interpreted as a literal backslash. If the backslash character precedes any other character, the two characters following the backslash will be interpreted as a hexadecimal specification of a single character; for example, \0a is a newline character in the ASCII character set.</p> <p>For this reason, any backslash or newline characters that naturally occur in the text input must be escaped to avoid misinterpretation by <b>mdb_load</b>.</p>  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Exit status is zero if no errors occur. Errors result in a non-zero exit status and a diagnostic message being written to standard error.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb_dump/">mdb_dump</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Howard Chu of Symas Corporation &lt;http://www.symas.com&gt;</p>
