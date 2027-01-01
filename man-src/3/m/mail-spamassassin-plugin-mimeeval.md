---
title: "Mail::SpamAssassin::Plugin::MIMEEval(3)"
name: "mail-spamassassin-plugin-mimeeval"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-mimeeval/"
description: "Mail::SpamAssassin::Plugin::MIMEEval – perform various tests against MIME structure and body"
---

<p>Mail::SpamAssassin::Plugin::MIMEEval – perform various tests against MIME structure and body</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin    Mail::SpamAssassin::Plugin::MIMEEval
  body NAME_OF_RULE  eval:check_for_mime
  body NAME_OF_RULE  eval:check_for_mime_html
  body NAME_OF_RULE  eval:check_for_mime_html_only
  body NAME_OF_RULE  eval:check_mime_multipart_ratio
  body NAME_OF_RULE  eval:check_msg_parse_flags
  body NAME_OF_RULE  eval:check_for_ascii_text_illegal
  body NAME_OF_RULE  eval:check_abundant_unicode_ratio
  body NAME_OF_RULE  eval:check_for_faraway_charset
  body NAME_OF_RULE  eval:check_for_uppercase
  body NAME_OF_RULE  eval:check_ma_non_text
  body NAME_OF_RULE  eval:check_base64_length
  body NAME_OF_RULE  eval:check_qp_ratio</code></pre><h2>DESCRIPTION</h2>
<p>Perform various tests against MIME structure and body.</p>
<dl> 
<dt>has_check_for_ascii_text_illegal</dt> 
<dd>Adds capability check for &quot;if <b>can()</b>&quot; for check_for_ascii_text_illegal</dd> 
<dt>check_for_ascii_text_illegal</dt> 
<dd>If a MIME part claims to be text/plain or text/plain;charset=us-ascii and the Content-Transfer-Encoding is 7bit (either explicitly or by default), then we should enforce the actual text being only TAB, NL, SPACE through TILDE, i.e. all 7bit characters excluding NO-WS-CTL (per RFC-2822). <p>All mainstream MTA's get this right.</p> </dd> 
<dt>has_check_abundant_unicode_ratio</dt> 
<dd>Adds capability check for &quot;if <b>can()</b>&quot; for check_abundant_unicode_ratio</dd> 
<dt>check_abundant_unicode_ratio</dt> 
<dd>A MIME part claiming to be text/plain and containing Unicode characters must be encoded as quoted-printable or base64, or use UTF data coding (typically with 8bit encoding). Any message in 7bit or 8bit encoding containing (HTML) Unicode entities will not render them as Unicode, but literally. <p>Thus a few such sequences might occur on a mailing list of developers discussing such characters, but a message with a high density of such characters is likely spam.</p> </dd> 
<dt>check_for_mime</dt> 
<dd>Check for various MIME properties. <p>Use in rules such as:</p>  <pre>  rawbody MIME_BASE64      eval:check_for_mime('mime_base64_count')
  describe MIME_BASE64     Includes a base64 attachment
  mime_base64_count
  mime_base64_encoded_text
  mime_body_html_count
  mime_body_text_count
  mime_faraway_charset
  mime_missing_boundary
  mime_multipart_alternative
  mime_multipart_ratio
  mime_qp_count
  mime_qp_long_line
  mime_qp_ratio
  mime_ascii_text_illegal
  mime_text_unicode_ratio
    </pre> </dd> 
<dt>check_for_mime_html_only</dt> 
<dd>Check for messages containing only text/html body parts</dd> 
<dt>has_check_qp_ratio</dt> 
<dd>Adds capability check for &quot;if <b>can()</b>&quot; for check_qp_ratio</dd> 
<dt>check_qp_ratio</dt> 
<dd>Takes a min ratio to use in eval to see if there is an spamminess to the ratio of quoted printable to total bytes in an email.</dd>
</dl>
