---
title: "notmuch-reply(1)"
name: "notmuch-reply"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-reply/"
description: "notmuch-reply – constructs a reply template for a set of messages"
---

<p>notmuch-reply – constructs a reply template for a set of messages</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch reply [option ...] &lt;search-term&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a reply template for a set of messages.</p>
<p>To make replying to email easier, <b>notmuch reply</b> takes an existing set of messages and constructs a suitable mail template. Its To: address is set according to the original email in this way: if the Reply-to: header is present and different from any To:/Cc: address it is used, otherwise From: header is used. Unless <b>--reply-to=sender</b> is specified, values from the To: and Cc: headers are copied, but not including any of the current user's email addresses (as configured in primary_mail or other_email in the .notmuch-config file) in the recipient list.</p>
<p>It also builds a suitable new subject, including Re: at the front (if not already present), and adding the message IDs of the messages being replied to to the References list and setting the In-Reply-To: field correctly.</p>
<p>Finally, the original contents of the emails are quoted by prefixing each line with '&gt; ' and included in the body.</p>
<p>The resulting message template is output to stdout.</p>
<p>Supported options for <b>reply</b> include</p> <dl> 
<dt><b>--duplicate=N</b></dt> 
<dd>Reply to duplicate number N. The numbering starts from 1, and matches the order used by <b>show --duplicate</b> and <b>search --output=files</b>.</dd>
</dl><dl> 
<dt><b>--format=(default|json|sexp|headers-only)</b></dt> 

</dl> <dl> 
<dt><b>default</b></dt> 
<dd>Includes subject and quoted message body as an RFC 2822 message.</dd> 
<dt><b>json</b></dt> 
<dd>Produces JSON output containing headers for a reply message and the contents of the original message. This output can be used by a client to create a reply message intelligently.</dd> 
<dt><b>sexp</b></dt> 
<dd>Produces S-Expression output containing headers for a reply message and the contents of the original message. This output can be used by a client to create a reply message intelligently.</dd> 
<dt><b>headers-only</b></dt> 
<dd>Only produces In-Reply-To, References, To, Cc, and Bcc headers.</dd>
</dl>
<dl> 
<dt><b>--format-version=N</b></dt> 
<dd>Use the specified structured output format version. This is intended for programs that invoke notmuch internally. If omitted, the latest supported version will be used.</dd>
</dl><dl> 
<dt><b>--reply-to=(all|sender)</b></dt> 

</dl> <dl> 
<dt><b>all (default)</b></dt> 
<dd>Replies to all addresses.</dd> 
<dt><b>sender</b></dt> 
<dd>Replies only to the sender. If replying to user's own message (Reply-to: or From: header is one of the user's configured email addresses), try To:, Cc:, and Bcc: headers in this order, and copy values from the first that contains something other than only the user's addresses.</dd>
</dl>
<dl> 
<dt><b>--decrypt=(false|auto|true)</b></dt> 
<dd>If <b>true</b>, decrypt any MIME encrypted parts found in the selected content (i.e., &quot;multipart/encrypted&quot; parts). Status of the decryption will be reported (currently only supported with <b>--format=json</b> and <b>--format=sexp</b>), and on successful decryption the multipart/encrypted part will be replaced by the decrypted content. <p>If <b>auto</b>, and a session key is already known for the message, then it will be decrypted, but notmuch will not try to access the user's secret keys.</p> <p>Use <b>false</b> to avoid even automatic decryption.</p> <p>Non-automatic decryption expects a functioning <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a>(1) &lt;https://manpages.debian.org/gpg-agent.1.html&gt;</b> to provide any needed credentials. Without one, the decryption will likely fail.</p> <p>Default: <b>auto</b></p> </dd>
</dl><p>See notmuch-search-terms for details of the supported syntax for &lt;search-terms&gt;.</p>
<p>Note: It is most common to use <b>notmuch reply</b> with a search string matching a single message, (such as id:&lt;message-id&gt;), but it can be useful to reply to several messages at once. For example, when a series of patches are sent in a single thread, replying to the entire thread allows for the reply to comment on issues found in multiple patches. The default format supports replying to multiple messages at once, but the JSON and S-Expression formats do not.</p> <h2>EXIT STATUS</h2>
<p>This command supports the following special exit status codes</p> <dl> 
<dt><b><b>20</b></b></dt> 
<dd>The requested format version is too old.</dd> 
<dt><b><b>21</b></b></dt> 
<dd>The requested format version is too new.</dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, notmuch-config, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
