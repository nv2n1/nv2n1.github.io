---
title: "rt-munge-attachments(8)"
name: "rt-munge-attachments"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-munge-attachments/"
description: "rt-munge-attachments – Remove or replace strings in attachment records"
---

<p>rt-munge-attachments – Remove or replace strings in attachment records</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-munge-attachments --search="user1@example.com" --replace="removed-user@example.com"</code></pre><h2>DESCRIPTION</h2>
<p>In RT, &quot;attachments&quot; contain all correspondence on tickets, not just file-based attachments. Although attachments are normally not modified by RT once created, this script provides a way to change or remove personalized data like email addresses that might be contained in the headers or bodies of RT attachment records. This allows admins to comply with GDPR regulations, but retain ticket histories with remaining non-personal information.</p>
<p>A transaction is recorded when this script modifies content so there is a record that something was changed on the ticket. Details of the change are not recorded since the values would likely contain personal information which the script was run to remove.</p>
<p>If modifying ticket history violates audit policies, admins should not use this script.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--search=SEARCH</dt> 
<dd>Provide a string to search the header and content columns in the attachments table. If a match is found the content will be removed unless a replacement is provided.</dd> 
<dt>--replace=REPLACEMENT</dt> 
<dd>Provide a string to replace the value matched by the search.</dd> 
<dt>--tickets=1,2,3</dt> 
<dd>Limit attachments to the specified tickets. Note that if tickets or transactions are not specified, RT will pre-filter attachments by the search string use SQL, which might bypass attachments of which contents are encoded(like base64). Use this option to prevent the pre-filter behavior.</dd> 
<dt>--transactions=123,456,7</dt> 
<dd>Limit attachments to the specified transactions. If specified the default pre-filtering will be prevented. This option can work alongside the --tickets flag.</dd> 
<dt>--skip-headers</dt> 
<dd>By default headers are also munged, to disable munging of headers set the --skip-headers flag.</dd> 
<dt>--skip-content</dt> 
<dd>By default transaction content is munged, to disable munging of content set the --skip-content flag.</dd>
</dl>
