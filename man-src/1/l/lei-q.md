---
title: "lei-q(1)"
name: "lei-q"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-q/"
description: "lei-q – search for messages matching terms"
---

<p>lei-q – search for messages matching terms</p> <h2>SYNOPSIS</h2>
<p>lei q [OPTIONS] TERM [TERM...]</p><pre><code>lei q [OPTIONS] (--stdin|-)</code></pre><h2>DESCRIPTION</h2>
<p>Search for messages across the lei/store and externals.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--stdin</dt> 
<dd>Read search terms from stdin.</dd> 
<dt>--no-save</dt> 
<dd>Do not save the search for <b>lei-up</b>(1).</dd> 
<dt>--output=MFOLDER</dt> 
 
<dt>-o MFOLDER</dt> 
 
<dt>--mfolder=MFOLDER</dt> 
<dd>Warning: this clobbers and overwrites the output destination unless &quot;--augment&quot; is specified. <p>Destination for results (e.g., &quot;/tmp/results-Maildir&quot;, &quot;imaps://user@mail.example.com/INBOX.test&quot;, or &quot;mboxcl2:/tmp/results-mboxcl2&quot;). The prefix may be a supported protocol: &quot;imap://&quot; or &quot;imaps://&quot;. URLs requiring authentication use <b><a href="/docs/linux/man/1-git-credential/">git-credential</a></b>(1) to fill in the username and password.</p> <p>A prefix can specify the format of the output: &quot;maildir&quot;, &quot;mboxrd&quot;, &quot;mboxcl2&quot;, &quot;mboxcl&quot;, &quot;mboxo&quot;. For a description of mail formats, see <b>lei-mail-formats</b>(5).</p> <p>&quot;maildir&quot; is the default for an existing directory or non-existing path.</p> <p>Default: &quot;-&quot; (stdout)</p> </dd> 
<dt>--format=FORMAT</dt> 
 
<dt>-f FORMAT</dt> 
<dd>Format of results to stdout. This option exists as a convenient way to specify the format for the default stdout destination. &quot;reply&quot;, &quot;text&quot;, &quot;json&quot;, &quot;jsonl&quot;, or &quot;concatjson&quot; are all supported, as are the various mbox variants described in &quot;--output&quot;. <p>When a format isn't specified, it's chosen based on the &quot;--output&quot; destination or prefix. &quot;json&quot; is used for the default destination (stdout).</p> <p>Using a &quot;format:&quot; prefix with the &quot;--output&quot; destination is preferred when not writing to stdout.</p> </dd> 
<dt>--no-color</dt> 
<dd>Disable color (for &quot;-f reply&quot; and &quot;-f text&quot;).</dd> 
<dt>--pretty</dt> 
<dd>Pretty print &quot;json&quot; or &quot;concatjson&quot; output. If stdout is opened to a tty and used as the &quot;--output&quot; destination, &quot;--pretty&quot; is enabled by default.</dd> 
<dt>--mua=COMMAND</dt> 
<dd>A command to run on &quot;--output&quot; Maildir or mbox (e.g., &quot;mutt -f %f&quot;). For a subset of MUAs known to accept a mailbox via &quot;-f&quot;, COMMAND can be abbreviated to the name of the program: &quot;mutt&quot;, &quot;mailx&quot;, &quot;mail&quot;, or &quot;neomutt&quot;.</dd> 
<dt>--alert=COMMAND[,COMMAND...]</dt> 
<dd>Run &quot;COMMAND&quot; after writing to output. &quot;:WINCH&quot; indicates to send &quot;SIGWINCH&quot; to the &quot;--mua&quot; process. &quot;:bell&quot; indicates to print a bell code. Any other value is interpreted as a command to execute as is. <p>This option may be given multiple times.</p> <p>Default: &quot;:WINCH,:bell&quot; when &quot;--mua&quot; is specified and &quot;--output&quot; doesn't point to stdout, nothing otherwise.</p> </dd> 
<dt>--augment</dt> 
 
<dt>-a</dt> 
<dd>Augment output destination instead of clobbering it.</dd> 
<dt>--no-import-before</dt> 
<dd>Do not import keywords before writing to an existing output destination.</dd> 
<dt>--threads</dt> 
 
<dt>-t</dt> 
<dd>Return all messages in the same thread as the actual match(es). <p>Using this twice (&quot;-tt&quot;) sets the &quot;flagged&quot; (AKA &quot;important&quot;) on messages which were actual matches. This is useful to distinguish messages which were direct hits from messages which were merely part of the same thread.</p> <p>TODO: Warning: this flag may become persistent and saved in lei/store unless an MUA unflags it! (Behavior undecided)</p> </dd> 
<dt>--dedupe=STRATEGY</dt> 
 
<dt>-d STRATEGY</dt> 
<dd>Strategy for deduplicating messages: &quot;content&quot;, &quot;oid&quot;, &quot;mid&quot;, or &quot;none&quot;. <p>Default: &quot;content&quot;</p> </dd> 
<dt>--[no-]remote</dt> 
<dd>Whether to include results requiring network access. When local externals are configured, &quot;--remote&quot; must be explicitly passed to enable reporting of results from remote externals.</dd> 
<dt>--no-local</dt> 
<dd>Limit operations to those requiring network access.</dd> 
<dt>--no-external</dt> 
<dd>Don't include results from externals.</dd> 
<dt>--include=LOCATION</dt> 
 
<dt>-I LOCATION</dt> 
<dd>Include specified external in search. This option may be given multiple times.</dd> 
<dt>--exclude=LOCATION</dt> 
<dd>Exclude specified external from search. This option may be given multiple times.</dd> 
<dt>--only=LOCATION</dt> 
 
<dt>-O LOCATION</dt> 
<dd>Use only the specified external for search. This option may be given multiple times, in which case the search uses only the specified set.</dd> 
<dt>--globoff</dt> 
 
<dt>-g</dt> 
<dd>Do not match locations using &quot;*?&quot; wildcards and &quot;[]&quot; ranges. This option applies to &quot;--include&quot;, &quot;--exclude&quot;, and &quot;--only&quot;.</dd> 
<dt>--no-import-remote</dt> 
<dd>Disable the default behavior of memoizing remote messages into the local store.</dd> 
<dt>--lock=METHOD</dt> 
<dd><b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5) locking method(s) to use: &quot;dotlock&quot;, &quot;fcntl&quot;, &quot;flock&quot; or &quot;none&quot;. <p>Default: fcntl,dotlock</p> </dd> 
<dt>--limit=NUMBER</dt> 
 
<dt>-NUMBER</dt> 
 
<dt>-n NUMBER</dt> 
<dd>Fuzzy limit the number of matches per-local external and lei/store. Messages added by the --threads switch do not count towards this limit, and there is no limit on remote externals. <p>Default: 10000</p> </dd> 
<dt>--offset=NUMBER</dt> 
<dd>Shift start of search results. <p>Default: 0</p> </dd> 
<dt>--reverse</dt> 
 
<dt>-r</dt> 
<dd>Reverse the results. Note that this applies before &quot;--limit&quot;.</dd> 
<dt>--sort=KEY</dt> 
 
<dt>-s KEY</dt> 
<dd>Order the results by KEY. Valid keys are &quot;received&quot;, &quot;relevance&quot;, and &quot;docid&quot;. <p>Default: &quot;received&quot;</p> </dd> 
<dt>--verbose</dt> 
 
<dt>-v</dt> 
<dd>Provide more feedback on stderr.</dd> 
<dt>--quiet</dt> 
 
<dt>-q</dt> 
<dd>Suppress feedback messages.</dd> 
<dt>--torsocks=auto|no|yes</dt> 
 
<dt>--no-torsocks</dt> 
<dd>Whether to wrap <b><a href="/docs/linux/man/1-git/">git</a></b>(1) and <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) commands with <b><a href="/docs/linux/man/1-torsocks/">torsocks</a></b>(1). <p>Default: &quot;auto&quot;</p> </dd> 
<dt>--proxy=PROTOCOL://HOST[:PORT]</dt> 

</dl> <h2>SEARCH TERMS</h2>
<p>&quot;lei q&quot; supports the same search prefixes used by HTTP(S) public-inbox instances:</p>

<pre>  s:        match within Subject  e.g. s:&quot;a quick brown fox&quot;
  d:        match date-time range, git &quot;approxidate&quot; formats supported
            Open-ended ranges such as `d:last.week..' and
            `d:..2.days.ago' are supported
  b:        match within message body, including text attachments
  nq:       match non-quoted text within message body
  q:        match quoted text within message body
  n:        match filename of attachment(s)
  t:        match within the To header
  c:        match within the Cc header
  f:        match within the From header
  a:        match within the To, Cc, and From headers
  tc:       match within the To and Cc headers
  l:        match contents of the List-Id header
  bs:       match within the Subject and body
  dfn:      match filename from diff
  dfa:      match diff removed (-) lines
  dfb:      match diff added (+) lines
  dfhh:     match diff hunk header context (usually a function name)
  dfctx:    match diff context lines
  dfpre:    match pre-image git blob ID
  dfpost:   match post-image git blob ID
  dfblob:   match either pre or post-image git blob ID
  patchid:  match `git patch-id --stable' output
  rt:       match received time, like `d:' if sender's clock was correct
</pre>
<p>Additional search prefixes which only affect the local lei/store:</p>

<pre>  L:       match the given label
  kw:      match the given keywords
</pre>
<p>See <b>lei-tag</b>(1) for more info on labels and keywords.</p>
<p>Most prefixes are probabilistic, meaning they support stemming and wildcards (&quot;*&quot;). Ranges (such as &quot;d:&quot;) and boolean prefixes do not support stemming or wildcards. The upstream Xapian query parser documentation fully explains the query syntax: &lt;https://xapian.org/docs/queryparser.html&gt;</p> <h2>TIPS</h2>
<p>&quot;-f reply&quot; is intended to aid in turning a cover letter into a reply (since using &quot;git format-patch --in-reply-to=...&quot; is tedious). Results (including &quot;From &quot; lines) should be edited and trimmed in your favorite $EDITOR before sending.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-add-external</b>(1), <b>lei-lcat</b>(1), <b>lei-up</b>(1), Xapian::QueryParser Syntax &lt;https://xapian.org/docs/queryparser.html&gt;</p>
