---
title: "recollq(1)"
name: "recollq"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recollq/"
description: "recollq – command line / standard output Recoll query command."
---

<p>recollq – command line / standard output Recoll query command.</p> <h2>SYNOPSIS</h2>
<p>recollq [ -c &lt;configdir&gt; ] [ -o | -f | -a ] [ -b ] [ -C ] [ -d ] [ -A ] [ -p | -q ] [ -e ] [ -m ] [ -n &lt;[first-]cnt&gt; ] [ -Q ] [ -s &lt;stemming language&gt; ] [ -S &lt;fldname&gt; ] [ -D ] [ -i &lt;additional index directory&gt; ] [ -F &lt;quoted space separated field name list&gt; ] [ --extract-to &lt;file path&gt; ] &lt;query string&gt;</p><p>recollq -P</p><h2>DESCRIPTION</h2>
<p>The <b>recollq</b> command will execute the Recoll query specified on the command line and print the results to the standard output. It is primarily designed for diagnostics, or piping the data to some other program. The basic format and its variations can be useful for command line querying. The -F option should exclusively be used for using the output data in another program, as it is the only one for which output is guaranteed to be fully parseable.</p>
<p>The <b>-c</b> option specifies the configuration directory name, overriding the default or $RECOLL_CONFDIR.</p>
<p>The query string is built by concatenating all arguments found at the end of the command line (after the options). It will be interpreted by default as a query language string. Quoting should be used as needed to escape characters that might be interpreted by the shell (ie: wildcards). <b>-a</b> is specified, the query string will be interpreted as an <i>all words</i> simple search query. If <b>-o</b> is specified, the query string will be interpreted as an <i>any word</i> simple search query. If <b>-f</b> is specified, the query string will be interpreted as a <i>file name</i> simple search query.</p>
<p><b>-b</b> (basic) can be specified to only print the result urls in the output stream.</p>
<p>If <b>-d</b> is set, the text for the result files contents will be dumped to stdout.</p>
<p>With <b>-C</b> the program will only show a single result for multiple identical documents (same data hash).</p>
<p>If <b>-m</b> is set, the whole metadata array will be dumped for each document.</p>
<p>If <b>-A</b> is set, the document abstracts will be printed. With an additional <b>-p</b> (or <b>-q</b> ) option, snippets with page numbers, (or line numbers), will be shown instead, if available.</p>
<p><b>-S</b> &lt;fieldname&gt; sorts the results according to the specified field. Use <b>-D</b> for descending order.</p>
<p><b>-n</b> &lt;[first-]cnt&gt; can be used to set the maximum number of results that should be printed. The default is 2000. Use a value of 0 for no limit. If the argument is of the form first-cnt, it also defines the first result to output (from 0).</p>
<p><b>-s</b> &lt;language&gt; selects the word stemming language. The value should match an existing stemming database (as set in the configuration or added with recollindex -s).</p>
<p><b>-i</b> &lt;extra dbdir&gt; adds the specified Xapian index to the set used for the query. Can be specified multiple times.</p>
<p><b>-F</b> &lt;space separated field list&gt; (one argument, e.g. &quot;author title&quot;) should be used for piping the data to another program. After 2 initial lines showing the actual query and the estimated result counts, it will print one line for each result document. Each line will have exactly the fields requested on the command line. Fields are encoded in base64 and separated by one space character. Empty fields are indicated by consecutive space characters. There is one additional space character at the end of each line.</p>
<p><b>--extract-to</b> &lt;file path&gt; Will extract the first result document of the query to the argument path, which must not exist. Use -n first-cnt to select the document.</p>
<p><b>recollq -P</b> (Period) will print the minimum and maximum modification years for documents in the index.</p>
 <h2>SEE ALSO</h2>
<p>recollindex(1) recollq(1) recoll.conf(5)</p>
