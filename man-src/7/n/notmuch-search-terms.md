---
title: "notmuch-search-terms(7)"
name: "notmuch-search-terms"
section: "7"
letter: "n"
url: "/docs/linux/man/7-notmuch-search-terms/"
description: "notmuch-search-terms – syntax for notmuch queries"
---

<p>notmuch-search-terms – syntax for notmuch queries</p> <h2>SYNOPSIS</h2>
<p>notmuch count [option ...] &lt;search-term&gt; ...</p><p>notmuch dump [--gzip] [--format=(batch-tag|sup)] [--output=&lt;file&gt;] [--] [&lt;search-term&gt; ...]</p><p>notmuch reindex [option ...] &lt;search-term&gt; ...</p><p>notmuch search [option ...] &lt;search-term&gt; ...</p><p>notmuch show [option ...] &lt;search-term&gt; ...</p><p>notmuch tag +&lt;tag&gt; ... -&lt;tag&gt; [--] &lt;search-term&gt; ...</p><h2>DESCRIPTION</h2>
<p>Several notmuch commands accept a common syntax for search terms.</p>
<p>The search terms can consist of free-form text (and quoted phrases) which will match all messages that contain all of the given terms/phrases in the body, the subject, or any of the sender or recipient headers.</p>
<p>As a special case, a search string consisting of exactly a single asterisk (&quot;*&quot;) will match all messages.</p> <h3>Search prefixes</h3>
<p>In addition to free text, the following prefixes can be used to force terms to match against specific portions of an email, (where &lt;brackets&gt; indicate user-supplied values).</p>
<p>Some of the prefixes with &lt;regex&gt; forms can be also used to restrict the results to those whose value matches a regular expression (see <b><a href="/docs/linux/man/7-regex/">regex</a>(7) &lt;https://manpages.debian.org/regex.7.html&gt;</b>) delimited with //, for example:</p> 
<pre>notmuch search 'from:&quot;/bob@.*[.]example[.]com/&quot;'
</pre>
<dl> 
<dt><b>body:&lt;word-or-quoted-phrase&gt;</b></dt> 
<dd>Match terms in the body of messages.</dd> 
<dt><b>from:&lt;name-or-address&gt; or from:/&lt;regex&gt;/</b></dt> 
<dd>The <b>from:</b> prefix is used to match the name or address of the sender of an email message.</dd> 
<dt><b>to:&lt;name-or-address&gt;</b></dt> 
<dd>The <b>to:</b> prefix is used to match the names or addresses of any recipient of an email message, (whether To, Cc, or Bcc).</dd> 
<dt><b>subject:&lt;word-or-quoted-phrase&gt; or subject:/&lt;regex&gt;/</b></dt> 
<dd>Any term prefixed with <b>subject:</b> will match only text from the subject of an email. Searching for a phrase in the subject is supported by including quotation marks around the phrase, immediately following <b>subject:</b>.</dd> 
<dt><b>attachment:&lt;word&gt;</b></dt> 
<dd>The <b>attachment:</b> prefix can be used to search for specific filenames (or extensions) of attachments to email messages.</dd> 
<dt><b>mimetype:&lt;word&gt;</b></dt> 
<dd>The <b>mimetype:</b> prefix will be used to match text from the content-types of MIME parts within email messages (as specified by the sender).</dd> 
<dt><b>tag:&lt;tag&gt; or tag:/&lt;regex&gt;/ or is:&lt;tag&gt; or is:/&lt;regex&gt;/</b></dt> 
<dd>For <b>tag:</b> and <b>is:</b> valid tag values include <b>inbox</b> and <b>unread</b> by default for new messages added by notmuch-new as well as any other tag values added manually with notmuch-tag.</dd> 
<dt><b>id:&lt;message-id&gt; or mid:&lt;message-id&gt; or mid:/&lt;regex&gt;/</b></dt> 
<dd>For <b>id:</b> and <b>mid:</b>, message ID values are the literal contents of the Message-ID: header of email messages, but without the '&lt;', '&gt;' delimiters.</dd> 
<dt><b>thread:&lt;thread-id&gt;</b></dt> 
<dd>The <b>thread:</b> prefix can be used with the thread ID values that are generated internally by notmuch (and do not appear in email messages). These thread ID values can be seen in the first column of output from notmuch-search</dd> 
<dt><b>thread:{&lt;notmuch query&gt;}</b></dt> 
<dd>Threads may be searched for indirectly by providing an arbitrary notmuch query in <b>{}</b>. For example, the following returns threads containing a message from mallory and one (not necessarily the same message) with Subject containing the word &quot;crypto&quot;.</dd>
</dl> 
<pre>% notmuch search 'thread:&quot;{from:mallory}&quot; and thread:&quot;{subject:crypto}&quot;'
</pre>
<p>The performance of such queries can vary wildly. To understand this, the user should think of the query <b>thread:{&lt;something&gt;}</b> as expanding to all of the thread IDs which match <b>&lt;something&gt;</b>; notmuch then performs a second search using the expanded query.</p>
<dl> 
<dt><b>path:&lt;directory-path&gt; or path:&lt;directory-path&gt;/** or path:/&lt;regex&gt;/</b></dt> 
<dd>The <b>path:</b> prefix searches for email messages that are in particular directories within the mail store. The directory must be specified relative to the top-level maildir (and without the leading slash). By default, <b>path:</b> matches messages in the specified directory only. The &quot;/**&quot; suffix can be used to match messages in the specified directory and all its subdirectories recursively. <b>path:&quot;&quot;</b> matches messages in the root of the mail store and, likewise, <b>path:**</b> matches all messages. <p><b>path:</b> will find a message if <i>any</i> copy of that message is in the specific directory.</p> </dd> 
<dt><b>folder:&lt;maildir-folder&gt; or folder:/&lt;regex&gt;/</b></dt> 
<dd>The <b>folder:</b> prefix searches for email messages by maildir or MH folder. For MH-style folders, this is equivalent to <b>path:</b>. For maildir, this includes messages in the &quot;new&quot; and &quot;cur&quot; subdirectories. The exact syntax for maildir folders depends on your mail configuration. For maildir++, <b>folder:&quot;&quot;</b> matches the inbox folder (which is the root in maildir++), other folder names always start with &quot;.&quot;, and nested folders are separated by &quot;.&quot;s, such as <b>folder:.classes.topology</b>. For &quot;file system&quot; maildir, the inbox is typically <b>folder:INBOX</b> and nested folders are separated by slashes, such as <b>folder:classes/topology</b>. <p><b>folder:</b> will find a message if <i>any</i> copy of that message is in the specific folder.</p> </dd> 
<dt><b>date:&lt;since&gt;..&lt;until&gt; or date:&lt;date&gt;</b></dt> 
<dd>The <b>date:</b> prefix can be used to restrict the results to only messages within a particular time range (based on the Date: header). <p>See <b>DATE AND TIME SEARCH</b> below for details on the range expression, and supported syntax for &lt;since&gt; and &lt;until&gt; date and time expressions.</p> <p>The time range can also be specified using timestamps without including the date prefix using a syntax of:</p> <p>&lt;initial-timestamp&gt;..&lt;final-timestamp&gt;</p> <p>Each timestamp is a number representing the number of seconds since 1970-01-01 00:00:00 UTC. Specifying a time range this way is considered legacy and predates the date prefix.</p> </dd> 
<dt><b>lastmod:&lt;initial-revision&gt;..&lt;final-revision&gt;</b></dt> 
<dd>The <b>lastmod:</b> prefix can be used to restrict the result by the database revision number of when messages were last modified (tags were added/removed or filenames changed). Negative revisions are interpreted relative to the most recent database revision (see <b>count --lastmod</b>). This is usually used in conjunction with the <b>--uuid</b> argument to notmuch-search to find messages that have changed since an earlier query.</dd> 
<dt><b>query:&lt;name&gt;</b></dt> 
<dd>The <b>query:</b> prefix allows queries to refer to previously saved queries added with notmuch-config.</dd> 
<dt><b>property:&lt;key&gt;=&lt;value&gt;</b></dt> 
<dd>The <b>property:</b> prefix searches for messages with a particular &lt;key&gt;=&lt;value&gt; property pair. Properties are used internally by notmuch (and extensions) to add metadata to messages. A given key can be present on a given message with several different values. See notmuch-properties for more details.</dd> 
<dt><b>sexp:&lt;subquery&gt;</b></dt> 
<dd>The <b>sexp:</b> prefix allows subqueries in the format documented in notmuch-sexp-queries. Note that subqueries containing spaces must be quoted, and any embedded double quotes must be escaped (see Quoting).</dd>
</dl><p>User defined prefixes are also supported, see notmuch-config for details.</p> <h3>Operators</h3>
<p>In addition to individual terms, multiple terms can be combined with Boolean operators (<b>and</b>, <b>or</b>, <b>not</b>, and <b>xor</b>). Each term in the query will be implicitly connected by a logical AND if no explicit operator is provided (except that terms with a common prefix will be implicitly combined with OR). The shorthand '-&lt;term&gt;' can be used for 'not &lt;term&gt;' but unfortunately this does not work at the start of an expression. Parentheses can also be used to control the combination of the Boolean operators, but will have to be protected from interpretation by the shell, (such as by putting quotation marks around any parenthesized expression).</p>
<p>In addition to the standard boolean operators, Xapian provides several operators specific to text searching.</p> 
<pre>notmuch search term1 NEAR term2
</pre>
<p>will return results where term1 is within 10 words of term2. The threshold can be set like this:</p> 
<pre>notmuch search term1 NEAR/2 term2
</pre>
<p>The search</p> 
<pre>notmuch search term1 ADJ term2
</pre>
<p>will return results where term1 is within 10 words of term2, but in the same order as in the query. The threshold can be set the same as with NEAR:</p> 
<pre>notmuch search term1 ADJ/7 term2
</pre>
<h3>Stemming</h3>
<p><b>Stemming</b> in notmuch means that these searches</p> 
<pre>notmuch search detailed
notmuch search details
notmuch search detail
</pre>
<p>will all return identical results, because Xapian first &quot;reduces&quot; the term to the common stem (here 'detail') and then performs the search.</p>
<p>There are two ways to turn this off: a search for a capitalized word will be performed unstemmed, so that one can search for &quot;John&quot; and not get results for &quot;Johnson&quot;; phrase searches are also unstemmed (see below for details). Stemming is currently only supported for English. Searches for words in other languages will be performed unstemmed.</p> <h3>Wildcards</h3>
<p>It is possible to use a trailing '*' as a wildcard. A search for 'wildc*' will match 'wildcard', 'wildcat', etc.</p> <h3>Boolean and Probabilistic Prefixes</h3>
<p>Xapian (and hence notmuch) prefixes are either <b>boolean</b>, supporting exact matches like &quot;&lt;tag:inbox&gt;&quot; or <b>probabilistic</b>, supporting a more flexible <b>term</b> based searching. Certain <b>special</b> prefixes are processed by notmuch in a way not strictly fitting either of Xapian's built in styles. The prefixes currently supported by notmuch are as follows.</p> <dl> 
<dt><b>Boolean</b></dt> 
<dd><b>tag:</b>, <b>id:</b>, <b>thread:</b>, <b>folder:</b>, <b>path:</b>, <b>property:</b></dd> 
<dt><b>Probabilistic</b></dt> 
<dd><b>body:</b>, <b>to:</b>, <b>attachment:</b>, <b>mimetype:</b></dd> 
<dt><b>Special</b></dt> 
<dd><b>from:</b>, <b>query:</b>, <b>subject:</b>, <b>sexp:</b></dd>
</dl><h3>Terms and phrases</h3>
<p>In general Xapian distinguishes between lists of terms and <b>phrases</b>. Phrases are indicated by double quotes (but beware you probably need to protect those from your shell) and insist that those unstemmed words occur in that order. One useful, but initially surprising feature is that the following are equivalent ways to write the same phrase.</p> <ul> <li>&quot;a list of words&quot;</li> <li>a-list-of-words</li> <li>a/list/of/words</li> <li>a.list.of.words</li>
</ul><p>Both parenthesised lists of terms and quoted phrases are ok with probabilistic prefixes such as <b>to:</b>, <b>from:</b>, and <b>subject:</b>. For prefixes supporting regex search, the parenthesised list should be quoted. In particular</p> 
<pre>subject:&quot;(pizza free)&quot;
</pre>
<p>is equivalent to</p> 
<pre>subject:pizza and subject:free
</pre>
<p>Both of these will match a subject &quot;Free Delicious Pizza&quot; while</p> 
<pre>subject:&quot;pizza free&quot;
</pre>
<p>will not.</p> <h3>Quoting</h3>
<p>Double quotes are also used by the notmuch query parser to protect boolean terms, regular expressions, or subqueries containing spaces or other special characters, e.g.</p> 
<pre>tag:&quot;a tag&quot;
</pre>

<pre>folder:&quot;/^.*/(Junk|Spam)$/&quot;
</pre>

<pre>thread:&quot;{from:mallory and date:2009}&quot;
</pre>
<p>As with phrases, you need to protect the double quotes from the shell e.g.</p> 
<pre>% notmuch search 'folder:&quot;/^.*/(Junk|Spam)$/&quot;'
% notmuch search 'thread:&quot;{from:mallory and date:2009}&quot; and thread:{to:mallory}'
</pre>
<p>Double quotes within query strings need to be doubled to escape them.</p> 
<pre>% notmuch search 'tag:&quot;&quot;&quot;quoted tag&quot;&quot;&quot;'
% notmuch search 'sexp:&quot;(or &quot;&quot;wizard&quot;&quot; &quot;&quot;php&quot;&quot;)&quot;'
</pre>
<h2>DATE AND TIME SEARCH</h2>
<p>notmuch understands a variety of standard and natural ways of expressing dates and times, both in absolute terms (&quot;2012-10-24&quot;) and in relative terms (&quot;yesterday&quot;). Any number of relative terms can be combined (&quot;1 hour 25 minutes&quot;) and an absolute date/time can be combined with relative terms to further adjust it. A non-exhaustive description of the syntax supported for absolute and relative terms is given below.</p> <h3>The range expression</h3>
<p>date:&lt;since&gt;..&lt;until&gt;</p>
<p>The above expression restricts the results to only messages from &lt;since&gt; to &lt;until&gt;, based on the Date: header.</p>
<p>&lt;since&gt; and &lt;until&gt; can describe imprecise times, such as &quot;yesterday&quot;. In this case, &lt;since&gt; is taken as the earliest time it could describe (the beginning of yesterday) and &lt;until&gt; is taken as the latest time it could describe (the end of yesterday). Similarly, date:january..february matches from the beginning of January to the end of February.</p>
<p>If specifying a time range using timestamps in conjunction with the date prefix, each timestamp must be preceded by @ (ASCII hex 40). As above, each timestamp is a number representing the number of seconds since 1970-01-01 00:00:00 UTC. For example:</p> <p>date:@&lt;initial-timestamp&gt;..@&lt;final-timestamp&gt;</p><p>Currently, spaces in range expressions are not supported. You can replace the spaces with '_', or (in most cases) '-', or (in some cases) leave the spaces out altogether. Examples in this man page use spaces for clarity.</p>
<p>Open-ended ranges are supported. I.e. it's possible to specify date:..&lt;until&gt; or date:&lt;since&gt;.. to not limit the start or end time, respectively.</p> <h3>Single expression</h3>
<p>date:&lt;expr&gt; works as a shorthand for date:&lt;expr&gt;..&lt;expr&gt;. For example, date:monday matches from the beginning of Monday until the end of Monday.</p> <h3>Relative date and time</h3>
<p>[N|number] (years|months|weeks|days|hours|hrs|minutes|mins|seconds|secs) [...]</p>
<p>All refer to past, can be repeated and will be accumulated.</p>
<p>Units can be abbreviated to any length, with the otherwise ambiguous single m being m for minutes and M for months.</p>
<p>Number can also be written out one, two, ..., ten, dozen, hundred. Additionally, the unit may be preceded by &quot;last&quot; or &quot;this&quot; (e.g., &quot;last week&quot; or &quot;this month&quot;).</p>
<p>When combined with absolute date and time, the relative date and time specification will be relative from the specified absolute date and time.</p>
<p>Examples: 5M2d, two weeks</p> <h3>Supported absolute time formats</h3> <ul> <li>H[H]:MM[:SS] [(am|a.m.|pm|p.m.)]</li> <li>H[H] (am|a.m.|pm|p.m.)</li> <li>HHMMSS</li> <li>now</li> <li>noon</li> <li>midnight</li> <li>Examples: 17:05, 5pm</li>
</ul><h3>Supported absolute date formats</h3> <ul> <li>YYYY-MM[-DD]</li> <li>DD-MM[-[YY]YY]</li> <li>MM-YYYY</li> <li>M[M]/D[D][/[YY]YY]</li> <li>M[M]/YYYY</li> <li>D[D].M[M][.[YY]YY]</li> <li>D[D][(st|nd|rd|th)] Mon[thname] [YYYY]</li> <li>Mon[thname] D[D][(st|nd|rd|th)] [YYYY]</li> <li>Wee[kday]</li>
</ul><p>Month names can be abbreviated at three or more characters.</p>
<p>Weekday names can be abbreviated at three or more characters.</p>
<p>Examples: 2012-07-31, 31-07-2012, 7/31/2012, August 3</p> <h3>Time zones</h3> <ul> <li>(+|-)HH:MM</li> <li>(+|-)HH[MM]</li>
</ul><p>Some time zone codes, e.g. UTC, EET.</p> <h2>SEE ALSO</h2>
<p>notmuch, notmuch-config, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-properties, notmuch-reindex, notmuch-reply, notmuch-restore, notmuch-search, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
