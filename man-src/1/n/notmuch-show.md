---
title: "notmuch-show(1)"
name: "notmuch-show"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-show/"
description: "notmuch-show – show messages matching the given search terms"
---

<p>notmuch-show – show messages matching the given search terms</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch show [option ...] &lt;search-term&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Shows all messages matching the search terms.</p>
<p>See notmuch-search-terms for details of the supported syntax for &lt;search-terms&gt;.</p>
<p>The messages will be grouped and sorted based on the threading (all replies to a particular message will appear immediately after that message in date order). The output is not indented by default, but depth tags are printed so that proper indentation can be performed by a post-processor (such as the emacs interface to notmuch).</p>
<p>Supported options for <b>show</b> include</p> <dl> 
<dt><b>--duplicate=N</b></dt> 
<dd>Output duplicate number N. The numbering starts from 1, and matches the order used by <b>search --duplicate</b> and <b>search --output=files</b></dd>
</dl><dl> 
<dt><b>--entire-thread=(true|false)</b></dt> 
<dd>If true, <b>notmuch show</b> outputs all messages in the thread of any message matching the search terms; if false, it outputs only the matching messages. For <b>--format=json</b> and <b>--format=sexp</b> this defaults to true. For other formats, this defaults to false.</dd>
</dl><dl> 
<dt><b>--format=(text|json|sexp|mbox|raw)</b></dt> 

</dl> <dl> 
<dt><b>text (default for messages)</b></dt> 
<dd>The default plain-text format has all text-content MIME parts decoded. Various components in the output, (<b>message</b>, <b>header</b>, <b>body</b>, <b>attachment</b>, and MIME <b>part</b>), will be delimited by easily-parsed markers. Each marker consists of a Control-L character (ASCII decimal 12), the name of the marker, and then either an opening or closing brace, ('{' or '}'), to either open or close the component. For a multipart MIME message, these parts will be nested.</dd> 
<dt><b>json</b></dt> 
<dd>The output is formatted with Javascript Object Notation (JSON). This format is more robust than the text format for automated processing. The nested structure of multipart MIME messages is reflected in nested JSON output. By default JSON output includes all messages in a matching thread; that is, by default, <b>--format=json</b> sets <b>--entire-thread</b>. The caller can disable this behaviour by setting <b>--entire-thread=false</b>. The JSON output is always encoded as UTF-8 and any message content included in the output will be charset-converted to UTF-8.</dd> 
<dt><b>sexp</b></dt> 
<dd>The output is formatted as the Lisp s-expression (sexp) equivalent of the JSON format above. Objects are formatted as property lists whose keys are keywords (symbols preceded by a colon). True is formatted as <b>t</b> and both false and null are formatted as <b>nil</b>. As for JSON, the s-expression output is always encoded as UTF-8.</dd> 
<dt><b>mbox</b></dt> 
<dd>All matching messages are output in the traditional, Unix mbox format with each message being prefixed by a line beginning with &quot;From &quot; and a blank line separating each message. Lines in the message content beginning with &quot;From &quot; (preceded by zero or more '&gt;' characters) have an additional '&gt;' character added. This reversible escaping is termed &quot;mboxrd&quot; format and described in detail here:</dd>
</dl> <p>&lt;http://homepage.ntlworld.com/jonathan.deboynepollard/FGA/mail-mbox-formats.html&gt;</p><dl> 
<dt><b>raw (default if <b>--part</b> is given)</b></dt> 
<dd>Write the raw bytes of the given MIME part of a message to standard out. For this format, it is an error to specify a query that matches more than one message. <p>If the specified part is a leaf part, this outputs the body of the part after performing content transfer decoding (but no charset conversion). This is suitable for saving attachments, for example.</p> <p>For a multipart or message part, the output includes the part headers as well as the body (including all child parts). No decoding is performed because multipart and message parts cannot have non-trivial content transfer encoding. Consumers of this may need to implement MIME decoding and similar functions.</p> </dd>
</dl>
<dl> 
<dt><b>--format-version=N</b></dt> 
<dd>Use the specified structured output format version. This is intended for programs that invoke notmuch internally. If omitted, the latest supported version will be used.</dd>
</dl><dl> 
<dt><b>--part=N</b></dt> 
<dd>Output the single decoded MIME part N of a single message. The search terms must match only a single message. Message parts are numbered in a depth-first walk of the message MIME structure, and are identified in the 'json', 'sexp' or 'text' output formats. <p>Note that even a message with no MIME structure or a single body part still has two MIME parts: part 0 is the whole message (headers and body) and part 1 is just the body.</p> </dd>
</dl><dl> 
<dt><b>--sort=(newest-first|oldest-first)</b></dt> 
<dd>This option can be used to present results in either chronological order (<b>oldest-first</b>) or reverse chronological order (<b>newest-first</b>). <p>Only threads as a whole are reordered. Ordering of messages within each thread will not be affected by this flag, since that order is always determined by the thread's replies.</p> <p>By default, results will be displayed in reverse chronological order, (that is, the newest results will be displayed first).</p> </dd>
</dl><dl> 
<dt><b>--offset=[-]N</b></dt> 
<dd>Skip displaying the first N results. With the leading '-', start at the Nth result from the end.</dd>
</dl><dl> 
<dt><b>--limit=N</b></dt> 
<dd>Limit the number of displayed results to N.</dd>
</dl><dl> 
<dt><b>--verify</b></dt> 
<dd>Compute and report the validity of any MIME cryptographic signatures found in the selected content (e.g., &quot;multipart/signed&quot; parts). Status of the signature will be reported (currently only supported with <b>--format=json</b> and <b>--format=sexp</b>), and the multipart/signed part will be replaced by the signed data.</dd>
</dl><dl> 
<dt><b>--decrypt=(false|auto|true|stash)</b></dt> 
<dd>If <b>true</b>, decrypt any MIME encrypted parts found in the selected content (e.g., &quot;multipart/encrypted&quot; parts). Status of the decryption will be reported (currently only supported with <b>--format=json</b> and <b>--format=sexp</b>) and on successful decryption the multipart/encrypted part will be replaced by the decrypted content. <p><b>stash</b> behaves like <b>true</b>, but upon successful decryption it will also stash the message's session key in the database, and index the cleartext of the message, enabling automatic decryption in the future.</p> <p>If <b>auto</b>, and a session key is already known for the message, then it will be decrypted, but notmuch will not try to access the user's keys.</p> <p>Use <b>false</b> to avoid even automatic decryption.</p> <p>Non-automatic decryption (<b>stash</b> or <b>true</b>, in the absence of a stashed session key) expects a functioning <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a>(1) &lt;https://manpages.debian.org/gpg-agent.1.html&gt;</b> to provide any needed credentials. Without one, the decryption will fail.</p> <p>Note: setting either <b>true</b> or <b>stash</b> here implies <b>--verify</b>.</p> <p>Here is a table that summarizes each of these policies:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">false</td> <td style="border-right-style: solid;">auto</td> <td style="border-right-style: solid;">true</td> <td>stash</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Show cleartext if session key is already known</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">X</td> <td style="border-right-style: solid;">X</td> <td>X</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Use secret keys to show cleartext</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">X</td> <td>X</td> </tr> <tr> <td style="border-right-style: solid;">Stash any newly recovered session keys, reindexing message if found</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td>X</td> </tr> </table> <p>Note: <b>--decrypt=stash</b> requires write access to the database. Otherwise, <b>notmuch show</b> operates entirely in read-only mode.</p> <p>Default: <b>auto</b></p> </dd>
</dl><dl> 
<dt><b>--exclude=(true|false)</b></dt> 
<dd>Specify whether to omit threads only matching search.exclude_tags from the search results (the default) or not. In either case the excluded message will be marked with the exclude flag (except when output=mbox when there is nowhere to put the flag). <p>If <b>--entire-thread</b> is specified then complete threads are returned regardless (with the excluded flag being set when appropriate) but threads that only match in an excluded message are not returned when <b>--exclude=true.</b></p> <p>The default is <b>--exclude=true.</b></p> </dd>
</dl><dl> 
<dt><b>--body=(true|false)</b></dt> 
<dd>If true (the default) <b>notmuch show</b> includes the bodies of the messages in the output; if false, bodies are omitted. <b>--body=false</b> is only implemented for the text, json and sexp formats and it is incompatible with <b>--part &gt; 0.</b> <p>This is useful if the caller only needs the headers as body-less output is much faster and substantially smaller.</p> </dd>
</dl><dl> 
<dt><b>--include-html</b></dt> 
<dd>Include &quot;text/html&quot; parts as part of the output (currently only supported with <b>--format=text</b>, <b>--format=json</b> and <b>--format=sexp</b>). By default, unless <b>--part=N</b> is used to select a specific part or <b>--include-html</b> is used to include all &quot;text/html&quot; parts, no part with content type &quot;text/html&quot; is included in the output.</dd>
</dl><p>A common use of <b>notmuch show</b> is to display a single thread of email messages. For this, use a search term of &quot;thread:&lt;thread-id&gt;&quot; as can be seen in the first column of output from the notmuch-search command.</p> <h2>CONFIGURATION</h2>
<p>Structured output (json / sexp) is influenced by the configuration option show.extra_headers. See notmuch-config for details.</p> <h2>EXIT STATUS</h2>
<p>This command supports the following special exit status codes</p> <dl> 
<dt><b><b>20</b></b></dt> 
<dd>The requested format version is too old.</dd> 
<dt><b><b>21</b></b></dt> 
<dd>The requested format version is too new.</dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, notmuch-config, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
