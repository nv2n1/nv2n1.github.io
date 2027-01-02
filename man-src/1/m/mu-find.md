---
title: "mu-find(1)"
name: "mu-find"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-find/"
description: "mu-find – find e-mail messages in the mu database."
---

<p>mu-find – find e-mail messages in the <b>mu</b> database.</p> <h2>SYNOPSIS</h2>
<pre><code>mu [COMMON-OPTIONS] find [OPTIONS] SEARCH_EXPRESSION</code></pre><h2>DESCRIPTION</h2>
<p><b>mu find</b> is the <b>mu</b> command for searching e-mail message that were stored earlier using <b>mu index</b>(1).</p> <h2>SEARCHING MAIL</h2>
<p><b>mu find</b> starts a search for messages in the database that match some search pattern. The search patterns are described in detail in <b>mu-query</b>(7).</p>

<p>For example:</p>
 <pre>$ mu find subject:snow and date:2009..
</pre> 
<p>would find all messages in 2009 with `snow' in the subject field, e.g:</p>
 <pre>2009-03-05 17:57:33 EET Lucia  &lt;lucia@example.com&gt; running in the snow
2009-03-05 18:38:24 EET Marius &lt;marius@foobar.com&gt; Re: running in the snow
</pre> 
<p>This uses the default, <b>plain</b> output (implicitly, <b>--format=plain)</b>. For other output formats (such as symlinks, XML, s-expressions or JSON), see the discussion of <b>--format</b> in the <b>OPTIONS</b>-section below.</p>

<p>The search pattern is taken as a command-line parameter. If the search parameter consists of multiple parts (as in the example) they are treated as if there were a logical <b>and</b> between them.</p>

<p>For details on the possible queries, see <b>mu-query</b>(7).</p> <h2>FIND OPTIONS</h2>
<p>Note, some of the important options are described in the <b>mu</b>(1) manual page and not here, as they apply to multiple <b>mu</b> commands.</p>

<p>The <b>find</b>-command has various options that influence the way <b>mu</b> displays the results. If you don't specify anything, the defaults are <b>--fields=&quot;d f s&quot;</b>, <b>--sortfield=date</b> and <b>--reverse</b>.</p> <h3>-f, --fields <i>fields</i></h3>
<p>Specifies a string that determines which fields are shown in the output. This string consists of a number of characters (such as 's' for subject or 'f' for from), which will replace with the actual field in the output. Fields that are not known will be output as-is, allowing for some simple formatting.</p>

<p>For example:</p>
 <pre>$ mu find subject:snow --fields &quot;d f s&quot;
</pre> 
<p>lists the date, subject and sender of all messages with `snow' in the their subject.</p>

<p>The table of replacement characters is super-set of the list mentioned for search parameters, such as:</p> <pre>t       *t*o: recipient
d       Sent *d*ate of the message
f       Message sender (*f*rom:)
g       Message flags (fla*g*s)
l       Full path to the message (*l*ocation)
s       Message *s*ubject
i       Message-*i*d
m       *m*aildir
</pre> 
<p>For the complete list, try the command: <b>mu info fields</b>.</p>

<p>The message flags are described in <b>mu-query</b>(7). As an example, a message which is `seen', has an attachment and is signed has <b>asz</b> as its corresponding output string, while an encrypted new message has <b>nx</b>.</p> <h3>-s, --sortfield <i>field</i> and -z,--reverse</h3>
<p>Specify the field to sort the search results by and the direction (i.e., `reverse' means that the sort should be reverted - Z-A). Examples include:</p>
 <pre>cc,c            Cc (carbon-copy) recipient(s)
date,d          Message sent date
from,f          Message sender
maildir,m       Maildir
msgid,i         Message id
prio,p          Message priority
subject,s       Message subject
to,t            To:-recipient(s)
</pre> 
<p>For the complete list, try the command: <b>mu info fields</b>.</p>

<p>Thus, for example, to sort messages by date, you could specify:</p>
 <pre>$ mu find fahrrad --fields &quot;d f s&quot; --sortfield=date --reverse
</pre> 
<p>Note, if you specify a sortfield, by default, messages are sorted in reverse (descending) order (e.g., from lowest to highest). This is usually a good choice, but for dates it may be more useful to sort in the opposite direction.</p> <h3>-n, --maxnum <i>number</i></h3>
<p>If <i>number</i> &gt; 0, display maximally that number of entries. If not specified, all matching entries are displayed.</p> <h3>--summary-len <i>number</i></h3>
<p>If <i>number</i> &gt; 0, use that number of lines of the message to provide a summary.</p> <h3>--format plain|links|xml|sexp|json|json2</h3>
<p>Output results in the specified format.</p>

<dl> 
<dt>—</dt> 
<dd>The default is <b>plain</b>, i.e., normal output with one line per message.</dd> 
<dt>—</dt> 
<dd><b>links</b> outputs the results as a maildir with symbolic links to the found messages. This enables easy integration with mail-clients (see below for more information). This requires <b>--linksdir</b>.</dd> 
<dt>—</dt> 
<dd><b>xml</b> formats the search results as XML.</dd> 
<dt>—</dt> 
<dd><b>sexp</b> formats the search results as an s-expression as used in Lisp programming environments.</dd> 
<dt>—</dt> 
<dd><b>json</b> formats the output as JSON; it is a direct translation of the <b>sexp</b> format</dd> 
<dt>—</dt> 
<dd><b>json2</b> is a slightly more idiomatic JSON, for now the only difference with <b>json</b> is that the latter avoids the ':' prefix in key-names (e.g., &quot;subject&quot; instead of &quot;:subject&quot;). <b>json2</b> is still experimental.</dd>
</dl> <h3>--linksdir <i>dir</i> and -c, --clearlinks</h3>
<p>When using <b>--format=links</b>, output the results as a maildir with symbolic links to the found messages. This enables easy integration with mail-clients (see below for more information). <b>mu</b> will create the maildir if it does not exist yet.</p>

<p>If you specify <b>--clearlinks</b>, existing symlinks will be cleared from the target directories; this allows for re-use of the same maildir. However, this option will delete any symlink it finds, so be careful.</p>
 <pre>$ mu find grolsch --format=links --linksdir=~/Maildir/search --clearlinks
</pre> 
<p>stores links to found messages in <i>~/Maildir/search</i>. If the directory does not exist yet, it will be created. Note: when <b>mu</b> creates a Maildir for these links, it automatically inserts a <i>.noindex</i> file, to exclude the directory from <b>mu</b> <b>index</b>.</p> <h3>--after <i>timestamp</i></h3>
<p>Only show messages whose message files were last modified (<b>mtime</b>) after <i>timestamp</i>. <i>timestamp</i> is a UNIX <b>time_t</b> value, the number of seconds since 1970-01-01 (in UTC).</p>

<p>From the command line, you can use the <b>date</b> command to get this value. For example, only consider messages modified (or created) in the last 5 minutes, you could specify</p> <pre>--after=`date +%s --date='5 min ago'`
</pre> <p>This is assuming the GNU <b>date</b> command.</p> <h3>--exec <i>command</i></h3>
<p>The <b>--exec</b> option causes <i>command</i> to be executed on each matched message; for example, to see the raw text of all messages matching `milkshake', you could use:</p> <pre>$ mu find milkshake --exec='less'
</pre> <p>which is roughly equivalent to:</p> <pre>$ mu find milkshake --fields=&quot;l&quot; | xargs less
</pre> <h3>-b, --bookmark <i>bookmark</i></h3>
<p>Use a bookmarked search query. Using this option, a query from your bookmark file will be prepended to other search queries. See <b>mu-bookmarks</b>(5) for the details of the bookmarks file.</p> <h3>-u, --skip-dups</h3>
<p>Whenever there are multiple messages with the same message-id field, only show the first one. This is useful if you have copies of the same message, which is a common occurrence when using e.g. Gmail together with <b>offlineimap</b>.</p> <h3>-r, --include-related</h3>
<p>Include messages being referred to by the matched messages -- i.e.. include messages that are part of the same message thread as some matched messages. This is useful if you want Gmail-style `conversations'.</p> <h3>-t, --threads</h3>
<p>Show messages in a `threaded' format -- that is, with indentation and arrows showing the conversation threads in the list of matching messages. When using this, sorting is chronological (by date), based on the newest message in a thread.</p>

<p>Messages in the threaded list are indented based on the depth in the discussion, and are prefix with a kind of arrow with thread-related information about the message, as in the following table:</p> <pre>|             | normal | orphan | duplicate |
|-------------+--------+--------+-----------|
| first child | `-&gt;    | `*&gt;    | `=&gt;       |
| other       | |-&gt;    | |*&gt;    | |=&gt;       |
</pre> 
<p>Here, an `orphan' is a message without a parent message (in the list of matches), and a duplicate is a message whose message-id was already seen before; not this may not really be the same message, if the message-id was copied.</p>

<p>The algorithm used for determining the threads is based on Jamie Zawinksi's description: <i>http://www.jwz.org/doc/threading.html</i></p> <h3>-a,--analyze</h3>
<p>Instead of executing the query, analyze it by show the parse-tree s-expression and a stringified version of the Xapian query. This can help users to determine how <b>mu</b> interprets some query.</p>

<p>The output of this command are differ between versions, but should be helpful nevertheless.</p> <h3>--muhome</h3>
<p>Use a non-default directory to store and read the database, write the logs, etc. By default, <b>mu</b> uses the XDG Base Directory Specification (e.g. on GNU/Linux this defaults to <i>~/.cache/mu</i> and <i>~/.config/mu</i>). Earlier versions of <b>mu</b> defaulted to <i>~/.mu</i>, which now requires <b>--muhome=~/.mu</b>.</p>

<p>The environment variable <b>MUHOME</b> can be used as an alternative to <b>--muhome</b>. The latter has precedence.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
<p>Makes <b>mu</b> generate extra debug information, useful for debugging the program itself. Debug information goes to the standard logging location; see <b>mu</b>(1).</p> <h3>-q, --quiet</h3>
<p>Causes <b>mu</b> not to output informational messages and progress information to standard output, but only to the log file. Error messages will still be sent to standard error. Note that <b>mu index</b> is much faster with <b>--quiet</b>, so it is recommended you use this option when using <b>mu</b> from scripts etc.</p> <h3>--log-stderr</h3>
<p>Causes <b>mu</b> to not output log messages to standard error, in addition to sending them to the standard logging location.</p> <h3>--nocolor</h3>
<p>Do not use ANSI colors. The environment variable <b>NO_COLOR</b> can be used as an alternative to <b>--nocolor</b>.</p> <h3>-V, --version</h3>
<p>Prints <b>mu</b> version and copyright information.</p> <h3>-h, --help</h3>
<p>Lists the various command line options.</p> <h2>INTEGRATION</h2>
<p>It is possible to integrate <b>mu find</b> with some mail clients</p> <h3><b>mutt</b></h3>
<p>For <b>mutt</b> you can use the following in your <b>muttrc</b>; pressing the F8 key will start a search, and F9 will take you to the results.</p>
 <pre># mutt macros for mu
macro index &lt;F8&gt; &quot;&lt;shell-escape&gt;mu find --clearlinks --format=links --linksdir=~/Maildir/search &quot; \\
					&quot;mu find&quot;
macro index &lt;F9&gt; &quot;&lt;change-folder-readonly&gt;~/Maildir/search&quot; \\
					&quot;mu find results&quot;
</pre> <h3><b>Wanderlust</b></h3>
<p><b>Sam B</b> suggested the following on the <b>mu</b>-mailing list. First add the following to your Wanderlust configuration file:</p>
 <pre>(require 'elmo-search)
(elmo-search-register-engine
    'mu 'local-file
    :prog &quot;/usr/local/bin/mu&quot; ;; or wherever you've installed it
    :args '(&quot;find&quot; pattern &quot;--fields&quot; &quot;l&quot;) :charset 'utf-8)
(setq elmo-search-default-engine 'mu)
;; for when you type &quot;g&quot; in folder or summary.
(setq wl-default-spec &quot;[&quot;)
</pre> 
<p>Now, you can search using the <b>g</b> key binding; you can also create permanent virtual folders when the messages matching some expression by adding something like the following to your <i>folders</i> file.</p>
 <pre>VFolders {
  [date:today..now]!mu  &quot;Today&quot;
  [size:1m..100m]!mu    &quot;Big&quot;
  [flag:unread]!mu      &quot;Unread&quot;
}
</pre> 
<p>After restarting Wanderlust, the virtual folders should appear.</p> <h2>ENCODING</h2>
<p><b>mu find</b> output is encoded according to the locale wwhen using <b>--format=plain</b> (the default format), and UTF-8 for all other formats (<i>sexp</i>, <i>xml</i>).</p> <h2>PERFORMANCE</h2>
<p>Some notes on performance, comparing the timings between some recent releases; taking the total number for 10 test runs.</p>

<dl> 
<dt>1.</dt> 
<dd>time (repeat 10 mu find &quot;&quot; -n 50000 &gt; /dev/null)</dd> 
<dt>2.</dt> 
<dd>time (repeat 10 mu find &quot;&quot; -n 50000 --include-related --threads &gt; /dev/null)  <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">release</td> <td>time 1 (sec)</td> <td>time 2 (sec)</td> </tr> <tr> <td style="text-align: right;">1.4</td> <td>8.9s</td> <td>59.3s</td> </tr> <tr> <td style="text-align: right;">1.6</td> <td>8.3s</td> <td>27.5s</td> </tr> <tr> <td style="text-align: right;">1.8</td> <td>8.7s</td> <td>29.3s</td> </tr> <tr> <td style="text-align: right;">1.10</td> <td>9.8s</td> <td>30.6s</td> </tr> <tr> <td style="text-align: right;">1.11 (master)</td> <td>10.1s</td> <td>29.5s</td> </tr> </table> </dd>
</dl> <h2>EXIT CODE</h2>
<p>This command returns 0 upon successful completion, or a non-zero exit code otherwise.</p>

<dl> 
<dt>0.</dt> 
<dd>success</dd> 
<dt>2.</dt> 
<dd>no matches found. Try a different query</dd> 
<dt>11.</dt> 
<dd>database schema mismatch. You need to re-initialize <b>mu</b>, see <b>mu-init</b>(1)</dd> 
<dt>19.</dt> 
<dd>failed to acquire lock. Some other program has exclusive access to the <b>mu</b> database</dd> 
<dt>99.</dt> 
<dd>caught an exception</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu</b>(1), <b>mu-index</b>(1), <b>mu-query</b>(7), <b>mu-info</b>(1)</p>
