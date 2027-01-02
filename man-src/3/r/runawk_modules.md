---
title: "runawk_modules(3)"
name: "runawk_modules"
section: "3"
letter: "r"
url: "/docs/linux/man/3-runawk_modules/"
description: "runawk – wrapper for AWK interpreter"
---

<p>runawk – wrapper for AWK interpreter</p> <h2>MODULES</h2>
<p><b>runawk</b> provides dozens of modules. Below is the documentation for them.</p> <h3>CR_in.awk</h3>
<p>As the name of this module says (_in suffix) this module reads and optionally changes input lines.</p>
<p>Carriage-Return symbol at the end of input lines is removed. This symbol usually appears in Windows text files. If you want to adapt your script to accept windows files on input, just put</p>

<pre>    #use &quot;CR_in.awk&quot;
</pre>
<p>in the very beginning of your script.</p> <h3>abort.awk</h3>
<dl> 
<dt><i>abort (MSG, [EXIT_STATUS])</i></dt> 
<dd>print MSG to stderr and exits program with EXIT_STATUS. EXIT_STATUS defaults to 1.</dd>
</dl> <h3>abs.awk</h3>
<dl> 
<dt><i>abs (V)</i></dt> 
<dd>return absolute value of V.</dd>
</dl> <h3>alt_assert.awk</h3>
<dl> 
<dt><i>assert (CONDITION, MSG, STATUS)</i></dt> 
<dd>print an error message MSG to standard error and terminates the program with STATUS exit code if CONDITION is false.</dd>
</dl> <h3>alt_getopt.awk</h3>
<dl> 
<dt><i>getopt(SHORT_OPTS)</i></dt> 
<dd>This function processes ARGV array and returns TRUE if option is received, received option is saved in 'optopt' variable, option argument (if any) is saved in 'optarg' variable. Long options (like --help or --long-option) present in GNU libc and BSD systems are also supported. <p>NOTE: alt_getopt.awk module follows rules from SUS/POSIX &quot;Utility Syntax Guidelines&quot;</p> </dd>
</dl> <h3>alt_join.awk</h3>
<dl> 
<dt><i>join_keys (HASH, SEP)</i></dt> 
<dd>return string consisting of all keys from HASH separated by SEP.</dd> 
<dt><i>join_values (HASH, SEP)</i></dt> 
<dd>return string consisting of all values from HASH separated by SEP.</dd> 
<dt><i>join_by_numkeys (ARRAY, SEP [, START [, END]])</i></dt> 
<dd>return string consisting of all values from ARRAY separated by SEP. Indices from START (default: 1) to END (default: +inf) are analysed. Collecting values is stopped on index absent in ARRAY.</dd>
</dl> <h3>backslash_in.awk</h3>
<p>As the name of this module (_in suffix) says this module reads and optionally changes input lines.</p>
<p>Backslash character at the end of line is treated as a sign that current line is continued on the next one. Example is below.</p>
<p>Input: <br/> a b c\ <br/> d e f g <br/> a <br/> b <br/> e\ <br/> f</p>
<p>What your program using backslash_in.awk will obtain: <br/> a b cd e f g <br/> a <br/> b <br/> e f</p> <h3>basename.awk</h3>
<dl> 
<dt><i>basename (PATH)</i></dt> 
<dd>return filename portion of the PATH (the same as <b><i>dirname</i></b><i>(3)</i>)</dd>
</dl>
<p>See example/demo_basename for the sample of usage</p> <h3>braceexpand.awk</h3>
<dl> 
<dt><i>braceexp(STRING)</i></dt> 
<dd>shell-like brace expansion. <p>For example: print braceexpand(&quot;ab{,22{,7,8}}z{8,9}&quot;) <br/> -| abz8 abz9 ab22z8 ab22z9 ab227z8 ab227z9 ab228z8 ab228z9</p> </dd>
</dl> <h3>dirname.awk</h3>
<dl> 
<dt><i>dirname (PATH)</i></dt> 
<dd>return dirname portion of the PATH (the same as <b><i>dirname</i></b><i>(3)</i>)</dd>
</dl>
<p>See example/demo_dirname for the sample of usage</p> <h3>embed_str.awk</h3>
<p>This module reads a program's file, find .begin-str/.end-str pairs and reads lines between them.</p>
<p><i>EMBED_STR</i> - Associative array with string index</p>
<p>Example: <br/> Input: <br/> .begin-str mymsg <br/> Line1 <br/> Line2 <br/> .end-str <br/> Output (result) <br/> EMBED_STR [&quot;mymsg&quot;]=&quot;Line1\nLine2&quot;</p>
<p>See example/demo_embed_str for the sample of usage</p> <h3>exitnow.awk</h3>
<dl> 
<dt><i>exitnow (STATUS)</i></dt> 
<dd>similar to the statement 'exit' but do not run END sections.</dd>
</dl> <h3>fieldwidth.awk</h3>
<p>By default AWK interpreter splits input lines into tokens according to regular expression that defines &quot;spaces&quot; between them using special variable FS. Sometimes it is useful to define a fixed-size fields for tokens. This is what this module is for. The functionality of fieldwidths.awk is very close to GNU awk's FIELDWIDTHS variable.</p>
<dl> 
<dt><i>fieldwidths(STRING, FW)</i></dt> 
<dd>extracts substrings from STRING according to FW from the left to the right and assigns $1, $2 etc. and NF variable. FW is a space separated list of numbers that specify fields widths.</dd> 
<dt><i>fieldwidths0(FW)</i></dt> 
<dd>Does the the same as `fieldwidths' function but splits $0 instead.</dd> 
<dt><i>FW</i></dt> 
<dd>global variable. If it is set to non-empty string, all input lines are split automatically and the value of variable FS is ignored in this case.</dd>
</dl>
<p>See example/demo_fieldwidths for the sample of usage</p> <h3>ftrans_in.awk</h3>
<p><b>beginfile()</b> function provided by user is called before file reading</p>
<p><b>endfile()</b> function provided by user is called after file reading</p> <h3>ord.awk</h3>
<dl> 
<dt><i>ord (CHAR)</i></dt> 
<dd>return numeral code of CHAR</dd> 
<dt><i>chr (CODE)</i></dt> 
<dd>return symbol from the CODE</dd>
</dl> <h3>glob.awk</h3>
<dl> 
<dt><i>glob2ere (PATTERN)</i></dt> 
<dd>convert glob PATTERN (http://www.opengroup.org/onlinepubs/009695399/utilities/xcu_chap02.html#tag_02_13) to equivalent extended regular expression (http://www.opengroup.org/onlinepubs/009695399/basedefs/xbd_chap09.html#tag_09_04)</dd>
</dl> <h3>has_prefix.awk</h3>
<dl> 
<dt><i>has_prefix (STRING, PREFIX)</i></dt> 
<dd>return TRUE if STRING begins with PREFIX</dd>
</dl>
<p>See example/demo_has_prefix for the sample of usage</p> <h3>has_suffix.awk</h3>
<dl> 
<dt><i>has_suffix(STRING, SUFFIX)</i></dt> 
<dd>return TRUE if STRING ends with SUFFIX</dd>
</dl>
<p>See example/demo_has_suffix for the sample of usage</p> <h3>heapsort.awk</h3>
<dl> 
<dt><i>heapsort (src_array, dest_remap, start, end)</i></dt> 
<dd>The content of `src_array' is sorted using awk's rules for comparing values. Values with indices in range [start, end] are sorted. `src_array' array is not changed. Instead dest_remap array is generated such that  <pre>  Result:
    src_array [dest_remap [start]] &lt;=
       &lt;= src_array [dest_remap [start+1]] &lt;=
       &lt;= src_array [dest_remap [start+2]] &lt;= ... &lt;=
       &lt;= src_array [dest_remap [end]]
  `heapsort' algorithm is used.
Examples: see demo_heapsort and demo_heapsort2 executables.
    </pre> </dd> 
<dt><i>heapsort_values (src_hash, dest_remap)</i></dt> 
<dd>The same as `heapsort' described above, but hash values are sorted.  <pre>  Result: 
    src_array [dest_remap [1]] &lt;=
       &lt;= src_array [dest_remap [2]] &lt;=
       &lt;= src_array [dest_remap [3]] &lt;= ... &lt;=
       &lt;= src_array [dest_remap [count]]
  `count', a number of elements in `src_hash', is a return value.
    </pre> <p>Examples: see demo_heapsort3 executable.</p> </dd> 
<dt><i>heapsort_indices (src_hash, dest_remap)</i></dt> 
<dd>The same as `heapsort' described above, but hash indices are sorted.  <pre>  Result: 
    dest_remap [1] &lt;=
       &lt;= dest_remap [2] &lt;=
       &lt;= dest_remap [3] &lt;= ... &lt;=
       &lt;= dest_remap [count]
  `count', a number of elements in `src_hash', is a return value.
    </pre> <p>Examples: demo_ini</p> </dd> 
<dt><i>heapsort_fields (dest_remap, [start [, end [, strnum]]])</i></dt> 
<dd>The same as function &quot;heapsort0&quot; but $1, $2... array is sorted. Note that $1, $2... are not changed, but dest_remap array is filled in! The variable &quot;start&quot; default to 1, &quot;end&quot; -- to NF. If &quot;strnum&quot; is set to 1, values are forcibly compared as strings. If &quot;strnum&quot; is set to 2, values are forcibly compared as numbers.</dd> 
<dt><i>heapsort0 ([start [, end [, strnum]]])</i></dt> 
<dd>The same as &quot;heapsort_fields&quot; but $1, $2... are changed.</dd>
</dl> <h3>ini.awk</h3>
<p>This module provides functions for manipulating .ini files. See example/demo_ini for the sample of use.</p>
<dl> 
<dt><i>read_inifile(FILENAME, RESULT [, SEPARATOR])</i></dt> 
<dd>Reads .ini file FILENAME and fills array RESULT, e.g. RESULT [&lt;section5&gt;&lt;SEPARATOR&gt;&lt;name6&gt;] = &lt;value5.6&gt; etc. If SEPARATOR is not specified, `.' symbols is used by default.</dd>
</dl>
<p>Features:</p>

<pre>  - spaces are allowed everywhere, i.e. at the beginning and end of
    line, around `=' separator. THEY ARE STRIPPED!
  - comment lines start with `;' or `#' sign. Comment lines are ignored.
  - values can be surrounded by signle or double quote. In this case
    spaces are presenrved, otherwise they are removed from
    beginning and at the end of line and replaced with single space
    in the middle of the line.
  - Escape character are not supported (yet?).
</pre> <h3>init_getopt.awk</h3>
<p>Initialization step for power_getopt.awk module. In some cases it makes sense to process options in a <b>while()</b> loop. This module allows doing this. See the documentation about how options are initialized in power_getopt.awk module.</p>
<dl> 
<dt><i>print_help ()</i></dt> 
<dd>display help message.</dd>
</dl> <h3>io.awk</h3>
<p>This module provides a number of IO functions.</p>
<dl> 
<dt><i>is_file(FILENAME)</i></dt> 
<dd>returns 1 if the specified FILENAME is a regular file or 0 otherwise.</dd> 
<dt><i>is_socket(FILENAME)</i></dt> 
<dd>returns 1 if the specified FILENAME is a socket or 0 otherwise.</dd> 
<dt><i>is_dir(FILENAME)</i></dt> 
<dd>returns 1 if the specified FILENAME <br/> is a dir or 0 otherwise.</dd> 
<dt><i>is_exec(FILENAME)</i></dt> 
<dd>returns 1 if the specified FILENAME is executable or 0 otherwise.</dd> 
<dt><i>is_fifo(FILENAME)</i></dt> 
<dd>returns 1 if the specified FILENAME is a FIFO or 0 otherwise.</dd> 
<dt><i>is_blockdev(FILENAME)</i></dt> 
<dd>returns 1 if the specified FILENAME is a block special file or 0 otherwise.</dd> 
<dt><i>is_chardev(FILENAME)</i></dt> 
<dd>returns 1 if the specified FILENAME is a character special file or 0 otherwise.</dd> 
<dt><i>is_symlink(FILENAME)</i></dt> 
<dd>returns 1 if the specified FILENAME is a symlink or 0 otherwise.</dd> 
<dt><i>file_size(FILENAME, USE_STAT_NOT_LSTAT)</i></dt> 
<dd>returns the size of the specified FILENAME. If USE_STAT_NOT_LSTAT is True, <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) is used instead of <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2).  <pre>  Return value:
    -2 if file doesn't exist
    -1 if file is not a regular file
    filesize otherwise
    </pre> </dd> 
<dt><i>file_type(FILENAME, USE_STAT_NOT_LSTAT)</i></dt> 
<dd>returns a single letter that corrspond to the file type. If USE_STAT_NOT_LSTAT is True, <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) is used instead of <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2).  <pre>  Return value:
    -  --  regular file
    d  -- directory
    c  -- character device
    b  -- block device
    p  -- FIFO
    l  -- symlink
    s  -- socket
    </pre> </dd>
</dl>
<p>See example/demo_io for the sample of usage</p> <h3>isnum.awk</h3>
<dl> 
<dt><i>isnum (NUM)</i></dt> 
<dd>returns 1 if an argument is a number</dd>
</dl> <h3>match_br.awk</h3>
<dl> 
<dt><i>match_br(STRING, BR_OPEN, BR_CLOSE)</i></dt> 
<dd>return start position (or zero if failure) of the substring surrounded by balanced (), [], {} or similar characters Also sets RSTART and RLENGTH variables just like the standard 'match' function does <p>For example: <br/> print match_br(&quot;A (B (), C(D,C,F (), 123))&quot;, &quot;(&quot;, &quot;)&quot;) <br/> print RSTART, RLENGTH <br/> -| 3 <br/> -| 3 <br/> -| 24</p> </dd>
</dl> <h3>max.awk</h3>
<dl> 
<dt><i>max, max3, max4, max5</i></dt> 
<dd>maximum functions</dd> 
<dt><i>max_key(HASH, DFLT)</i></dt> 
<dd>returns a maximum key in HASH or DFLT if it is empty</dd> 
<dt><i>max_value(HASH, DFLT)</i></dt> 
<dd>returns a maximum value in HASH or DFLT if it is empty</dd> 
<dt><i>key_of_max_value(HASH, DFLT)</i></dt> 
<dd>returns A KEY OF maximum value in HASH or DFLT if it is empty</dd>
</dl> <h3>min.awk</h3>
<dl> 
<dt><i>min, min3, min4, min5</i></dt> 
<dd>minimum functions</dd> 
<dt><i>min_key(HASH, DFLT)</i></dt> 
<dd>returns a minimum key in HASH or DFLT if it is empty</dd> 
<dt><i>min_value(HASH, DFLT)</i></dt> 
<dd>returns a minimum value in HASH or DFLT if it is empty</dd> 
<dt><i>key_of_min_value(HASH, DFLT)</i></dt> 
<dd>returns A KEY OF minimum value in HASH or DFLT if it is empty</dd>
</dl> <h3>modinfo.awk</h3>
<p>This module provides the following variables</p>
<dl> 
<dt><i>MODC</i></dt> 
<dd>A number of modules (-f &lt;filename&gt;) passed to an awk interpreter</dd> 
<dt><i>MODV</i></dt> 
<dd>Array with [0..MODC) indexes of those modules</dd> 
<dt><i>MODMAIN</i></dt> 
<dd>Path to the main module, i.e. program filename</dd>
</dl>
<p>See example/demo_modinfo for the sample of usage</p> <h3>multisub.awk</h3>
<dl> 
<dt><i>multisub(STRING, SUBST_REPLS[, KEEP])</i></dt> 
<dd>is a substitution function. It searches for a list of substrings, specified in SUBST_REPL in a left-most longest order and (if found) replaces found fragments with appropriate replacement. SUBST_REPL format: &quot;SUBSTRING1:REPLACEMENT1 SUBSTRING2:REPLACEMENT2...&quot;. Three spaces separate substring:replacement pairs from each other. If KEEP is specified and some REPLACEMENT(N) is equal to it, then appropriate SUBSTRING(N) is treated as a regular expression and matched text is kept as is, i.e. not changed. <p>For example: <br/> print multisub(&quot;ABBABBBBBBAAB&quot;, &quot;ABB:c BBA:d AB:e&quot;) <br/> |- ccBBde</p> </dd>
</dl> <h3>pow.awk</h3>
<dl> 
<dt><i>pow (X, Y)</i></dt> 
<dd>returns the value of X to the exponent Y</dd>
</dl> <h3>power_getopt.awk</h3>
<p>power_getopt.awk module provides a very easy way to add options to AWK application and follows rules from SUS/POSIX &quot;Utility Syntax Guidelines&quot;</p>
<p>power_getopt.awk analyses '.begin-str help/.end-str' section in AWK program (main module), and processes options specified there. The following strings mean options: <br/> -X single letter option <br/> --XXX long option <br/> -X|--XXX single letter option with long synonym <br/> =X single letter option with argument <br/> =-XXX long option with argument <br/> =X|--XXX single letter option and long synonym with argument</p>
<p>If --help option was applied, usage information is printed (lines between &quot;.begin-str help&quot; and &quot;.end-str&quot;) replacing leading `=' character with `-'.</p>
<dl> 
<dt><i>getarg(OPT, DEFAULT)</i></dt> 
<dd>returns either 1 (option OPT was applied) or 0 (OPT was not applied) for options not accepting the argument, and either specified value or DEFAULT for options accepting the argument. <p>See example/demo_power_getopt for the sample of usage</p> </dd>
</dl> <h3>quicksort.awk</h3>
<dl> 
<dt><i>quicksort (src_array, dest_remap, start, end)</i></dt> 
<dd>The content of `src_array' is sorted using awk's rules for comparing values. Values with indices in range [start, end] are sorted. `src_array' array is not changed. Instead dest_remap array is generated such that  <pre>  Result:
    src_array [dest_remap [start]] &lt;=
       &lt;= src_array [dest_remap [start+1]] &lt;=
       &lt;= src_array [dest_remap [start+2]] &lt;= ... &lt;=
       &lt;= src_array [dest_remap [end]]
    </pre> <p>`quicksort' algorithm is used. Examples: see demo_quicksort and demo_quicksort2 executables</p> </dd> 
<dt><i>quicksort_values (src_hash, dest_remap)</i></dt> 
<dd>The same as `quicksort' described above, but hash values are sorted.  <pre>  Result: 
    src_hash [dest_remap [1]] &lt;=
       &lt;= src_hash [dest_remap [2]] &lt;=
       &lt;= src_hash [dest_remap [3]] &lt;= ... &lt;=
       &lt;= src_hash [dest_remap [count]]
    </pre> <p>`count', a number of elements in `src_hash', is a return value. Examples: see demo_quicksort* executables.</p> </dd> 
<dt><i>quicksort_indices (src_hash, dest_remap)</i></dt> 
<dd>The same as `quicksort' described above, but hash indices are sorted.  <pre>  Result:
    dest_remap [1] &lt;=
       &lt;= dest_remap [2] &lt;=
       &lt;= dest_remap [3] &lt;= ... &lt;=
       &lt;= dest_remap [count]
    </pre> <p>`count', a number of elements in `src_hash', is a return value.</p> </dd>
</dl> <h3>readfile.awk</h3>
<dl> 
<dt><i>readfile(FILENAME)</i></dt> 
<dd>read entire file and return its content as a string</dd>
</dl>
<p>See example/demo_readfile for the sample of usage</p> <h3>runcmd.awk</h3>
<dl> 
<dt><i>runcmd1 (CMD, OPTS, FILE)</i></dt> 
<dd>wrapper for <b>system()</b> function that runs a command CMD with options OPTS and one filename FILE. Unlike system(CMD &quot; &quot; OPTS &quot; &quot; FILE) the function runcmd1 handles correctly FILE containing spaces, single quote, double quote, tilde etc.</dd> 
<dt><i>xruncmd1 (FILE)</i></dt> 
<dd>safe wrapper for 'runcmd1'. awk exits with error if <b>runcmd1()</b> function failed.</dd>
</dl> <h3>shquote.awk</h3>
<dl> 
<dt><i>shquote(str)</i></dt> 
<dd>transforms the string `str' by adding shell escape and quoting characters to include it to the <b>system()</b> and <b>popen()</b> functions as an argument, so that the arguments will have the correct values after being evaluated by the shell. <p>For example: <br/> print shquote(&quot;file name.txt&quot;) <br/> |- 'file name.txt' <br/> print shquote(&quot;'&quot;) <br/> |- \' <br/> print shquote(&quot;Peter's&quot;) <br/> |- 'Peter'\''s' <br/> print shquote(&quot;*&amp;;&lt;&gt;#~&quot;) <br/> |- '*&amp;;&lt;&gt;#~'</p> </dd>
</dl>
<p>This module was inspired by NetBSD <b>shquote</b>(3) <br/> http://netbsd.gw.com/cgi-bin/man-cgi?shquote+3+NetBSD-current and <b>shquote</b>(1) by Alan Barrett <br/> http://ftp.sunet.se/pub/os/NetBSD/misc/apb/shquote.20080906/</p> <h3>sort.awk</h3>
<dl> 
<dt><i>sort (src, dest_remap, start, end)</i></dt> 
<dd>Call either heapsort function from heapsort.awk (if RUNAWK_SORTTYPE environment variable is &quot;heapsort&quot;) or quicksort from quicksort.awk (if RUNAWK_SORTTYPE is &quot;quicksort&quot;). Sorttype defaults to &quot;heapsort&quot;.</dd> 
<dt><i>sort_values (src, dest_remap)</i></dt> 
<dd>Call either heapsort_values function from heapsort.awk (if RUNAWK_SORTTYPE environment variable is &quot;heapsort&quot;) or quicksort_values from quicksort.awk (if RUNAWK_SORTTYPE is &quot;quicksort&quot;). Sorttype defaults to &quot;heapsort&quot;.</dd> 
<dt><i>sort_indices (src, dest_remap)</i></dt> 
<dd>Call either heapsort_indices function from heapsort.awk (if RUNAWK_SORTTYPE environment variable is &quot;heapsort&quot;) or quicksort_indices from quicksort.awk (if RUNAWK_SORTTYPE is &quot;quicksort&quot;). Sorttype defaults to &quot;heapsort&quot;.</dd>
</dl> <h3>str2regexp.awk</h3>
<dl> 
<dt><i>str2regex(STRING)</i></dt> 
<dd>returns a regular expression that matches given STRING</dd>
</dl>
<p>For example: <br/> print str2regexp(&quot;all special symbols: ^$(){}[].*+?|\\&quot;) <br/> -| all special symbols: [^][$][(][)][{][}][[]\][.][*][+][?][|]\\</p> <h3>tmpfile.awk</h3>
<p>This module provides a function `tmpfile' for generating temporary filenames. All these filenames are under temporary directory created (if necessary) by <b>runawk</b>(1) which is removed automatically during normal exit or when <b>runawk</b>(1) reveives SIGINT, SIGQUIT, SIGTERM, SIGHUP or SIGPIPE.</p>
<dl> 
<dt><b><i>tmpfile()</i></b><i></i></dt> 
<dd>returns a temporary file name.</dd> 
<dt><i>runawk_tmpdir</i></dt> 
<dd>global variable that keeps tempdir created by runawk -t</dd>
</dl>
<p>See example/demo_tmpfile for the sample of usage</p> <h3>tokenre.awk</h3>
<p>By default AWK splits input lines into tokens according to regular expression that defines &quot;spaces&quot; between tokens using special variable FS. In many situations it is more useful to define regular expressions for tokens themselves. This is what this module does.</p>
<dl> 
<dt><i>tokenre(STRING, REGEXP)</i></dt> 
<dd>extracts substrings from STRING according to REGEXP from the left to the right and assigns $1, $2 etc. and NF variable.</dd> 
<dt><i>tokenre0(REGEXP)</i></dt> 
<dd>Does the the same as `tokenre' but splits $0 instead.</dd> 
<dt><i>splitre(STRING, ARR, REGEXP)</i></dt> 
<dd>The same as `tokenre' but ARR[1], ARR[2]... are assigned. A number of extracted tokens is a return value.</dd> 
<dt><i>TRE</i></dt> 
<dd>global variable. If it is set to non-empty string, all input lines are split automatically.</dd>
</dl> <h3>trim.awk</h3>
<dl> 
<dt><i>trim_l(STRING)</i></dt> 
<dd>Removes leading Tab and Space characters from STRING and returns the result.</dd> 
<dt><i>trim_r(STRING)</i></dt> 
<dd>Removes Tab and Space characters at the end of STRING and returns the result.</dd> 
<dt><i>trim_c(STRING, REPL)</i></dt> 
<dd>Replaces sequences of Tab and Space characters in STRING with REPL and returns the result. If REPL is not specified, it defaults to single Space character.</dd> 
<dt><i>trim_lr(STRING)</i></dt> 
<dd>Equal to trim_l(trim_r(STRING))</dd> 
<dt><i>trim_lrc(STRING, REPL)</i></dt> 
<dd>Equal to trim_l(trim_r(trim_c(STRING, REPL)))</dd>
</dl>
<p>See example/demo_trim for the sample of usage</p> <h3>trim_in.awk</h3>
<p>As the name of this module says (_in suffix) this module reads and potentially changes input lines.</p>
<p>Leading, ending spaces and/or spaces in the middle of input lines are removed depending on TRIM variable. TRIM values: <br/> &quot;l&quot; - remove leading space characters <br/> &quot;r&quot; - remove ending space characters <br/> &quot;c&quot; - remove extra space characters in the middle of input lines <br/> &quot;lr&quot; - See l and r <br/> &quot;lrc&quot; - See l, r and c <br/> &quot;lc&quot; - See l and c <br/> &quot;cr&quot; - See c and r By default TRIM variable is set to &quot;lr&quot;. TRIM set to a single space character means no trimming.</p> <h3>xclose.awk</h3>
<dl> 
<dt><i>xclose(FILE)</i></dt> 
<dd>safe wrapper for 'close'. awk exits with error if <b>close()</b> function failed.</dd>
</dl> <h3>xgetline.awk</h3>
<dl> 
<dt><i>xgetline0([FILE])</i></dt> 
<dd>Safe analog to 'getline &lt; FILE' or 'getline' (if no FILE is specified). 0 at the end means that input line is assigned to $0.</dd> 
<dt><i>xgetline([FILE])</i></dt> 
<dd>Safe analog to 'getline __input &lt; FILE' and 'getline __input' (if no FILE is specified)</dd>
</dl>
<p>In both cases &quot;safe&quot; means that returned value is analysed and if it is less than zero (file reading error happens) program will be terminated emmidiately with appropriate error message sent to stderr. Both functions return zero if end of file is reached or non-zero otherwise.</p>
<p>Example: <br/> while (xgetline(&quot;/etc/passwd&quot;)){ <br/> print &quot;user: &quot; __input <br/> }</p> <h3>xsystem.awk</h3>
<dl> 
<dt><i>xsystem(FILE)</i></dt> 
<dd>safe wrapper for 'system'. awk exits with error if <b>system()</b> function failed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (c) 2007-2014 Aleksey Cheusov &lt;vle@gmx.net&gt;</p> <h2>BUGS/FEEDBACK</h2>
<p>Please send any comments, questions, bug reports etc. to me by e-mail or register them at sourceforge project home. Feature requests are also welcomed.</p> <h2>HOME</h2>
<p>&lt;http://sourceforge.net/projects/runawk/&gt;</p> <h2>SEE ALSO <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1)</h2>
