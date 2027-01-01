---
title: "Mail::SpamAssassin::Message(3)"
name: "mail-spamassassin-message"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-message/"
description: "Mail::SpamAssassin::Message – decode, render, and hold an RFC-2822 message"
---

<p>Mail::SpamAssassin::Message – decode, render, and hold an RFC-2822 message</p> <h2>DESCRIPTION</h2>
<p>This module encapsulates an email message and allows access to the various MIME message parts and message metadata.</p>
<p>The message structure, after initiating a <b>parse()</b> cycle, looks like this:</p>

<pre>  Message object, also top-level node in Message::Node tree
     |
     +---&gt; Message::Node for other parts in MIME structure
     |       |---&gt; [ more Message::Node parts ... ]
     |       [ others ... ]
     |
     +---&gt; Message::Metadata object to hold metadata
</pre> <h2>PUBLIC METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a Mail::SpamAssassin::Message object. Takes a hash reference as a parameter. The used hash key/value pairs are as follows: <p>&quot;message&quot; is either undef (which will use STDIN), a scalar - a string containing an entire message, a reference to such string, an array reference of the message with one line per array element, or either a file glob or an IO::File object which holds the entire contents of the message.</p> <p>Note: The message is expected to generally be in RFC 2822 format, optionally including an mbox message separator line (the &quot;From &quot; line) as the first line.</p> <p>&quot;parse_now&quot; specifies whether or not to create the MIME tree at object-creation time or later as necessary.</p> <p>The <i>parse_now</i> option, by default, is set to false (0). This allows SpamAssassin to not have to generate the tree of Mail::SpamAssassin::Message::Node objects and their related data if the tree is not going to be used. This is handy, for instance, when running &quot;spamassassin -d&quot;, which only needs the pristine header and body which is always handled when the object is created.</p> <p>&quot;subparse&quot; specifies how many MIME recursion levels should be parsed. Defaults to 20.</p> </dd> 
<dt><b>find_parts()</b></dt> 
<dd>Used to search the tree for specific MIME parts. See <i>Mail::SpamAssassin::Message::Node</i> for more details.</dd> 
<dt><b>get_pristine_header()</b></dt> 
<dd>Returns pristine headers of the message. If no specific header name is given as a parameter (case-insensitive), then all headers will be returned as a scalar, including the blank line at the end of the headers. <p>If called in an array context, an array will be returned with each specific header in a different element. In a scalar context, the last specific header is returned.</p> <p>ie: If 'Subject' is specified as the header, and there are 2 Subject headers in a message, the last/bottom one in the message is returned in scalar context or both are returned in array context.</p> <p>Btw, returning the last header field (not the first) happens to be consistent with DKIM signatures, which search for and cover multiple header fields bottom-up according to the 'h' tag. Let's keep it this way.</p> <p>Note: the returned header will include the ending newline and any embedded whitespace folding.</p> </dd> 
<dt><b>get_mbox_separator()</b></dt> 
<dd>Returns the mbox separator found in the message, or undef if there wasn't one.</dd> 
<dt><b>get_body()</b></dt> 
<dd>Returns an array of the pristine message body, one line per array element.</dd> 
<dt><b>get_pristine()</b></dt> 
<dd>Returns a scalar of the entire pristine message.</dd> 
<dt><b>get_pristine_body()</b></dt> 
<dd>Returns a scalar of the pristine message body.</dd> 
<dt><b>get_pristine_body_digest()</b></dt> 
<dd>Returns SHA1 hex digest of the pristine message body. CRLF line endings are normalized to LF before hashing.</dd> 
<dt><b>get_msgid()</b></dt> 
<dd>Returns Message-ID header for the message, with &lt;&gt; and surrounding whitespace removed. Returns undef, if nothing found between &lt;&gt;.</dd> 
<dt><b>generate_msgid()</b></dt> 
<dd>Generate a calculated &quot;Message-ID&quot; in <b>sha1hex@sa_generated</b> format, using To, Date headers and pristine body as source for hashing.</dd> 
<dt>extract_message_metadata($permsgstatus)</dt> 
<dd>Extracts message metadata from the email, it's called once per message</dd> 
<dt>$str = get_metadata($hdr)</dt> 
<dd>Returns an item from the metadata structure.</dd> 
<dt>put_metadata($hdr, $text)</dt> 
<dd>Inserts an item into the metadata structure.</dd> 
<dt>delete_metadata($hdr)</dt> 
<dd>Removes an item from the metadata structure.</dd> 
<dt>$str = <b>get_all_metadata()</b></dt> 
<dd>Returns all metadata as a string if in scalar context, otherwise as an array.</dd> 
<dt><b>finish_metadata()</b></dt> 
<dd>Destroys the metadata for this message. Once a message has been scanned fully, the metadata is no longer required. Destroying this will free up some memory.</dd> 
<dt><b>finish()</b></dt> 
<dd>Clean up an object so that it can be destroyed.</dd> 
<dt><b>receive_date()</b></dt> 
<dd>Return a time_t value with the received date of the current message, or current time if received time couldn't be determined.</dd>
</dl> <h2>PARSING METHODS, NON-PUBLIC</h2>
<p>These methods take a RFC2822-esque formatted message and create a tree with all of the MIME body parts included. Those parts will be decoded as necessary, and text/html parts will be rendered into a standard text format, suitable for use in SpamAssassin.</p>
<dl> 
<dt><b>parse_body()</b></dt> 
<dd><b>parse_body()</b> passes the body part that was passed in onto the correct part parser, either <b>_parse_multipart()</b> for multipart/* parts, or <b>_parse_normal()</b> for everything else. Multipart sections become the root of sub-trees, while everything else becomes a leaf in the tree. <p>For multipart messages, the first call to <b>parse_body()</b> doesn't create a new sub-tree and just uses the parent node to contain children. All other calls to <b>parse_body()</b> will cause a new sub-tree root to be created and children will exist underneath that root. (this is just so the tree doesn't have a root node which points at the actual root node ...)</p> </dd> 
<dt><b>_parse_multipart()</b></dt> 
<dd>Generate a root node, and for each child part call <b>parse_body()</b> to generate the tree.</dd> 
<dt><b>_parse_normal()</b></dt> 
<dd>Generate a leaf node and add it to the parent.</dd>
</dl>
