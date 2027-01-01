---
title: "Mail::MIMEDefang::MIME(3)"
name: "mail-mimedefang-mime"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-mime/"
description: "Mail::MIMEDefang::MIME – MIME objects interface methods for email filters"
---

<p>Mail::MIMEDefang::MIME – MIME objects interface methods for email filters</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::MIME are a set of methods that can be called from <i>mimedefang-filter</i> to operate on MIME objects.</p> <h2>METHODS</h2>
<dl> 
<dt>collect_parts</dt> 
<dd>Method that adds parts to the array @FlatParts for flattening.</dd> 
<dt>takeStabAtFilename ( $entity )</dt> 
<dd>Makes a guess at a filename for the attachment. Calls MIME::Head's <b>recommended_filename()</b> method, which tries 'Content-Disposition.filename'and if not found, 'Content-Type.name'. <p>Returns a MIME-decoded filename, or a blank string if none found.</p> </dd> 
<dt>find_part</dt> 
<dd>Method that returns the first MIME entity of type $content_type, &quot;undef&quot; if none exists.</dd> 
<dt>append_to_part</dt> 
<dd>Method that appends text to $part</dd> 
<dt>remove_redundant_html_parts</dt> 
<dd>Method that rebuilds the email message without redundant HTML parts. That is, if a multipart/alternative entity contains text/plain and text/html parts, the text/html part will be removed.</dd> 
<dt>append_to_html_part</dt> 
<dd>Method that appends text to the spicified mime part, but does so by parsing HTML and adding the text before &lt;/body&gt; or &lt;/html&gt; tags.</dd> 
<dt>append_text_boilerplate</dt> 
<dd>Method that appends text to text/plain part or parts.</dd> 
<dt>append_html_boilerplate</dt> 
<dd>Method that appends text to text/html part or parts. It tries to be clever and inserts the text before the &lt;/body&gt; tag to be able of being seen.</dd> 
<dt>anonymize_uri</dt> 
<dd>Anonymize urls by removing all utm_* parameters, takes the message part as parameter and returns a boolean value if the sub succeeded or not.</dd>
</dl>
