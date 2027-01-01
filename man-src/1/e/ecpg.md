---

title: "ecpg(1)"
name: "ecpg"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecpg/"
description: "ecpg – embedded SQL C preprocessor"
---

<p>ecpg – embedded SQL C preprocessor</p> <h2>SYNOPSIS</h2>
<pre><code>ecpg [option...] file...</code></pre><h2>DESCRIPTION</h2>
<p><b>ecpg</b> is the embedded SQL preprocessor for C programs. It converts C programs with embedded SQL statements to normal C code by replacing the SQL invocations with special function calls. The output files can then be processed with any C compiler tool chain.</p>
<p><b>ecpg</b> will convert each input file given on the command line to the corresponding C output file. If an input file name does not have any extension, .pgc is assumed. The file's extension will be replaced by .c to construct the output file name. But the output file name can be overridden using the <b>-o</b> option.</p>
<p>If an input file name is just -, <b>ecpg</b> reads the program from standard input (and writes to standard output, unless that is overridden with <b>-o</b>).</p>
<p>This reference page does not describe the embedded SQL language. See Chapter 34 for more information on that topic.</p> <h2>OPTIONS</h2>
<p><b>ecpg</b> accepts the following command-line arguments:</p>
<p><b>-c</b></p>
<p>Automatically generate certain C code from SQL code. Currently, this works for EXEC SQL TYPE.</p>
<p><b>-C </b><b></b><i>mode</i></p>
<p>Set a compatibility mode. <i>mode</i> can be INFORMIX, INFORMIX_SE, or ORACLE.</p>
<p><b>-D </b><b></b><i>symbol</i><b>[=</b><b></b><i>value</i><b>]</b></p>
<p>Define a preprocessor symbol, equivalently to the <b>EXEC SQL DEFINE</b> directive. If no <i>value</i> is specified, the symbol is defined with the value 1.</p>
<p><b>-h</b></p>
<p>Process header files. When this option is specified, the output file extension becomes .h not .c, and the default input file extension is .pgh not .pgc. Also, the <b>-c</b> option is forced on.</p>
<p><b>-i</b></p>
<p>Parse system include files as well.</p>
<p><b>-I </b><b></b><i>directory</i></p>
<p>Specify an additional include path, used to find files included via EXEC SQL INCLUDE. Defaults are . (current directory), /usr/local/include, the PostgreSQL include directory which is defined at compile time (default: /usr/local/pgsql/include), and /usr/include, in that order.</p>
<p><b>-o </b><b></b><i>filename</i></p>
<p>Specifies that <b>ecpg</b> should write all its output to the given <i>filename</i>. Write -o - to send all output to standard output.</p>
<p><b>-r </b><b></b><i>option</i></p>
<p>Selects run-time behavior. <i>Option</i> can be one of the following:</p><p><b>no_indicator</b></p>
<p>Do not use indicators but instead use special values to represent null values. Historically there have been databases using this approach.</p>
<p><b>prepare</b></p>
<p>Prepare all statements before using them. Libecpg will keep a cache of prepared statements and reuse a statement if it gets executed again. If the cache runs full, libecpg will free the least used statement.</p>
<p><b>questionmarks</b></p>
<p>Allow question mark as placeholder for compatibility reasons. This used to be the default long ago.</p> <p><b>-t</b></p>
<p>Turn on autocommit of transactions. In this mode, each SQL command is automatically committed unless it is inside an explicit transaction block. In the default mode, commands are committed only when <b>EXEC SQL COMMIT</b> is issued.</p>
<p><b>-v</b></p>
<p>Print additional information including the version and the &quot;include&quot; path.</p>
<p><b>--version</b></p>
<p>Print the ecpg version and exit.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about ecpg command line arguments, and exit.</p> <h2>NOTES</h2>
<p>When compiling the preprocessed C code files, the compiler needs to be able to find the ECPG header files in the PostgreSQL include directory. Therefore, you might have to use the <b>-I</b> option when invoking the compiler (e.g., -I/usr/local/pgsql/include).</p>
<p>Programs using C code with embedded SQL have to be linked against the libecpg library, for example using the linker options -L/usr/local/pgsql/lib -lecpg.</p>
<p>The value of either of these directories that is appropriate for the installation can be found out using <b><a href="/docs/linux/man/1-pg_config/">pg_config</a></b>(1).</p> <h2>EXAMPLES</h2>
<p>If you have an embedded SQL C source file named prog1.pgc, you can create an executable program using the following sequence of commands:</p>
 <pre>ecpg prog1.pgc
cc -I/usr/local/pgsql/include -c prog1.c
cc -o prog1 prog1.o -L/usr/local/pgsql/lib -lecpg</pre>
