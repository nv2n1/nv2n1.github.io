---
title: "Net::IMAP::Client::MsgSummary(3)"
name: "net-imap-client-msgsummary"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-imap-client-msgsummary/"
description: "Net::IMAP::Client::MsgSummary – parse message (+ subparts) summary info"
---

<p>Net::IMAP::Client::MsgSummary – parse message (+ subparts) summary info</p> <h2>SYNOPSIS</h2>
<p>This object is created internally in Net::IMAP::Client-&gt;get_summaries. You shouldn't need to instantiate it directly. You can skip the SYNOPSIS, these notes are intended for developers.</p><pre><code>    my $imap = Net::IMAP::Client-&gt;new( ... )
    $imap-&gt;select('INBOX');
    # retrieve FETCH lines
    my ($ok, $lines) = $imap-&gt;_tell_imap(FETCH =&gt; "$msg_id FULL");
    die 'FETCH failed: ' . $imap-&gt;last_error
      unless $ok;
    # build parsed tokens
    my @tokens = map { Net::IMAP::Client::_parse_tokens($_) } @$lines;
    # they look like this:
    [ '*', 'MSGID', 'FETCH',
      [ 'FLAGS', [ '\\Seen', '\\Answered' ],
        'INTERNALDATE', '13-Aug-2008 14:43:50 +0300',
        'RFC822.SIZE', '867',
        'ENVELOPE', [
           ...
        ]
      ...
    ]</code></pre><p>Basically it's the IMAP response parsed into a Perl structure (array of tokens). FIXME: this stuff should be documented in Net::IMAP::Client.</p><pre><code>    # make summaries
    my @summaries = map {
        my $tokens = $_-&gt;[3];
        my %hash = @$tokens;
        Net::IMAP::Client::MsgSummary-&gt;new(\%hash);
    } @tokens;
    my $summary = shift @summaries;
    print $summary-&gt;subject;
    print $summary-&gt;from-&gt;[0];</code></pre><h2>DESCRIPTION</h2>
<p>This object can represent a message or a message part. For example, for a message containing attachments you will be able to call <b>parts()</b> in order to fetch parsed Net::IMAP::Client::MsgSummary objects for each part. Each part in turn may contain other subparts! For example, if a part is of type &quot;message/rfc822&quot; then its &quot;parts&quot; method will return it's subparts, if any.</p>
<p>There's a distinction between a message and a message part, although we use the same object to represent both. A message will have additional information, fetched from its ENVELOPE (i.e. &quot;subject&quot;, &quot;from&quot;, &quot;to&quot;, &quot;date&quot;, etc.). For a part only, this information will be missing.</p>
<p>If all this sounds confusing, you might want to use Data::Dumper to inspect the structure of a complex message. See also the documentation of Net::IMAP::Client's get_summaries method for an example.</p> <h2>API REFERENCE</h2>
<p>It contains only accessors that return data as retrieved by the FETCH command. Parts that may be MIME-word encoded are automatically undecoded.</p> <h3>&quot;new&quot; # constructor</h3>
<p>Parses/creates a new object from the given FETCH data.</p>
<dl> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the base MIME type (i.e. 'text')</dd> 
<dt>&quot;subtype&quot;</dt> 
<dd>Returns the subtype (i.e. 'plain')</dd> 
<dt>&quot;parameters&quot;</dt> 
<dd>Returns any parameters passed in BODY(STRUCTURE). You shouldn't need this.</dd> 
<dt>&quot;cid&quot;</dt> 
<dd>Returns the part's unique identifier (CID).</dd> 
<dt>&quot;description&quot;</dt> 
<dd>Returns the part's description (usually <i>undef</i>).</dd> 
<dt>&quot;transfer_encoding&quot;</dt> 
<dd>Returns the part's content transfer encoding. You'll need this in order to decode binary parts.</dd> 
<dt>&quot;encoded_size&quot;</dt> 
<dd>Returns the size of the encoded part. This is actually the size in octets that will be downloaded from the IMAP server if you fetch this part only.</dd> 
<dt>&quot;content_type&quot;</dt> 
<dd>Shortcut for &quot;$self-&quot;type . '/' .$self-&gt;subtype&gt;.</dd> 
<dt>&quot;charset&quot;</dt> 
<dd>Returns the charset declaration for this part.</dd> 
<dt>&quot;name&quot;</dt> 
<dd>Returns the name of this part, if found in FETCH response.</dd> 
<dt>&quot;filename&quot;</dt> 
<dd>Returns the file name of this part, if found in FETCH response. If there's no filename it will try &quot;name&quot;.</dd> 
<dt>&quot;multipart&quot;</dt> 
<dd>Returns the multipart type (i.e. 'mixed', 'alternative')</dd> 
<dt>&quot;parts&quot;</dt> 
<dd>Returns the subparts of this part.</dd> 
<dt>&quot;part_id&quot;</dt> 
<dd>Returns the &quot;id&quot; (path) of this part starting from the toplevel message, i.e. &quot;2.1&quot; (meaning that this is the first subpart of the second subpart of the toplevel message).</dd> 
<dt>&quot;md5&quot;</dt> 
<dd>Returns a MD5 of this part or <i>undef</i> if not present.</dd> 
<dt>&quot;disposition&quot;</dt> 
<dd>Returns the disposition of this part (<i>undef</i> if not present). It's a hash actually that looks like this:  <pre>  { inline =&gt; { filename =&gt; 'foobar.png' } }
    </pre> </dd> 
<dt>&quot;language&quot;</dt> 
<dd>Returns the language of this part or <i>undef</i> if not present.</dd> 
<dt>&quot;rfc822_size&quot;</dt> 
<dd>Returns the size of the full message body.</dd> 
<dt>&quot;internaldate&quot;</dt> 
<dd>Returns the INTERNALDATE of this message.</dd> 
<dt>&quot;flags&quot;</dt> 
<dd>Returns the flags of this message.</dd> 
<dt>&quot;uid&quot;</dt> 
<dd>Returns the UID of this message.</dd> 
<dt>&quot;seq_id&quot;</dt> 
<dd>Returns the sequence number of this message, if it has been retrieved!</dd> 
<dt>&quot;date&quot;</dt> 
<dd>Returns the date of this message (from the Date header).</dd> 
<dt>&quot;subject&quot;</dt> 
<dd>Returns the subject of this message.</dd> 
<dt>&quot;from&quot;, &quot;sender&quot;, &quot;reply_to&quot;, &quot;to&quot;, &quot;cc&quot;, &quot;bcc&quot;</dt> 
<dd>Returns an array of Net::IMAP::Client::MsgAddress objects containing the respective addresses. Note that sometimes this array can be empty!</dd> 
<dt>&quot;in_reply_to&quot;</dt> 
<dd>Returns the ID of the &quot;parent&quot; message (to which this one has been replied). This is NOT the &quot;UID&quot; of the message!</dd> 
<dt>&quot;message_id&quot;</dt> 
<dd>Returns the ID of this message (from the Message-ID header).</dd> 
<dt>&quot;get_subpart&quot; ($path)</dt> 
<dd>Returns the subpart of this message identified by $path, which is in form '1.2' etc. Returns undef if no such path was found. <p>Here's a possible message structure:</p>  <pre> - Container (multipart/mixed) has no path ID; it's the toplevel
   message.  It contains the following subparts:
   1 multipart/related
     1.1 text/html
     1.2 image/png (embedded in HTML)
   2 message/rfc822 (decoded type is actually multipart/related)
     2.1 text/html
     2.2 image/png (also embedded)
    </pre> <p>&quot;get_subpart&quot; called on the container will return the respective Net::IMAP::Client::MsgSummary part, i.e. get_subpart('2.1') will return the text/html part of the attached message.</p> </dd> 
<dt>&quot;has_attachments&quot;</dt> 
<dd>Tries to determine if this message has attachments. For now this checks if the multipart type is 'mixed', which isn't really accurate.</dd> 
<dt>&quot;is_message&quot;</dt> 
<dd>Returns true if this object represents a message (i.e. has content_type eq 'message/rfc822'). Note that it won't return true for the toplevel part, but you <b>know</b> that that part represents a message. ;-)</dd> 
<dt>&quot;message&quot;</dt> 
<dd>Returns the attached rfc822 message</dd> 
<dt>&quot;headers&quot;</dt> 
<dd>Returns (unparsed, as plain text) additional message headers if they were fetched by get_summaries. You can use MIME::Head to parse them.</dd>
</dl> <h2>TODO</h2>
<p>Fix &quot;has_attachments&quot;</p> <h2>SEE ALSO</h2>
<p>Net::IMAP::Client, Net::IMAP::Client::MsgAddress</p> <h2>AUTHOR</h2>
<p>Mihai Bazon, &lt;mihai.bazon@gmail.com&gt; <br/> http://www.dynarchlib.com/ <br/> http://www.bazon.net/mishoo/</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Mihai Bazon 2008. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
