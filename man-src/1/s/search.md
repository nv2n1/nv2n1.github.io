---
title: "search++(1)"
name: "search"
section: "1"
letter: "s"
url: "/docs/linux/man/1-search/"
description: "search++ – SWISH++ searcher"
---

<p>search++ – SWISH++ searcher</p> <h2>SYNOPSIS</h2>
<pre><code>search++ [ options ] query</code></pre><h2>DESCRIPTION</h2>
<p><b>search++</b> is the SWISH++ searcher. It searches a previously generated index for the words specified in a query. In addition to running from the command-line, it can run as a daemon process functioning as a ``search++ server.''</p> <h2>QUERY INPUT</h2> <h3>Query Syntax</h3>
<p>The formal grammar of a query is:</p> <dl> 
<dt><i>query</i>:</dt> 
<dd><i>query relop meta</i> <br/> <i>meta</i></dd> 
<dt><i>meta</i>:</dt> 
<dd><i>meta_name</i> = <i>primary</i> <br/> <i>primary</i></dd> 
<dt><i>meta_name</i>:</dt> 
<dd><i>word</i></dd> 
<dt><i>primary</i>:</dt> 
<dd>(<i>query</i>) <br/> not <i>meta</i> <br/> <i>word</i> <br/> <i>word</i>*</dd> 
<dt><i>relop</i>:</dt> 
<dd>and <br/> near <br/> not near <br/> or <br/> <i>(empty)</i></dd>
</dl> <p>In practice, however, the query is the set of words sought after, possibly restricted to meta data, and possibly combined with the operators ``and,'' ``or,'' ``near,'' ``not,'' and ``not near.'' The asterisk (*) can be used as a wildcard character at the end of words. Note that an asterisk and parentheses are shell meta-characters and as such must either be escaped (backslashed) or quoted when passed to a shell.</p>
<p>Although syntactically legal, it is a semantic error to have ``near'' just before ``not'' since such queries are nonsensical, e.g.:</p>
 <pre>mouse near not computer
</pre> 
<p>Queries are evaluated in left-to-right order, i.e., ``and'' has the same precedence as ``or.'' For more about query syntax, see the EXAMPLES.</p> <h3>Character Mapping and Word Determination</h3>
<p>The same character mapping and word determination heuristics used by <b><a href="/docs/linux/man/1-index/">index++</a></b>(1) are used on queries prior to searching.</p> <h2>RESULTS OUTPUT</h2> <h3>Result Components</h3>
<p>The results are output either in ``classic'' or XML format. In either case, the components of the results are:</p>

<dl> 
<dt><i>rank</i></dt> 
<dd>An integer from 1 to 100.</dd> 
<dt><i>path-name</i></dt> 
<dd>The relative path to where the file was originally indexed.</dd> 
<dt><i>file-size</i></dt> 
<dd>The file's size in bytes.</dd> 
<dt><i>file-title</i></dt> 
<dd>If the file is of a format that can have titles (HTML, XHTML, LaTeX, mail, or Unix manual pages) and the title was extracted, then <i>file-title</i> is its title; otherwise, it is its filename.</dd>
</dl> <h3>Classic Results Format</h3>
<p>The ``classic'' results format is plain text as:</p>
 <pre><i>rank path-name file-size file-title</i>
</pre> 
<p>It can be parsed easily in Perl with:</p>
 <pre>($rank,$path,$size,$title) = split( / /, $_, 4 );
</pre> 
<p>(The separator can be changed via the <b>-R</b> or <b>--separator</b> options or the <b>ResultSeparator</b> variable.)</p>
<p>Prior to results lines, comment lines may also appear containing additional information about the query results. Comment lines are in the format of:</p>
 <pre># <i>comment-key</i>: <i>comment-value</i>
</pre> 
<p>The keys and values are:</p> <dl> 
<dt><b>ignored</b>: <i>stop-words</i></dt> 
<dd>The list of stop-words (separated by spaces) ignored in the query.</dd> 
<dt><b>not found</b>: <i>word</i></dt> 
<dd>The word was not found in the index.</dd> 
<dt><b>results</b>: <i>result-count</i></dt> 
<dd>The total number of results.</dd>
</dl> <h3>XML Results Format</h3>
<p>The XML results format is given by the DTD:</p>
 <pre>&lt;!ELEMENT SearchResults (IgnoredList?, ResultCount, ResultList?)&gt;
&lt;!ELEMENT IgnoredList (Ignored+)&gt;
&lt;!ELEMENT Ignored (#PCDATA)&gt;
&lt;!ELEMENT ResultCount (#PCDATA)&gt;
&lt;!ELEMENT ResultList (File+)&gt;
&lt;!ELEMENT File (Rank, Path, Size, Title)&gt;
&lt;!ELEMENT Rank (#PCDATA)&gt;
&lt;!ELEMENT Path (#PCDATA)&gt;
&lt;!ELEMENT Size (#PCDATA)&gt;                                                       &lt;!ELEMENT Title (#PCDATA)&gt;
</pre> 
<p>and by the XML schema located at:</p>
 <pre>http://homepage.mac.com/pauljlucas/software/swish/SearchResults/SearchResults.xsd
</pre> 
<p>For example:</p>
 <pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;us-ascii&quot;?&gt;
&lt;!DOCTYPE SearchResults SYSTEM
 &quot;http://homepage.mac.com/pauljlucas/software/swish/SearchResults.dtd&quot;&gt;
&lt;SearchResults
 xmlns=&quot;http://homepage.mac.com/pauljlucas/software/swish/SearchResults&quot;
 xmlns:xsi=&quot;http://www.w3.org/2001/XMLSchema-instance&quot;
 xsi:schemaLocation=&quot;http://homepage.mac.com/pauljlucas/software/swish/SearchResults
                     SearchResults.xsd&quot;&gt;
  &lt;IgnoredList&gt;
    &lt;Ignored&gt;<i>stop-word</i>&lt;/Ignored&gt;
    <i>...</i>
  &lt;/IgnoredList&gt;
  &lt;ResultCount&gt;42&lt;/ResultCount&gt;
  &lt;ResultList&gt;
    &lt;File&gt;
      &lt;Rank&gt;<i>rank</i>&lt;/Rank&gt;
      &lt;Path&gt;<i>path-name</i>&lt;/Path&gt;
      &lt;Size&gt;<i>file-size</i>&lt;/Size&gt;
      &lt;Title&gt;<i>file-title</i>&lt;/Title&gt;
    &lt;/File&gt;
    <i>...</i>
  &lt;/ResultList&gt;
&lt;/SearchResults&gt;
</pre>  <h2>RUNNING AS A DAEMON PROCESS</h2> <h3>Description</h3>
<p><b>search++</b> can alternatively run as a daemon process (via either the <b>-b</b> or <b>--daemon-type</b> options or the <b>SearchDaemon</b> variable) functioning as a ``search++ server'' by listening to a Unix domain socket (specified by either the <b>-u</b> or <b>--socket-file</b> options or the <b>SocketFile</b> variable), a TCP socket (specified by either the <b>-a</b> or <b>--socket-address</b> options or the <b>SocketAddress</b> variable), or both. Unix domain sockets are preferred for both performance and security. For search-intensive applications, such as a search engine on a heavily used web site, this can yield a large performance improvement since the start-up cost (<b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b>exec</b>(2), and initialization) is paid only once.</p>
<p>If the process was started with root privileges, it will give them away immediately after initialization and before servicing any requests.</p> <h3>Clients and Requests</h3>
<p>Search clients connect to a daemon via a socket and send a query in the same manner as on the command line (including the first word being ``search++''). The only exception is that shell meta-characters <i>must not</i> be escaped (backslashed) since no shell is involved. Search results are returned via the same socket. See the EXAMPLES.</p> <h3>Multithreading</h3>
<p>A daemon can serve multiple query requests simultaneously since it is multi-threaded. When started, it ``pre-threads'' meaning that it creates a pool of threads in advance that service an indefinite number of requests as a further performance improvement since a thread is not created and destroyed per request.</p>
<p>There is an initial, minimum number of threads in the thread pool. The number of threads grows dynamically when there are more requests than threads, but not more than a specified maximum to prevent the server from thrashing. (See the <b>-t</b>, <b>--min-threads</b>, <b>-T</b>, and <b>--max-threads</b> options or the <b>ThreadsMin</b> or <b>ThreadsMax</b> variables.) If the number of threads reaches the maximum, subsequent requests are queued until existing threads become available to service them after completing in-progress requests. (See either the <b>-q</b> or <b>--queue-size</b> options or the <b>SocketQueueSize</b> variable.)</p>
<p>If there are more than the minimum number of threads and some remain idle longer than a specified timeout period (because the number of requests per unit time has dropped), then threads will die off until the pool returns to its original minimum size. (See either the <b>-O</b> or <b>--thread-timeout</b> options or the <b>ThreadTimeout</b> variable.)</p> <h3>Restrictions</h3>
<p>A single daemon can search only a single index. To search++ multiple indices concurrently, multiple daemons can be run, each searching its own index and using its own socket. An index <i>must not</i> be modified or deleted while a daemon is using it.</p> <h2>OPTIONS</h2>
<p>Options begin with either a `-' for short options or a ``--'' for long options. Either a `-' or ``--'' by itself explicitly ends the options; however, the difference is that `-' is returned as the first non-option whereas ``--'' is skipped entirely. Either short or long options may be used. Long option names may be abbreviated so long as the abbreviation is unambiguous.</p>
<p>For a short option that takes an argument, the argument is either taken to be the remaining characters of the same option, if any, or, if not, is taken from the next option unless said option begins with a `-'.</p>
<p>Short options that take no arguments can be grouped (but the last option in the group can take an argument), e.g., -Bq511 is equivalent to -B -q 511.</p>
<p>For a long option that takes an argument, the argument is either taken to be the characters after a `=', if any, or, if not, is taken from the next option unless said option begins with a `-'.</p>
<dl> 
<dt><b>-?</b></dt> 
<dd></dd> 
<dt><b>--help</b></dt> 
<dd>Print the usage (``help'') message and exit.</dd> 
<dt><b>-a</b><i>a</i></dt> 
<dd></dd> 
<dt><b>--socket-address=</b><i>a</i></dt> 
<dd>When running as a daemon, the address, <i>a</i>, to listen to for TCP requests. (Default is all IP addresses and port 1967.) The address argument is of the form:  </dd>
</dl>
<p><b>[</b> <i>host</i> : <b>]</b> <i>port</i></p>
<dl> 
<dt><b> </b></dt> 
<dd>that is: an optional host and colon followed by a port number. The <i>host</i> may be one of a host name, an IP address, or the * character meaning ``any IP address.'' Omitting the <i>host</i> and colon also means ``any IP address.''</dd> 
<dt><b>-b</b><i>t</i></dt> 
<dd></dd> 
<dt><b>--daemon-type=</b><i>t</i></dt> 
<dd>Run as a daemon process. (Default is not to.) The type, <i>t</i>, is one of:</dd>
</dl> <dl> 
<dt>none</dt> 
<dd>Same as not specifying the option at all. (This does not purport to be useful, but rather consistent with the types that can be specified to the <b>SearchDaemon</b> variable.)</dd> 
<dt>tcp</dt> 
<dd>Listen on a TCP socket (see the <b>-a</b> option).</dd> 
<dt>unix</dt> 
<dd>Listen on a Unix domain socket (see the <b>-u</b> option).</dd> 
<dt>both</dt> 
<dd>Listen on both.</dd>
</dl><dl> 
<dt><b> </b></dt> 
<dd>By default, if executed from the command-line, <b>search++</b> appears to return immediately; however, it has merely detached from the terminal and put itself into the background. There is no need to follow the command with an `&amp;'.</dd> 
<dt><b>-B</b></dt> 
<dd></dd> 
<dt><b>--no-background</b></dt> 
<dd>When running as a daemon process, do not detach from the terminal and run in the background. (Default does.)</dd>
<dd>The reason not to run in the background is so a wrapper script can see if the process dies for any reason and automatically restart it.</dd> 
 
<dd>This option is implied by the <b>-X</b> or <b>--launchd</b> options.</dd></dl>
<dl> 
<dt><b>-c</b><i>f</i></dt> 
<dd></dd> 
<dt><b>--config-file=</b><i>f</i></dt> 
<dd>The name of the configuration file, <i>f</i>, to use. (Default is swish++.conf in the current directory.) A configuration file is not required: if none is specified and the default does not exist, none is used; however, if one is specified and it does not exist, then this is an error.</dd> 
<dt><b>-d</b></dt> 
<dd></dd> 
<dt><b>--dump-words</b></dt> 
<dd>Dump the query word indices to standard output and exit. Wildcards are not permitted.</dd> 
<dt><b>-D</b></dt> 
<dd></dd> 
<dt><b>--dump-index++</b></dt> 
<dd>Dump the entire word index to standard output and exit.</dd> 
<dt><b>-F</b><i>f</i></dt> 
<dd></dd> 
<dt><b>--format=</b><i>f</i></dt> 
<dd>The format, <i>f</i>, search results are output in. The format is either classic or XML. (Default is classic.)</dd> 
<dt><b>-G</b><i>s</i></dt> 
<dd></dd> 
<dt><b>--group=</b><i>s</i></dt> 
<dd>The group, <i>s</i>, to switch the process to after starting and only if started as root. (Default is nobody.)</dd> 
<dt><b>-i</b><i>f</i></dt> 
<dd></dd> 
<dt><b>--index-file=</b><i>f</i></dt> 
<dd>The name of the index file, <i>f</i>, to use. (Default is swish++.index in the current directory.)</dd> 
<dt><b>-m</b><i>n</i></dt> 
<dd></dd> 
<dt><b>--max-results=</b><i>n</i></dt> 
<dd>The maximum number of results, <i>n</i>, to return. (Default is 100.)</dd> 
<dt><b>-M</b></dt> 
<dd></dd> 
<dt><b>--dump-meta</b></dt> 
<dd>Dump the meta-name index to standard output and exit.</dd> 
<dt><b>-n</b><i>n</i></dt> 
<dd></dd> 
<dt><b>--near=</b><i>n</i></dt> 
<dd>The maximum number of words apart, <i>n</i>, two words can be to be considered ``near'' each other in queries using near. (Default is 10.)</dd> 
<dt><b>-o</b><i>s</i></dt> 
<dd></dd> 
<dt><b>--socket-timeout=</b><i>s</i></dt> 
<dd>The number of seconds, <i>s</i>, a sarch client has to complete a query request before the socket connection is closed. (Default is 10.) This is to prevent a client from connecting, not completing a request, and causing the thread servicing the request to wait forever.</dd> 
<dt><b>-O</b><i>s</i></dt> 
<dd></dd> 
<dt><b>--thread-timeout=</b><i>s</i></dt> 
<dd>The number of seconds, <i>s</i>, until an idle spare thread dies while running as a daemon. (Default is 30.)</dd> 
<dt><b>-p</b><i>n</i></dt> 
<dd></dd> 
<dt><b>--word-percent=</b><i>n</i></dt> 
<dd>The maximum percentage, <i>n</i>, of files a word may occur in before it is discarded as being too frequent. (Default is 100.) If you want to keep all words regardless, specify 101.</dd> 
<dt><b>-P</b><i>f</i></dt> 
<dd></dd> 
<dt><b>--pid-file=</b><i>f</i></dt> 
<dd>The name of the file to record the process ID of <b>search++</b> if running as a daemon. (Default is none.)</dd> 
<dt><b>-q</b><i>n</i></dt> 
<dd></dd> 
<dt><b>--queue-size=</b><i>n</i></dt> 
<dd>The maximum number of socket connections to queue. (Default is 511.)</dd> 
<dt><b>-r</b><i>n</i></dt> 
<dd></dd> 
<dt><b>--skip-results=</b><i>n</i></dt> 
<dd>The initial number of results, <i>n</i>, to skip. (Default is 0.) Used in conjunction with <b>-m</b> or <b>--max-results</b>, results can be returned in ``pages.''</dd> 
<dt><b>-R</b><i>s</i></dt> 
<dd></dd> 
<dt><b>--separator=</b><i>s</i></dt> 
<dd>The classic result separator string. (Default is &quot; &quot;.)</dd> 
<dt><b>-s</b></dt> 
<dd></dd> 
<dt><b>--stem-words</b></dt> 
<dd>Perform stemming (suffix stripping) on words during the search. Words that end in the wildcard character are not stemmed. (Default is no.)</dd> 
<dt><b>-S</b></dt> 
<dd></dd> 
<dt><b>--dump-stop</b></dt> 
<dd>Dump the stop-word index to standard output and exit.</dd> 
<dt><b>-t</b><i>n</i></dt> 
<dd></dd> 
<dt><b>--min-threads=</b><i>n</i></dt> 
<dd>Minimum number of threads to maintain while running as a daemon.</dd> 
<dt><b>-T</b><i>n</i></dt> 
<dd></dd> 
<dt><b>--max-threads=</b><i>n</i></dt> 
<dd>Maximum number of threads to allow while running as a daemon.</dd> 
<dt><b>-u</b><i>f</i></dt> 
<dd></dd> 
<dt><b>--socket-file=</b><i>f</i></dt> 
<dd>The name of the Unix domain socket file to use while running as a daemon. (Default is /tmp/search.socket.)</dd> 
<dt><b>-U</b><i>s</i></dt> 
<dd></dd> 
<dt><b>--user=</b><i>s</i></dt> 
<dd>The user, <i>s</i>, to switch the process to after starting and only if started as root. (Default is nobody.)</dd> 
<dt><b>-V</b></dt> 
<dd></dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number of <b>SWISH++</b> to standard output and exit.</dd> 
<dt><b>-w</b><i>n</i><b>[,</b><i>c</i><b>]</b></dt> 
<dd></dd> 
<dt><b>--window=</b><i>n</i><b>[,</b><i>c</i><b>]</b></dt> 
<dd>Dump a ``window'' of at most <i>n</i> lines around each query word matching <i>c</i> characters. Wildcards are not permitted. (Default for <i>c</i> is 0.) Every window ends with a blank line.</dd> 
<dt><b>-X</b></dt> 
<dd></dd> 
<dt><b>--launchd</b></dt> 
<dd>If run as a daemon process, cooperate with Mac OS X's <b>launchd</b>(8) by not ``daemonizing'' itself since <b>launchd</b>(8) handles that. This option implies the <b>-B</b> or <b>--no-background</b> options.</dd>
<dd>This option is available only under Mac OS X, should be used only for version 10.4 (Tiger) or later, and only when <b>search++</b> will be started via <b>launchd</b>(8).</dd></dl> <h2>CONFIGURATION FILE</h2>
<p>The following variables can be set in a configuration file. Variables and command-line options can be mixed, the latter taking priority.</p>
 <dl> 
<dt><b>Group</b></dt> 
<dd>Same as <b>-G</b> or <b>--group</b></dd> 
<dt><b>IndexFile</b></dt> 
<dd>Same as <b>-i</b> or <b>--index-file</b></dd> 
<dt><b>LaunchdCooperation</b></dt> 
<dd>Same as <b>-X</b> or <b>--launchd</b></dd> 
<dt><b>PidFile</b></dt> 
<dd>Same as <b>-P</b> or <b>--pid-file</b></dd> 
<dt><b>ResultSeparator</b></dt> 
<dd>Same as <b>-R</b> or <b>--separator</b></dd> 
<dt><b>ResultsFormat</b></dt> 
<dd>Same as <b>-F</b> or <b>--format</b></dd> 
<dt><b>ResultsMax</b></dt> 
<dd>Same as <b>-m</b> or <b>--max-results</b></dd> 
<dt><b>SearchBackground</b></dt> 
<dd>Same as <b>-B</b> or <b>--no-background</b></dd> 
<dt><b>SearchDaemon</b></dt> 
<dd>Same as <b>-b</b> or <b>--daemon-type</b></dd> 
<dt><b>SocketAddress</b></dt> 
<dd>Same as <b>-a</b> or <b>--socket-address</b></dd> 
<dt><b>SocketFile</b></dt> 
<dd>Same as <b>-u</b> or <b>--socket-file</b></dd> 
<dt><b>SocketQueueSize</b></dt> 
<dd>Same as <b>-q</b> or <b>--queue-size</b></dd> 
<dt><b>SocketTimeout</b></dt> 
<dd>Same as <b>-o</b> or <b>--socket-timeout</b></dd> 
<dt><b>StemWords</b></dt> 
<dd>Same as <b>-s</b> or <b>--stem-words</b></dd> 
<dt><b>ThreadsMax</b></dt> 
<dd>Same as <b>-T</b> or <b>--max-threads</b></dd> 
<dt><b>ThreadsMin</b></dt> 
<dd>Same as <b>-t</b> or <b>--min-threads</b></dd> 
<dt><b>ThreadTimeout</b></dt> 
<dd>Same as <b>-O</b> or <b>--thread-timeout</b></dd> 
<dt><b>User</b></dt> 
<dd>Same as <b>-U</b> or <b>--user</b></dd> 
<dt><b>WordFilesMax</b></dt> 
<dd>Same as <b>-f</b> or <b>--word-files</b></dd> 
<dt><b>WordPercentMax</b></dt> 
<dd>Same as <b>-p</b> or <b>--word-percent</b></dd> 
<dt><b>WordsNear</b></dt> 
<dd>Same as <b>-n</b> or <b>--near</b></dd>
</dl> <h2>EXAMPLES</h2> <h3>Simple Queries</h3>
<p>The query:</p>
 <pre>computer mouse
</pre> 
<p>is the same as and short for:</p>
 <pre>computer and mouse
</pre> 
<p>(because ``and'' is implicit) and would return only those documents that contain both words. The query:</p>
 <pre>cat or kitten or feline
</pre> 
<p>would return only those documents regarding cats. The query:</p>
 <pre>mouse and computer or keyboard
</pre> 
<p>is the same as:</p>
 <pre>(mouse and computer) or keyboard
</pre> 
<p>(because queries are evaluated left-to-right) in that they will both return only those documents regarding either mice attached to a computer or any kind of keyboard. However, neither of those is the same as:</p>
 <pre>mouse and (computer or keyboard)
</pre> 
<p>that would return only those documents regarding mice (including the rodents) and either a computer or a keyboard.</p> <h3>Queries Using Wildcards</h3>
<p>The query:</p>
 <pre>comput*
</pre> 
<p>would return only those documents that contain words beginning with ``comput'' such as ``computation,'' ``computational,'' ``computer,'' ``computerize,'' ``computing,'' and others. Wildcarded words can be used anywhere ordinary words can be. The query:</p>
 <pre>comput* (medicine or doctor*)
</pre> 
<p>would return only those documents that contain something about computer use in medicine or by doctors.</p> <h3>Queries Using ``not''</h3>
<p>The query:</p>
 <pre>mouse or mice and not computer*
</pre> 
<p>would return only those documents regarding mice (the rodents) and not the kind attached to a computer.</p> <h3>Queries Using ``near''</h3>
<p>Using ``near'' is the same as using ``and'' except that it not only requires both words to be in the documents, but that they be <i>near</i> each other, i.e., it returns potentially fewer documents than the corresponding ``and'' query. The query:</p>
 <pre>computer near mouse
</pre> 
<p>would return only those documents where both words are near each other. They query:</p>
 <pre>mouse near (computer or keyboard)
</pre> 
<p>is the same as:</p>
 <pre>(mouse near computer) or (mouse near keyboard)
</pre> 
<p>i.e., ``near'' gets <i>distributed</i> across parenthesized subqueries.</p> <h3>Queries Using ``not near''</h3>
<p>Using ``not near'' is the same as using ``and not'' except that it allows the right-hand side words to be in the documents, just <i>not near</i> the left-hand side words, i.e., it returns potentially more documents than the corresponding ``and not'' query. Of course the word(s) on the right-hand side need not be in the documents at all, i.e., they would be considered ``infinitely far'' apart. The query:</p>
 <pre>mouse or mice not near computer*
</pre> 
<p>would return only those documents regarding mice (the rodents) more effectively than the query:</p>
 <pre>mouse or mice and not computer*
</pre> 
<p>because the latter would exclude documents about mice (the rodents) where computers just so happened to be mentioned in the same documents.</p> <h3>Queries Using Meta Data</h3>
<p>The query:</p>
 <pre>author = hawking
</pre> 
<p>would return only those documents whose author attribute contains ``hawking.'' The query:</p>
 <pre>author = hawking radiation
</pre> 
<p>would return only those documents regarding radiation whose author attribute contains ``hawking.'' The query:</p>
 <pre>author = (stephen hawking)
</pre> 
<p>would return only those documents whose author is Stephen Hawking. The query:</p>
 <pre>author = (stephen hawking) or (black near hole*)
</pre> 
<p>would return only those documents whose author is Stephen Hawking or that contain the word ``black'' near ``hole'' or ``holes'' regardless of the author. Note that the second set of parentheses are necessary otherwise the query would have been the same as:</p>
 <pre>(author = (stephen hawking) or black) near hole*
</pre> 
<p>that would have additionally required both ``stephen'' and ``hawking'' to be near ``hole'' or ``holes.''</p> <h3>Sending Queries to a Search Daemon</h3>
<p>To send a query request to a sarch daemon using Perl, first open the socket and connect to the daemon (see [Wall], pp. 439-440):</p>
 <pre>use Socket;
$SocketFile = '/tmp/search.socket';
socket( SEARCH, PF_UNIX, SOCK_STREAM, 0 ) or
	die &quot;can not open socket: $!\n&quot;;
connect( SEARCH, sockaddr_un( $SocketFile ) ) or
	die &quot;can not connect to \&quot;$SocketFile\&quot;: $!\n&quot;;
</pre> 
<p>Autoflush <i>must</i> be set for the socket filehandle (see [Wall], p. 781), otherwise the server thread will hang since I/O buffering will wait for the buffer to fill that will never happen since queries are short:</p>
 <pre>select( (select( SEARCH ), $| = 1)[0] );
</pre> 
<p>Next, send a query request (beginning with the word ``search++'' and any options just as with a command-line) to the daemon via the socket filehandle making sure to include a trailing newline since the server reads an entire line of input (so therefore it looks and waits for a newline):</p>
 <pre>$query = 'mouse and computer';
print SEARCH &quot;search++ $query\n&quot;;
</pre> 
<p>Finally, read the results back and print them:</p>
 <pre>print while &lt;SEARCH&gt;;
close( SEARCH );
</pre> 
 <h2>EXIT STATUS</h2>
<p>Exits with one of the values given below:</p>
 <dl> 
<dt>0</dt> 
<dd>Success.</dd> 
<dt>1</dt> 
<dd>Error in configuration file.</dd> 
<dt>2</dt> 
<dd>Error in command-line options.</dd> 
<dt>40</dt> 
<dd>Unable to read index file.</dd> 
<dt>50</dt> 
<dd>Malformed query.</dd> 
<dt>51</dt> 
<dd>Attempted ``near'' search++ without word-position data.</dd> 
<dt>60</dt> 
<dd>Could not write to PID file.</dd> 
<dt>61</dt> 
<dd>Host or IP address is invalid or nonexistent.</dd> 
<dt>62</dt> 
<dd>Could not open a TCP socket.</dd> 
<dt>63</dt> 
<dd>Could not open a Unix domain socket.</dd> 
<dt>64</dt> 
<dd>Could not <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2) a Unix domain socket file.</dd> 
<dt>65</dt> 
<dd>Could not <b><a href="/docs/linux/man/3-bind/">bind</a></b>(3) to a TCP socket.</dd> 
<dt>66</dt> 
<dd>Could not <b><a href="/docs/linux/man/3-bind/">bind</a></b>(3) to a Unix domain socket.</dd> 
<dt>67</dt> 
<dd>Could not <b><a href="/docs/linux/man/3-listen/">listen</a></b>(3) to a TCP socket.</dd> 
<dt>68</dt> 
<dd>Could not <b><a href="/docs/linux/man/3-listen/">listen</a></b>(3) to a Unix domain socket.</dd> 
<dt>69</dt> 
<dd>Could not <b><a href="/docs/linux/man/3-select/">select</a></b>(3).</dd> 
<dt>70</dt> 
<dd>Could not <b><a href="/docs/linux/man/3-accept/">accept</a></b>(3) a socket connection.</dd> 
<dt>71</dt> 
<dd>Could not <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) child process.</dd> 
<dt>72</dt> 
<dd>Could not change directory to /.</dd> 
<dt>73</dt> 
<dd>Could not create thread.</dd> 
<dt>74</dt> 
<dd>Could not create thread key.</dd> 
<dt>75</dt> 
<dd>Could not detach thread.</dd> 
<dt>76</dt> 
<dd>Could not initialize thread condition.</dd> 
<dt>77</dt> 
<dd>Could not initialize thread mutex.</dd> 
<dt>78</dt> 
<dd>Could not switch to user.</dd> 
<dt>79</dt> 
<dd>Could not switch to group.</dd>
</dl> <h2>CAVEATS</h2>
<dl> 
<dt>1.</dt> 
<dd>Stemming can be done <b>only</b> when searching through and index of files that are in English because the Porter stemming algorithm used only stems English words.</dd> 
<dt>2.</dt> 
<dd>When run as a daemon using a TCP socket, there are no security restrictions on who may connect and search++. The code to implement domain and IP address restrictions isn't worth it since such things are better handled by firewalls and routers.</dd> 
<dt>3.</dt> 
<dd>XML output can currently only be obtained for actual search results and not word, index, meta-name, or stop-word dumps.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>swish++.conf</dt> 
<dd>default configuration file name</dd> 
<dt>swish++.index</dt> 
<dd>default index file name</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-index/">index++</a></b>(1), <b><a href="/docs/linux/man/1-perlfunc/">perlfunc</a></b>(1), <b>exec</b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), <b><a href="/docs/linux/man/3-accept/">accept</a></b>(3), <b><a href="/docs/linux/man/3-bind/">bind</a></b>(3), <b><a href="/docs/linux/man/3-listen/">listen</a></b>(3), <b><a href="/docs/linux/man/3-select/">select</a></b>(3), <b>swish++.conf</b>(5), <b>launchd</b>(8), <b>searchmonitor</b>(8)</p>
<p>Tim Bray, et al. <i>Extensible Markup Language (XML) 1.0</i>, February 10, 1998.</p>
<p>Bradford Nichols, Dick Buttlar, and Jacqueline Proulx Farrell. <i>Pthreads Programming</i>, O'Reilly &amp; Associates, Sebastopol, CA, 1996.</p>
<p>M.F. Porter. ``An Algorithm For Suffix Stripping,'' <i>Program</i>, 14(3), July 1980, pp. 130-137.</p>
<p>W. Richard Stevens. <i>Unix Network Programming, Vol 1, 2nd ed.</i>, Prentice-Hall, Upper Saddle River, NJ, 1998.</p>
<p>Larry Wall, et al. <i>Programming Perl, 3rd ed.</i>, O'Reilly &amp; Associates, Inc., Sebastopol, CA, 2000.</p> <h2>AUTHOR</h2>
<p>Paul J. Lucas &lt;<i>pauljlucas@mac.com</i>&gt;</p>
