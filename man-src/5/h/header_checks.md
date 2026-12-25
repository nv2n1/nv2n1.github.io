---
title: "header_checks(5)"
name: "header_checks"
section: "5"
letter: "h"
url: "/docs/linux/man/5-header_checks/"
description: "header_checks – Postfix built-in content inspection"
---

<p>header_checks – Postfix built-in content inspection</p> <h2>SYNOPSIS</h2>
<pre><code>header_checks = pcre:/etc/postfix/header_checks
mime_header_checks = pcre:/etc/postfix/mime_header_checks
nested_header_checks = pcre:/etc/postfix/nested_header_checks
body_checks = pcre:/etc/postfix/body_checks
milter_header_checks = pcre:/etc/postfix/milter_header_checks
smtp_header_checks = pcre:/etc/postfix/smtp_header_checks
smtp_mime_header_checks = pcre:/etc/postfix/smtp_mime_header_checks
smtp_nested_header_checks = pcre:/etc/postfix/smtp_nested_header_checks
smtp_body_checks = pcre:/etc/postfix/smtp_body_checks
postmap -q "string" pcre:/etc/postfix/filename
postmap -q - pcre:/etc/postfix/filename &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>This document describes access control on the content of message headers and message body lines; it is implemented by the Postfix <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) server before mail is queued. See <b><a href="/docs/linux/man/5-access/">access</a></b>(5) for access control on remote SMTP client information.</p>
<p>Each message header or message body line is compared against a list of patterns. When a match is found the corresponding action is executed, and the matching process is repeated for the next message header or message body line.</p>
<p>Note: message headers are examined one logical header at a time, even when a message header spans multiple lines. Body lines are always examined one line at a time.</p>
<p>For examples, see the EXAMPLES section at the end of this manual page.</p>
<p>Postfix header or body_checks are designed to stop a flood of mail from worms or viruses; they do not decode attachments, and they do not unzip archives. See the documents referenced below in the README FILES section if you need more sophisticated content analysis.</p> <h2>FILTERS WHILE RECEIVING MAIL</h2>
<pre></pre>
<p>Postfix implements the following four built-in content inspection classes while receiving mail:</p>
<dl> 
<dt><b>header_checks</b> (default: empty)</dt> 
<dd>These are applied to initial message headers (except for the headers that are processed with <b>mime_header_checks</b>).</dd> 
<dt><b>mime_header_checks</b> (default: <b>$header_checks</b>)</dt> 
<dd>These are applied to MIME related message headers only. <p>This feature is available in Postfix 2.0 and later.</p> </dd> 
<dt><b>nested_header_checks</b> (default: <b>$header_checks</b>)</dt> 
<dd>These are applied to message headers of attached email messages (except for the headers that are processed with <b>mime_header_checks</b>). <p>This feature is available in Postfix 2.0 and later.</p> </dd> 
<dt><b>body_checks</b></dt> 
<dd>These are applied to all other content, including multi-part message boundaries. <p>With Postfix versions before 2.0, all content after the initial message headers is treated as body content.</p> </dd>
</dl> <h2>FILTERS AFTER RECEIVING MAIL</h2>
<pre></pre>
<p>Postfix supports a subset of the built-in content inspection classes after the message is received:</p>
<dl> 
<dt><b>milter_header_checks</b> (default: empty)</dt> 
<dd>These are applied to headers that are added with Milter applications. <p>This feature is available in Postfix 2.7 and later.</p> </dd>
</dl> <h2>FILTERS WHILE DELIVERING MAIL</h2>
<pre></pre>
<p>Postfix supports all four content inspection classes while delivering mail via SMTP.</p>
<dl> 
<dt><b>smtp_header_checks</b> (default: empty)</dt> 
 
<dt><b>smtp_mime_header_checks</b> (default: empty)</dt> 
 
<dt><b>smtp_nested_header_checks</b> (default: empty)</dt> 
 
<dt><b>smtp_body_checks</b> (default: empty)</dt> 
<dd>These features are available in Postfix 2.5 and later.</dd>
</dl> <h2>COMPATIBILITY</h2>
<pre></pre>
<p>With Postfix version 2.2 and earlier specify &quot;<b>postmap</b> <b>-fq</b>&quot; to query a table that contains case sensitive patterns. By default, regexp: and pcre: patterns are case insensitive.</p> <h2>TABLE FORMAT</h2>
<pre></pre>
<p>This document assumes that header and body_checks rules are specified in the form of Postfix regular expression lookup tables. Usually the best performance is obtained with <b>pcre</b> (Perl Compatible Regular Expression) tables. The <b>regexp</b> (POSIX regular expressions) tables are usually slower, but more widely available. Use the command &quot;<b>postconf -m</b>&quot; to find out what lookup table types your Postfix system supports.</p>
<p>The general format of Postfix regular expression tables is given below. For a discussion of specific pattern or flags syntax, see <b><a href="/docs/linux/man/5-pcre_table/">pcre_table</a></b>(5) or <b><a href="/docs/linux/man/5-regexp_table/">regexp_table</a></b>(5), respectively.</p>
<dl> 
<dt><b>/</b><i>pattern</i><b>/</b><i>flags action</i></dt> 
<dd>When /<i>pattern</i>/ matches the input string, execute the corresponding <i>action</i>. See below for a list of possible actions.</dd> 
<dt><b>!/</b><i>pattern</i><b>/</b><i>flags action</i></dt> 
<dd>When /<i>pattern</i>/ does <b>not</b> match the input string, execute the corresponding <i>action</i>.</dd> 
<dt><b>if /</b><i>pattern</i><b>/</b><i>flags</i></dt> 
 
<dt><b>endif</b></dt> 
<dd>If the input string matches /<i>pattern</i>/, then match that input string against the patterns between <b>if</b> and <b>endif</b>. The <b>if</b>..<b>endif</b> can nest. <p>Note: do not prepend whitespace to patterns inside <b>if</b>..<b>endif</b>.</p> </dd> 
<dt><b>if !/</b><i>pattern</i><b>/</b><i>flags</i></dt> 
 
<dt><b>endif</b></dt> 
<dd>If the input string does not match /<i>pattern</i>/, then match that input string against the patterns between <b>if</b> and <b>endif</b>. The <b>if</b>..<b>endif</b> can nest.</dd> 
<dt>blank lines and comments</dt> 
<dd>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a `#'.</dd> 
<dt>multi-line text</dt> 
<dd>A pattern/action line starts with non-whitespace text. A line that starts with whitespace continues a logical line.</dd>
</dl> <h2>TABLE SEARCH ORDER</h2>
<pre></pre>
<p>For each line of message input, the patterns are applied in the order as specified in the table. When a pattern is found that matches the input line, the corresponding action is executed and then the next input line is inspected.</p> <h2>TEXT SUBSTITUTION</h2>
<pre></pre>
<p>Substitution of substrings from the matched expression into the <i>action</i> string is possible using the conventional Perl syntax (<b>$1</b>, <b>$2</b>, etc.). The macros in the result string may need to be written as <b>${n}</b> or <b>$(n)</b> if they aren't followed by whitespace.</p>
<p>Note: since negated patterns (those preceded by <b>!</b>) return a result when the expression does not match, substitutions are not available for negated patterns.</p> <h2>ACTIONS</h2>
<pre></pre>
<p>Action names are case insensitive. They are shown in upper case for consistency with other Postfix documentation.</p>
<dl> 
<dt><b>BCC </b><i>user@domain</i></dt> 
<dd>Add the specified address as a BCC recipient, and inspect the next input line. The address must have a local part and domain part. The number of BCC addresses that can be added is limited only by the amount of available storage space. <p>Note 1: the BCC address is added as if it was specified with NOTIFY=NONE. The sender will not be notified when the BCC address is undeliverable, as long as all down-stream software implements RFC 3461.</p> <p>Note 2: this ignores duplicate addresses (with the same delivery status notification options).</p> <p>This feature is available in Postfix 3.0 and later.</p> <p>This feature is not supported with smtp header/body checks.</p> </dd> 
<dt><b>DISCARD </b><i>optional text...</i></dt> 
<dd>Claim successful delivery and silently discard the message. Do not inspect the remainder of the input message. Log the optional text if specified, otherwise log a generic message. <p>Note: this action disables further header or body_checks inspection of the current message and affects all recipients. To discard only one recipient without discarding the entire message, use the <a href="/docs/linux/man/5-transport/">transport</a>(5) table to direct mail to the <a href="/docs/linux/man/8-discard/">discard</a>(8) service.</p> <p>This feature is available in Postfix 2.0 and later.</p> <p>This feature is not supported with smtp header/body checks.</p> </dd> 
<dt><b>DUNNO</b></dt> 
<dd>Pretend that the input line did not match any pattern, and inspect the next input line. This action can be used to shorten the table search. <p>For backwards compatibility reasons, Postfix also accepts <b>OK</b> but it is (and always has been) treated as <b>DUNNO</b>.</p> <p>This feature is available in Postfix 2.1 and later.</p> </dd> 
<dt><b>FILTER </b><i>transport:destination</i></dt> 
<dd>Override the content_filter parameter setting, and inspect the next input line. After the message is queued, send the entire message through the specified external content filter. The <i>transport</i> name specifies the first field of a mail delivery agent definition in master.cf; the syntax of the next-hop <i>destination</i> is described in the manual page of the corresponding delivery agent. More information about external content filters is in the Postfix FILTER_README file. <p>Note 1: do not use $<i>number</i> regular expression substitutions for <i>transport</i> or <i>destination</i> unless you know that the information has a trusted origin.</p> <p>Note 2: this action overrides the main.cf <b>content_filter</b> setting, and affects all recipients of the message. In the case that multiple <b>FILTER</b> actions fire, only the last one is executed.</p> <p>Note 3: the purpose of the FILTER command is to override message routing. To override the recipient's <i>transport</i> but not the next-hop <i>destination</i>, specify an empty filter <i>destination</i> (Postfix 2.7 and later), or specify a <i>transport:destination</i> that delivers through a different Postfix instance (Postfix 2.6 and earlier). Other options are using the recipient-dependent <b>transport_maps</b> or the sender-dependent <b>sender_dependent_default_transport_maps</b> features.</p> <p>This feature is available in Postfix 2.0 and later.</p> <p>This feature is not supported with smtp header/body checks.</p> </dd> 
<dt><b>HOLD </b><i>optional text...</i></dt> 
<dd>Arrange for the message to be placed on the <b>hold</b> queue, and inspect the next input line. The message remains on <b>hold</b> until someone either deletes it or releases it for delivery. Log the optional text if specified, otherwise log a generic message. <p>Mail that is placed on hold can be examined with the <b><a href="/docs/linux/man/1-postcat/">postcat</a></b>(1) command, and can be destroyed or released with the <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) command.</p> <p>Note: use &quot;<b>postsuper -r</b>&quot; to release mail that was kept on hold for a significant fraction of <b>$maximal_queue_lifetime</b> or <b>$bounce_queue_lifetime</b>, or longer. Use &quot;<b>postsuper -H</b>&quot; only for mail that will not expire within a few delivery attempts.</p> <p>Note: this action affects all recipients of the message.</p> <p>This feature is available in Postfix 2.0 and later.</p> <p>This feature is not supported with smtp header/body checks.</p> </dd> 
<dt><b>IGNORE</b></dt> 
<dd>Delete the current line from the input, and inspect the next input line. See <b>STRIP</b> for an alternative that logs the action.</dd> 
<dt><b>INFO </b><i>optional text...</i></dt> 
<dd>Log an &quot;info:&quot; record with the <i>optional text...</i> (or log a generic text), and inspect the next input line. This action is useful for routine logging or for debugging. <p>This feature is available in Postfix 2.8 and later.</p> </dd> 
<dt><b>PASS </b><i>optional text...</i></dt> 
<dd>Log a &quot;pass:&quot; record with the <i>optional text...</i> (or log a generic text), and turn off header, body, and Milter inspection for the remainder of this message. <p>Note: this feature relies on trust in information that is easy to forge.</p> <p>This feature is available in Postfix 3.2 and later.</p> <p>This feature is not supported with smtp header/body checks.</p> </dd> 
<dt><b>PREPEND </b><i>text...</i></dt> 
<dd>Prepend one line with the specified text, and inspect the next input line. <p>Notes:</p> </dd>
</dl> <ul> <li>The prepended text is output on a separate line, immediately before the input that triggered the <b>PREPEND</b> action.</li> <li>The prepended text is not considered part of the input stream: it is not subject to header/body checks or address rewriting, and it does not affect the way that Postfix adds missing message headers.</li> <li>When prepending text before a message header line, the prepended text must begin with a valid message header label.</li> <li>This action cannot be used to prepend multi-line text.</li>
</ul> <dl> 
 
<dd>This feature is available in Postfix 2.1 and later. <p>This feature is not supported with milter_header_checks.</p> </dd> 
<dt><b>REDIRECT </b><i>user@domain</i></dt> 
<dd>Write a message redirection request to the queue file, and inspect the next input line. After the message is queued, it will be sent to the specified address instead of the intended recipient(s). <p>Note 1: this action overrides the <b>FILTER</b> action, and affects all recipients of the message. If multiple <b>REDIRECT</b> actions fire, only the last one is executed.</p> <p>Note 2: a REDIRECT address is subject to canonicalization (add missing domain) but NOT subject to canonical, masquerade, bcc, or virtual alias mapping.</p> <p>This feature is available in Postfix 2.1 and later.</p> <p>This feature is not supported with smtp header/body checks.</p> </dd> 
<dt><b>REPLACE </b><i>text...</i></dt> 
<dd>Replace the current line with the specified text, and inspect the next input line. <p>This feature is available in Postfix 2.2 and later. The description below applies to Postfix 2.2.2 and later.</p> <p>Notes:</p> </dd>
</dl> <ul> <li>When replacing a message header line, the replacement text must begin with a valid header label.</li> <li>The replaced text remains part of the input stream. Unlike the result from the <b>PREPEND</b> action, a replaced message header may be subject to address rewriting and may affect the way that Postfix adds missing message headers.</li>
</ul> <dl> 
<dt><b>REJECT </b><i>optional text...</i></dt> 
<dd>Reject the entire message. Do not inspect the remainder of the input message. Reply with <i>optional text...</i> when the optional text is specified, otherwise reply with a generic error message. <p>Note: this action disables further header or body_checks inspection of the current message and affects all recipients.</p> <p>Postfix version 2.3 and later support enhanced status codes. When no code is specified at the beginning of <i>optional</i> <i>text...</i>, Postfix inserts a default enhanced status code of &quot;5.7.1&quot;.</p> <p>This feature is not supported with smtp header/body checks.</p> </dd> 
<dt><b>STRIP </b><i>optional text...</i></dt> 
<dd>Log a &quot;strip:&quot; record with the <i>optional text...</i> (or log a generic text), delete the input line from the input, and inspect the next input line. See <b>IGNORE</b> for a silent alternative. <p>This feature is available in Postfix 3.2 and later.</p> </dd> 
<dt><b>WARN </b><i>optional text...</i></dt> 
<dd>Log a &quot;warning:&quot; record with the <i>optional text...</i> (or log a generic text), and inspect the next input line. This action is useful for debugging and for testing a pattern before applying more drastic actions.</dd>
</dl> <h2>BUGS</h2><p>Empty lines never match, because some map types mis-behave when given a zero-length search string. This limitation may be removed for regular expression tables in a future release.</p>
<p>Many people overlook the main limitations of header and body_checks rules.</p>
<ul> <li>These rules operate on one logical message header or one body line at a time. A decision made for one line is not carried over to the next line.</li> <li>If text in the message body is encoded (RFC 2045) then the rules need to be specified for the encoded form.</li> <li>Likewise, when message headers are encoded (RFC 2047) then the rules need to be specified for the encoded form.</li>
</ul>
<p>Message headers added by the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon itself are excluded from inspection. Examples of such message headers are <b>From:</b>, <b>To:</b>, <b>Message-ID:</b>, <b>Date:</b>.</p>
<p>Message headers deleted by the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon will be examined before they are deleted. Examples are: <b>Bcc:</b>, <b>Content-Length:</b>, <b>Return-Path:</b>.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<dl> 
<dt><b>body_checks (empty)</b></dt> 
<dd>Optional lookup tables for content inspection as specified in the <b><a href="/docs/linux/man/5-body_checks/">body_checks</a></b>(5) manual page.</dd> 
<dt><b>body_checks_size_limit (51200)</b></dt> 
<dd>How much text in a message body segment (or attachment, if you prefer to use that term) is subjected to body_checks inspection.</dd> 
<dt><b>header_checks (empty)</b></dt> 
<dd>Optional lookup tables for content inspection of primary non-MIME message headers, as specified in the <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) manual page.</dd> 
<dt><b>mime_header_checks ($header_checks)</b></dt> 
<dd>Optional lookup tables for content inspection of MIME related message headers, as described in the <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) manual page.</dd> 
<dt><b>nested_header_checks ($header_checks)</b></dt> 
<dd>Optional lookup tables for content inspection of non-MIME message headers in attached messages, as described in the <b><a href="/docs/linux/man/5-header_checks/">header_checks</a></b>(5) manual page.</dd> 
<dt><b>disable_mime_input_processing (no)</b></dt> 
<dd>Turn off MIME processing while receiving mail.</dd>
</dl> <h2>EXAMPLES</h2>
<pre></pre>
<p>Header pattern to block attachments with bad file name extensions. For convenience, the PCRE /x flag is specified, so that there is no need to collapse the pattern into a single line of text. The purpose of the [[:xdigit:]] sub-expressions is to recognize Windows CLSID strings.</p>

<pre>/etc/postfix/main.cf:
    header_checks = pcre:/etc/postfix/header_checks.pcre
/etc/postfix/header_checks.pcre:
    /^Content-(Disposition|Type).*name\s*=\s*&quot;?([^;]*(\.|=2E)(
      ade|adp|asp|bas|bat|chm|cmd|com|cpl|crt|dll|exe|
      hlp|ht[at]|
      inf|ins|isp|jse?|lnk|md[betw]|ms[cipt]|nws|
      \{[[:xdigit:]]{8}(?:-[[:xdigit:]]{4}){3}-[[:xdigit:]]{12}\}|
      ops|pcd|pif|prf|reg|sc[frt]|sh[bsm]|swf|
      vb[esx]?|vxd|ws[cfh]))(\?=)?&quot;?\s*(;|$)/x
        REJECT Attachment name &quot;$2&quot; may not end with &quot;.$4&quot;</pre>
<p>Body pattern to stop a specific HTML browser vulnerability exploit.</p>

<pre>/etc/postfix/main.cf:
    body_checks = regexp:/etc/postfix/body_checks
/etc/postfix/body_checks:
    /^&lt;iframe src=(3D)?cid:.* height=(3D)?0 width=(3D)?0&gt;$/
        REJECT IFRAME vulnerability exploit</pre> <h2>SEE ALSO</h2>
<pre>cleanup(8), canonicalize and enqueue Postfix message
pcre_table(5), format of PCRE lookup tables
regexp_table(5), format of POSIX regular expression tables
postconf(1), Postfix configuration utility
postmap(1), Postfix lookup table management
postsuper(1), Postfix janitor
postcat(1), show Postfix queue file contents
RFC 2045, base64 and quoted-printable encoding rules
RFC 2047, message header encoding for non-ASCII text</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview
CONTENT_INSPECTION_README, Postfix content inspection overview
BUILTIN_FILTER_README, Postfix built-in content inspection
BACKSCATTER_README, blocking returned forged mail</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
