---
title: "mu-query(7)"
name: "mu-query"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mu-query/"
description: "mu-query – a language for finding messages in mu databases."
---

<p>mu-query – a language for finding messages in <b>mu</b> databases.</p> <h2>DESCRIPTION</h2>
<p>The <b>mu</b> query language is the language used by <b>mu find</b> and <b>mu4e</b> to find messages in <b>mu</b>'s Xapian database. The language is quite similar to Xapian's default query-parser, but is an independent implementation that is customized for the mu/mu4e use-case.</p>

<p>Here, we give a structured but informal overview of the query language and provide examples. As a companion to this, we recommend the <b>mu info fields</b> command to get an up-to-date list of the available fields and flags.</p>

<p>Furthermore, <b>mu find</b> provides the <b>--analyze</b> option, which shows how <b>mu</b> interprets your query; similarly, mu4e has a command. mu4e-analyze-last-query. See the <b>ANALYZING QUERIES</b> section for further details.</p>

<p><b>NOTE:</b> if you use queries on the command-line (say, for <b>mu find</b>), you need to quote any characters that would otherwise be interpreted by the shell, such as `&quot;', `*', `(' and `)'. The details are shell-specific. In case of doubt, the <b>--analyze</b> option can be useful.</p> <h2>TERMS</h2>
<p>The basic building blocks of a query are <b>terms</b>; these are just normal words like &quot;banana&quot; or &quot;hello&quot;, or words prefixed with a field-name which makes them apply to just that field. See <b>mu info fields</b> for all the available fields.</p>

<p>Some example queries:</p>
 <pre>vacation
subject:capybara
maildir:/inbox
</pre> 
<p>Terms without an explicit field-prefix, (like &quot;vacation&quot; above) are interpreted as:</p>
 <pre>to:vacation or subject:vacation or body:vacation or ...
</pre> 
<p>The language is case-insensitive for terms and attempts to &quot;flatten&quot; diacritics, so <i>angtrom</i> matches <i>Ångström</i>.</p>

<p>If terms contain whitespace, they need to be quoted.</p>
 <pre>subject:&quot;hi there&quot;
</pre> 
<p>This is a so-called <i>phrase query</i>, which means that we match against subjects that contain the literal phrase &quot;hi there&quot;. Phrase queries only work for certain fields; they have the word <b>phrase</b> in their <b>mu info fields</b> search column.</p> <h3>Quoting queries for the shell</h3>
<p>Remember that you need to escape the quotes for a search query when using this from the command-line; otherwise, the shell (or most shells) processes the queries and <b>mu</b> never sees them.</p>

<p>In this case, that means the difference between searching for a subject &quot;hi there&quot; versus a subject &quot;hi&quot; and some word &quot;there&quot; that can appear in any of the combination fields for &lt;empty&gt; (combination fields are discussed below).</p>

<p>We can use the mentioned <b>--analyze</b> option to show the difference:</p>

<p>#+begin_example mu find subject:&quot;hi there&quot; --analyze</p> <h2>query:</h2>
<p>subject:hi there</p> <h2>parsed query:</h2>
<p>(and (subject &quot;hi&quot;) (_ &quot;there&quot;))</p> <h2>parsed query (expanded):</h2>
<p>(and (subject &quot;hi&quot;) (or (to &quot;there&quot;) (cc &quot;there&quot;) (bcc &quot;there&quot;) (from &quot;there&quot;) (subject &quot;there&quot;) (body &quot;there&quot;) (embed &quot;there&quot;)))</p> <h2>Xapian query:</h2><p> Query((Shi AND (Tthere OR Cthere OR Hthere OR Fthere OR Sthere OR Bthere OR Ethere))) #+end_example</p>

<p>And with quotes escaped:</p>

<p>#+begin_example mu find subject:$</p> <h2>query:</h2>
<p>subject:&quot;hi there&quot;</p> <h2>parsed query:</h2>
<p>(or (subject &quot;hi there&quot;) (subject (phrase &quot;hi there&quot;)))</p> <h2>Xapian query:</h2><p> Query((Shi there OR (Shi PHRASE 2 Sthere))) #+end_example</p>

<p>We won't dwell on the details of the <b>--analyze</b> output here, but hopefully this illustrates the difference between quoted and unquoted queries.</p> <h2>LOGICAL OPERATORS</h2>
<p>We can combine terms with logical operators -- binary ones: <b>and</b>, <b>or</b>, <b>xor</b> and the unary <b>not</b>, with the conventional rules for precedence and association. The operators are case-insensitive.</p>

<p>You can also group things with <b>(</b> and <b>)</b>, so you can write:</p> <pre>(subject:beethoven or subject:bach) and not body:elvis
</pre> 
<p>If you do not explicitly specify an operator between terms, <b>and</b> is implied, so these queries are equivalent:</p> <pre>subject:chip subject:dale
</pre> <pre>subject:chip AND subject:dale
</pre> <p>For readability, we recommend the second version.</p>

<p>Note that a <i>pure not</i> - e.g. searching for <b>not apples</b> is quite a &quot;heavy&quot; query.</p> <h2>WILDCARDS</h2>
<p>Wildcards are a Xapian built-in mechanism for matching.</p>

<p>A search term with a rightmost <b>*</b> (and <i>only</i> in that position) matches any term that starts with the part before the <b>*</b>; they are less powerful than regular expressions, but also much faster:</p>

<p>An example:</p> <pre>$ mu find &quot;hello*&quot;
</pre> 
<p>Quoting the &quot;hello*&quot; is recommended; some shells (but not all) would otherwise expand the `*' to all files in the current directory.</p> <h2>REGULAR EXPRESSIONS</h2>
<p>The query language supports matching basic PCRE regular expressions, as per <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3), with some limitations.</p>

<p>Regular expressions are enclosed in <b>//</b>. For example:</p>
 <pre>subject:/h.llo/		# matches hallo, hello, ...
</pre> 
<p>Note the difference between &quot;maildir:/foo&quot; and &quot;maildir:/foo/&quot;; the former matches messages in the &quot;/foo&quot; maildir, while the latter matches all messages in all maildirs that match &quot;foo&quot;, such as &quot;/foo&quot;, &quot;/bar/cuux/foo&quot;, &quot;/fooishbar&quot;, and so on.</p>

<p>Regular expressions are more powerful than wildcards, but are also much slower. Moreover, their behavior in <b>mu</b> can be a bit confusing, due to some implementation details. See below for some of the caveats.</p> <h3>Whitespace in regular expression literals</h3>
<p>To avoid ambiguities in the query parsing, regular expressions <b>must not</b> contain whitespace, so to search for a message with subject &quot;hello world&quot;, you can write</p> <pre>mu find 'subject:/hello\\040world/'
</pre> <p>(with the \040 specifying a space in the regular expression, and an extra `\' to escape it). In many cases,</p> <pre>mu find 'subject:/hello.world/'
</pre> <p>may be good enough, and easier to type.</p> <h3>Anchors in regular expressions</h3>
<p>Since the underlying Xapian database does <i>not</i> support regular expressions (it does support wildcards), <b>mu</b> implements the regular expression search by matching the user's regular expression against all &quot;terms&quot; (words or phrases) that exist in the database for a given field.</p>

<p>That implementation detail explains why &quot;anchored&quot; regular expressions (with <b>^</b> and <b>$</b> to mark begin/end, respectively) can get unexpected results.</p>

<p>Suppose you want to match all messages that start with &quot;pie&quot;, and you search with <b>subject:/^pie/</b>. This <i>also</i> matches messages with subject &quot;apple pie&quot;, since both those words are indexed as terms separately (as well as phrases), and thus &quot;^pie&quot; matches as well for a message with subject &quot;apple pie&quot;.</p> <h2>FIELDS</h2>
<p>We already saw a number of search fields, such as <b>subject:</b> and <b>body:</b>. For the full table with all details, including single-char shortcuts, try the command: <b>mu info fields</b>.</p>
 <pre>+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| field-name | alias     | short | search  | value | sexp | example query                 | description                      |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| bcc        |           | h     | phrase  | yes   | yes  | bcc:foo@example.com           | Blind carbon-copy recipient      |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| body       |           | b     | phrase  | no    | no   | body:capybara                 | Message plain-text body          |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| cc         |           | c     | phrase  | yes   | yes  | cc:quinn@example.com          | Carbon-copy recipient            |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| changed    |           | k     | range   | yes   | yes  | changed:30M..                 | Last change time                 |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| date       |           | d     | range   | yes   | yes  | date:20220101..20220505       | Message date                     |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| embed      |           | e     | phrase  | no    | no   | embed:war OR embed:peace      | Embedded text                    |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| file       |           | j     | boolean | no    | no   | file:/image\.*.jpg/           | Attachment file name             |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| flags      | flag      | g     | boolean | yes   | yes  | flag:unread AND flag:personal | Message properties               |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| from       |           | f     | phrase  | yes   | yes  | from:jimbo                    | Message sender                   |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| language   | lang      | a     | boolean | yes   | yes  | lang:nl                       | ISO 639-1 language code for body |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| maildir    |           | m     | boolean | yes   | yes  | maildir:/private/archive      | Maildir path for message         |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| list       |           | v     | boolean | yes   | yes  | list:mu-discuss.example.com   | Mailing list (List-Id:)          |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| message-id | msgid     | i     | boolean | yes   | yes  | msgid:abc@123                 | Message-Id                       |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| mime       | mime-type | y     | boolean | no    | no   | mime:image/jpeg               | Attachment MIME-type             |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| path       |           | l     | boolean | yes   | yes  | path:/a/b/Maildir/cur/msg:2,S | File system path to message      |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| priority   | prio      | p     | boolean | yes   | yes  | prio:high                     | Priority                         |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| references | ref       | r     | boolean | yes   | yes  | ref:E1rQJDx123@example.com    | References to related messages   |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| size       |           | z     | range   | yes   | yes  | size:1M..5M                   | Message size in bytes            |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| subject    |           | s     | phrase  | yes   | yes  | subject:wombat                | Message subject                  |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| tags       | tag       | x     | boolean | yes   | yes  | tag:projectx                  | Message tags                     |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| thread     |           | w     | boolean | yes   | no   | thread:abcde789@example.com   | Thread a message belongs to      |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| to         |           | t     | phrase  | yes   | yes  | to:flimflam@example.com       | Message recipient                |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
| labels     | label     | q     | boolean | yes   | yes  | label:projectx                | Message label(s)                 |
+------------+-----------+-------+---------+-------+------+-------------------------------+----------------------------------+
</pre> 
<p>There are also <b>combination fields</b> which allow you to search for multiple related fields at once:</p>
 <pre># Combination fields
+-------------+-----------------------------------------+
| combi-field | fields                                  |
+-------------+-----------------------------------------+
| recip       | to, cc, bcc                             |
+-------------+-----------------------------------------+
| contact     | to, cc, bcc, from                       |
+-------------+-----------------------------------------+
| related     | message-id, references                  |
+-------------+-----------------------------------------+
| &lt;empty&gt;     | to, cc, bcc, from, subject, body, embed |
+-------------+-----------------------------------------+
</pre> 
<p>Hence, for instance,</p> <pre>contact:fnorb@example.com
</pre> <p>is equivalent to</p> <pre>(from:fnorb@example.com or to:fnorb@example.com or
      cc:from:fnorb@example.com or bcc:fnorb@example.com)
</pre> <h2>DATE RANGES</h2>
<p>The <b>date:</b> field takes a date-range, expressed as the lower and upper bound, separated by <b>..</b>. Either lower or upper (but not both) can be omitted to create an open range.</p>

<p>Dates are expressed in local time and using ISO-8601 format (YYYY-MM-DD HH:MM:SS); you can leave out the right part and <b>mu</b> adds the rest, depending on whether this is the beginning or end of the range (e.g., as a lower bound, &quot;2015&quot; would be interpreted as the start of that year; as an upper bound as the end of the year).</p>

<p>You can use `/' , `.', `-', `:' and &quot;T&quot; to make dates more human-readable.</p>

<p>Some examples:</p> <pre>date:20170505..20170602
date:2017-05-05..2017-06-02
date:..2017-10-01T12:00
date:2015-06-01..
date:2016..2016
</pre> 
<p>You can also use the special &quot;dates&quot; <b>now</b> and <b>today</b>:</p> <pre>date:20170505..now
date:today..
</pre> 
<p>Finally, you can use relative &quot;ago&quot; times which express some time before now and consist of a number followed by a unit, with units <b>s</b> for seconds, <b>M</b> for minutes, <b>h</b> for hours, <b>d</b> for days, <b>w</b> for week, <b>m</b> for months and <b>y</b> for years. Some examples:</p>
 <pre>date:3m..
date:2017.01.01..5w
</pre> <h2>SIZE RANGES</h2>
<p>The <b>size</b> or <b>z</b> field allows you to match <i>size ranges</i> -- that is, match messages that have a byte-size within a certain range. Units (b (for bytes), K (for 1000 bytes) and M (for 1000 * 1000 bytes) are supported). Some examples:</p>
 <pre>size:10k..2m
size:10m..
</pre> <h2>FLAG FIELD</h2>
<p>The <b>flag/g</b> field allows you to match message flags. The following fields are available:</p> <pre>+-----------+----------+----------+-----------------------------+
| flag      | shortcut | category | description                 |
+-----------+----------+----------+-----------------------------+
| draft     | D        | file     | Draft (in progress)         |
+-----------+----------+----------+-----------------------------+
| flagged   | F        | file     | User-flagged                |
+-----------+----------+----------+-----------------------------+
| passed    | P        | file     | Forwarded message           |
+-----------+----------+----------+-----------------------------+
| replied   | R        | file     | Replied-to                  |
+-----------+----------+----------+-----------------------------+
| seen      | S        | file     | Viewed at least once        |
+-----------+----------+----------+-----------------------------+
| trashed   | T        | file     | Marked for deletion         |
+-----------+----------+----------+-----------------------------+
| new       | N        | maildir  | New message                 |
+-----------+----------+----------+-----------------------------+
| signed    | z        | content  | Cryptographically signed    |
+-----------+----------+----------+-----------------------------+
| encrypted | x        | content  | Encrypted                   |
+-----------+----------+----------+-----------------------------+
| attach    | a        | content  | Has at least one attachment |
+-----------+----------+----------+-----------------------------+
| unread    | u        | pseudo   | New or not seen message     |
+-----------+----------+----------+-----------------------------+
| list      | l        | content  | Mailing list message        |
+-----------+----------+----------+-----------------------------+
| personal  | q        | content  | Personal message            |
+-----------+----------+----------+-----------------------------+
| calendar  | c        | content  | Calendar invitation         |
+-----------+----------+----------+-----------------------------+
</pre> 
<p>Some examples:</p> <pre>flag:attach
flag:replied
g:x
</pre> 
<p>Encrypted messages may be signed as well, but this is only visible after decrypting and thus invisible to <b>mu</b>.</p> <h2>PRIORITY FIELD</h2>
<p>The message priority field (<b>prio:</b>) has three possible values: <b>low</b>, <b>normal</b> or <b>high</b>. For instance, to match high-priority messages:</p> <pre>prio:high
</pre> <h2>MAILDIR</h2>
<p>The Maildir field describes the directory path starting <b>after</b> the Maildir root directory, and before the <i>/cur/</i> or <i>/new/</i> part. So, for example, if there's a message with the file name <i>~/Maildir/lists/running/cur/1234.213:2,</i>, you could find it (and all the other messages in that same maildir) with:</p> <pre>maildir:/lists/running
</pre> 
<p>Note the starting `/'. If you want to match mails in the &quot;root&quot; maildir, you can do with a single `/':</p> <pre>maildir:/
</pre> 
<p>If you have maildirs (or any fields) that include spaces, you need to quote them, i.e.,</p> <pre>maildir:&quot;/Sent Items&quot;
</pre> 
<p>And once again, note that when using the command-line, such queries must be quoted:</p> <pre>mu find 'maildir:&quot;/Sent Items&quot;'
</pre> 
<p>Also note that you should <b>not</b> end the maildir with a /<b>, or it can be</b> <b>misinterpreted as a regular expression term; see aforementioned.</b></p> <h2>MORE EXAMPLES</h2>
<p>Here are some simple examples of <b>mu</b> queries; you can make many more complicated queries using various logical operators, parentheses and so on, but in the author's experience, it's usually faster to find a message with a simple query just searching for some words.</p>

<p>Find all messages with both &quot;bee&quot; and &quot;bird&quot; (in any field)</p> <pre>bee AND bird
</pre> 
<p>Find all messages with either Frodo or Sam:</p> <pre>Frodo OR Sam
</pre> 
<p>Find all messages with the &quot;wombat&quot; as subject, and &quot;capybara&quot; anywhere:</p> <pre>subject:wombat and capybara
</pre> 
<p>Find all messages in the &quot;Archive&quot; folder from Fred:</p> <pre>from:fred and maildir:/Archive
</pre> 
<p>Find all unread messages with attachments:</p> <pre>flag:attach and flag:unread
</pre> 
<p>Find all messages with PDF-attachments:</p> <pre>mime:application/pdf
</pre> 
<p>Find all messages with attached images:</p> <pre>mime:image/*
</pre> <p>(and beware that on the command-line, you need to put this in quotes or it would expand the *<b>.</b></p>

<p>Find a messages with the given message-id:</p> <pre>msgid:CAE56pjGU2oNxN-wWku69@mail.gmail.com
</pre> 
<p>Find all messages written in Dutch or German with the word &quot;hallo&quot;:</p> <pre>hallo and (lang:nl or lang:de)
</pre> 
<p>This is only available if your <b>mu</b> has support for this; see <b>mu info</b> and check for &quot;cld2-support*.</p> <h2>ANALZYING QUERIES</h2>
<p>Despite all the excellent documentation, in some cases it can be non-obvious to understand how <b>mu</b> interprets your query, especially when shell interpretation is involved as well.</p>

<p>For that, you can ask <b>mu</b> to analyze the query -- that is, show how <b>mu</b> interprets the query. We already saw an example of this.</p>

<p>This uses the <b>--analyze</b> option to <b>mu find</b>.</p> <pre>$ mu find subject:wombat AND date:3m.. size:..2000  --analyze
*query:
  subject:wombat AND date:3m.. size:..2000
* parsed query:
  (and (subject &quot;wombat&quot;) (date (range &quot;2023-05-30T06:10:09Z&quot; &quot;&quot;)) (size (range &quot;&quot; &quot;2000&quot;)))
* Xapian query:
  Query((Swombat AND VALUE_GE 4 n64759341 AND VALUE_LE 17 i7d0))
</pre> 
<p>The parsed query<b> is usually the most useful one for understanding how </b><b>mu</b><b></b> <b>interprets your query; it shows the query as </b><b>mu</b><b> sees it, in s-expression</b> <b>notation.</b></p>

<p>In <b>mu4e</b> there is the <b>mu4e-analyze-last-query</b> command, which provides similar information.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu-find</b>(1), <b>mu-info</b>(1), <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3)</p>
