---
title: "Mail::SpamAssassin::Message::Node(3)"
name: "mail-spamassassin-message-node"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-message-node/"
description: "Mail::SpamAssassin::Message::Node – decode, render, and make available MIME message parts"
---

<p>Mail::SpamAssassin::Message::Node – decode, render, and make available MIME message parts</p> <h2>DESCRIPTION</h2>
<p>This module will encapsulate an email message and allow access to the various MIME message parts.</p> <h2>PUBLIC METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Generates an empty Node object and returns it. Typically only called by functions in Message.</dd> 
<dt><b>find_parts()</b></dt> 
<dd>Used to search the tree for specific MIME parts. An array of matching Node objects (pointers into the tree) is returned. The parameters that can be passed in are (in order, all scalars): <p>Regexp - Used to match against each part's Content-Type header, specifically the type and not the rest of the header. ie: &quot;Content-type: text/html; encoding=quoted-printable&quot; has a type of &quot;text/html&quot;. If no regexp is specified, <b>find_parts()</b> will return an empty array.</p> <p>Only_leaves - By default, <b>find_parts()</b> will return any part that matches the regexp, including multipart. If you only want to see leaves of the tree (ie: parts that aren't multipart), set this to true (1).</p> <p>Recursive - By default, when <b>find_parts()</b> finds a multipart which has parts underneath it, it will recurse through all sub-children. If set to 0, only look at the part and any direct children of the part.</p> </dd> 
<dt><b>header()</b></dt> 
<dd>Stores and retrieves headers from a specific MIME part. The first parameter is the header name. If there is no other parameter, the header is retrieved. If there is a second parameter, the header is stored. <p>Header names are case-insensitive and are stored in both raw and decoded form. Using <b>header()</b>, only the decoded form is retrievable.</p> <p>For retrieval, if <b>header()</b> is called in an array context, an array will be returned with each header entry in a different element. In a scalar context, the last specific header is returned.</p> <p>ie: If 'Subject' is specified as the header, and there are 2 Subject headers in a message, the last/bottom one in the message is returned in scalar context or both are returned in array context.</p> </dd> 
<dt><b>raw_header()</b></dt> 
<dd>Retrieves the raw version of headers from a specific MIME part. The only parameter is the header name. Header names are case-insensitive. <p>For retrieval, if <b>raw_header()</b> is called in an array context, an array will be returned with each header entry in a different element. In a scalar context, the last specific header is returned.</p> <p>ie: If 'Subject' is specified as the header, and there are 2 Subject headers in a message, the last/bottom one in the message is returned in scalar context or both are returned in array context.</p> </dd> 
<dt><b>add_body_part()</b></dt> 
<dd>Adds a Node child object to the current node object.</dd> 
<dt><b>is_leaf()</b></dt> 
<dd>Returns true if the tree node in question is a leaf of the tree (ie: has no children of its own). Note: This function may return odd results unless the message has been mime parsed via <b>_do_parse()</b>!</dd> 
<dt><b>raw()</b></dt> 
<dd>Return a reference to the raw array. Treat this as READ ONLY.</dd> 
<dt><b>decode()</b></dt> 
<dd>If necessary, decode the part text as base64 or quoted-printable. The decoded text will be returned as a scalar string. An optional length parameter can be passed in which limits how much decoded data is returned. If the scalar isn't needed, call with &quot;0&quot; as a parameter.</dd> 
<dt><b>rendered()</b></dt> 
<dd><b>rendered()</b> takes the given text/* type MIME part, and attempts to render it into a text scalar. It will always render text/html, and will use a heuristic to determine if other text/* parts should be considered text/html. Two scalars are returned: the rendered type (either text/html or whatever the original type was), and the rendered text.</dd> 
<dt>set_rendered($text, $type)</dt> 
<dd>Set the rendered text and type for the given part. If type is not specified, and text is a defined value, a default of 'text/plain' is used. This can be used, for instance, to render non-text parts using plugins.</dd> 
<dt><b>visible_rendered()</b></dt> 
<dd>Render and return the visible text in this part.</dd> 
<dt><b>invisible_rendered()</b></dt> 
<dd>Render and return the invisible text in this part.</dd> 
<dt><b>content_summary()</b></dt> 
<dd>Returns an array of scalars describing the mime parts of the message. Note: This function requires that the message be parsed first!</dd> 
<dt><b>delete_header()</b></dt> 
<dd>Delete the specified header (decoded and raw) from the Node information.</dd> 
<dt><b>get_header()</b></dt> 
<dd>Retrieve a specific header. Will have a newline at the end and will be unfolded. The first parameter is the header name (case-insensitive), and the second parameter (optional) is whether or not to return the raw header. <p>If <b>get_header()</b> is called in an array context, an array will be returned with each header entry in a different element. In a scalar context, the last specific header is returned.</p> <p>ie: If 'Subject' is specified as the header, and there are 2 Subject headers in a message, the last/bottom one in the message is returned in scalar context or both are returned in array context.</p> <p>Btw, returning the last header field (not the first) happens to be consistent with DKIM signatures, which search for and cover multiple header fields bottom-up according to the 'h' tag. Let's keep it this way.</p> </dd> 
<dt><b>get_all_headers()</b></dt> 
<dd>Retrieve all headers. Each header will have a newline at the end and will be unfolded. The first parameter (optional) is whether or not to return the raw headers, and the second parameter (optional) is whether or not to include the mbox separator. <p>If <b>get_all_header()</b> is called in an array context, an array will be returned with each header entry in a different element. In a scalar context, the headers are returned in a single scalar.</p> </dd>
</dl>
