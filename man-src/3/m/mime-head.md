---
title: "MIME::Head(3)"
name: "mime-head"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-head/"
description: "MIME::Head – MIME message header (a subclass of Mail::Header)"
---

<p>MIME::Head – MIME message header (a subclass of Mail::Header)</p> <h2>SYNOPSIS</h2>
<p>Before reading further, you should see MIME::Tools to make sure that you understand where this module fits into the grand scheme of things. Go on, do it now. I'll wait.</p><p>Ready? Ok...</p><h3>Construction</h3><pre><code>    ### Create a new, empty header, and populate it manually:
    $head = MIME::Head-&gt;new;
    $head-&gt;replace('content-type', 'text/plain; charset=US-ASCII');
    $head-&gt;replace('content-length', $len);
    ### Parse a new header from a filehandle:
    $head = MIME::Head-&gt;read(\*STDIN);
    ### Parse a new header from a file, or a readable pipe:
    $testhead = MIME::Head-&gt;from_file("/tmp/test.hdr");
    $a_b_head = MIME::Head-&gt;from_file("cat a.hdr b.hdr |");</code></pre><h3>Output</h3><pre><code>    ### Output to filehandle:
    $head-&gt;print(\*STDOUT);
    ### Output as string:
    print STDOUT $head-&gt;as_string;
    print STDOUT $head-&gt;stringify;</code></pre><h3>Getting field contents</h3><pre><code>    ### Is this a reply?
    $is_reply = 1 if ($head-&gt;get('Subject') =~ /^Re: /);
    ### Get receipt information:
    print "Last received from: ", $head-&gt;get('Received', 0);
    @all_received = $head-&gt;get('Received');
    ### Print the subject, or the empty string if none:
    print "Subject: ", $head-&gt;get('Subject',0);
    ### Too many hops?  Count 'em and see!
    if ($head-&gt;count('Received') &gt; 5) { ...
    ### Test whether a given field exists
    warn "missing subject!" if (! $head-&gt;count('subject'));</code></pre><h3>Setting field contents</h3><pre><code>    ### Declare this to be an HTML header:
    $head-&gt;replace('Content-type', 'text/html');</code></pre><h3>Manipulating field contents</h3><pre><code>    ### Get rid of internal newlines in fields:
    $head-&gt;unfold;
    ### Decode any Q- or B-encoded-text in fields (DEPRECATED):
    $head-&gt;decode;</code></pre><h3>Getting high-level MIME information</h3><pre><code>    ### Get/set a given MIME attribute:
    unless ($charset = $head-&gt;mime_attr('content-type.charset')) {
        $head-&gt;mime_attr("content-type.charset" =&gt; "US-ASCII");
    }
    ### The content type (e.g., "text/html"):
    $mime_type     = $head-&gt;mime_type;
    ### The content transfer encoding (e.g., "quoted-printable"):
    $mime_encoding = $head-&gt;mime_encoding;
    ### The recommended name when extracted:
    $file_name     = $head-&gt;recommended_filename;
    ### The boundary text, for multipart messages:
    $boundary      = $head-&gt;multipart_boundary;</code></pre><h2>DESCRIPTION</h2>
<p>A class for parsing in and manipulating RFC-822 message headers, with some methods geared towards standard (and not so standard) MIME fields as specified in the various <i>Multipurpose Internet Mail Extensions</i> RFCs (starting with RFC 2045)</p> <h2>PUBLIC INTERFACE</h2> <h3>Creation, input, and output</h3>
<dl> 
<dt>new [ARG],[OPTIONS]</dt> 
<dd><i>Class method, inherited.</i> Creates a new header object. Arguments are the same as those in the superclass.</dd> 
<dt>ambiguous_content</dt> 
<dd><i>Instance method.</i> <p>Returns true if this header has any the following properties:</p> </dd>
</dl> 
<p>More than one Content-Type, Content-ID, Content-Transfer-Encoding or Content-Disposition header.</p><p>A Content-Type or Content-Disposition header contains a repeated parameter.</p> <p>Messages with ambiguous content should be treated as a security risk. In particular, if MIME-tools is used in an email security tool, ambiguous messages should not be delivered to end-users.</p> <dl> 
<dt>from_file EXPR,OPTIONS</dt> 
<dd><i>Class or instance method</i>. For convenience, you can use this to parse a header object in from EXPR, which may actually be any expression that can be sent to <b>open()</b> so as to return a readable filehandle. The &quot;file&quot; will be opened, read, and then closed:  <pre>    ### Create a new header by parsing in a file:
    my $head = MIME::Head-&gt;from_file(&quot;/tmp/test.hdr&quot;);
    </pre> <p>Since this method can function as either a class constructor <i>or</i> an instance initializer, the above is exactly equivalent to:</p>  <pre>    ### Create a new header by parsing in a file:
    my $head = MIME::Head-&gt;new-&gt;from_file(&quot;/tmp/test.hdr&quot;);
    </pre> <p>On success, the object will be returned; on failure, the undefined value.</p> <p>The OPTIONS are the same as in <b>new()</b>, and are passed into <b>new()</b> if this is invoked as a class method.</p> <p><b>Note:</b> This is really just a convenience front-end onto read(), provided mostly for backwards-compatibility with MIME-parser 1.0.</p> </dd> 
<dt>read FILEHANDLE</dt> 
<dd><i>Instance (or class) method.</i> This initializes a header object by reading it in from a FILEHANDLE, until the terminating blank line is encountered. A syntax error or end-of-stream will also halt processing. <p>Supply this routine with a reference to a filehandle glob; e.g., &quot;\*STDIN&quot;:</p>  <pre>    ### Create a new header by parsing in STDIN:
    $head-&gt;read(\*STDIN);
    </pre> <p>On success, the self object will be returned; on failure, a false value.</p> <p><b>Note:</b> in the MIME world, it is perfectly legal for a header to be empty, consisting of nothing but the terminating blank line. Thus, we can't just use the formula that &quot;no tags equals error&quot;.</p> <p><b>Warning:</b> as of the time of this writing, Mail::Header::read did not flag either syntax errors or unexpected end-of-file conditions (an EOF before the terminating blank line). MIME::ParserBase takes this into account.</p> </dd>
</dl> <h3>Getting/setting fields</h3>
<p>The following are methods related to retrieving and modifying the header fields. Some are inherited from Mail::Header, but I've kept the documentation around for convenience.</p>
<dl> 
<dt>add TAG,TEXT,[INDEX]</dt> 
<dd><i>Instance method, inherited.</i> Add a new occurrence of the field named TAG, given by TEXT:  <pre>    ### Add the trace information:
    $head-&gt;add('Received',
               'from eryq.pr.mcs.net by gonzo.net with smtp');
    </pre> <p>Normally, the new occurrence will be <i>appended</i> to the existing occurrences. However, if the optional INDEX argument is 0, then the new occurrence will be <i>prepended</i>. If you want to be <i>explicit</i> about appending, specify an INDEX of -1.</p> <p><b>Warning</b>: this method always adds new occurrences; it doesn't overwrite any existing occurrences... so if you just want to <i>change</i> the value of a field (creating it if necessary), then you probably <b>don't</b> want to use this method: consider using replace() instead.</p> </dd> 
<dt>count TAG</dt> 
<dd><i>Instance method, inherited.</i> Returns the number of occurrences of a field; in a boolean context, this tells you whether a given field exists:  <pre>    ### Was a &quot;Subject:&quot; field given?
    $subject_was_given = $head-&gt;count('subject');
    </pre> <p>The TAG is treated in a case-insensitive manner. This method returns some false value if the field doesn't exist, and some true value if it does.</p> </dd> 
<dt>decode [FORCE]</dt> 
<dd><i>Instance method, DEPRECATED.</i> Go through all the header fields, looking for RFC 1522 / RFC 2047 style &quot;Q&quot; (quoted-printable, sort of) or &quot;B&quot; (base64) encoding, and decode them in-place. Fellow Americans, you probably don't know what the hell I'm talking about. Europeans, Russians, et al, you probably do. &quot;:-)&quot;. <p><b>This method has been deprecated.</b> See &quot;decode_headers&quot; in MIME::Parser for the full reasons. If you absolutely must use it and don't like the warning, then provide a FORCE:</p>  <pre>   &quot;I_NEED_TO_FIX_THIS&quot;
          Just shut up and do it.  Not recommended.
          Provided only for those who need to keep old scripts functioning.
   &quot;I_KNOW_WHAT_I_AM_DOING&quot;
          Just shut up and do it.  Not recommended.
          Provided for those who REALLY know what they are doing.
    </pre> <p><b>What this method does.</b> For an example, let's consider a valid email header you might get:</p>  <pre>    From: =?US-ASCII?Q?Keith_Moore?= &lt;moore@cs.utk.edu&gt;
    To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld@dkuug.dk&gt;
    CC: =?ISO-8859-1?Q?Andr=E9_?= Pirard &lt;PIRARD@vm1.ulg.ac.be&gt;
    Subject: =?ISO-8859-1?B?SWYgeW91IGNhbiByZWFkIHRoaXMgeW8=?=
     =?ISO-8859-2?B?dSB1bmRlcnN0YW5kIHRoZSBleGFtcGxlLg==?=
     =?US-ASCII?Q?.._cool!?=
    </pre> <p>That basically decodes to (sorry, I can only approximate the Latin characters with 7 bit sequences /o and 'e):</p>  <pre>    From: Keith Moore &lt;moore@cs.utk.edu&gt;
    To: Keld J/orn Simonsen &lt;keld@dkuug.dk&gt;
    CC: Andr'e  Pirard &lt;PIRARD@vm1.ulg.ac.be&gt;
    Subject: If you can read this you understand the example... cool!
    </pre> <p><b>Note:</b> currently, the decodings are done without regard to the character set: thus, the Q-encoding &quot;=F8&quot; is simply translated to the octet (hexadecimal &quot;F8&quot;), period. For piece-by-piece decoding of a given field, you want the array context of MIME::Words::decode_mimewords().</p> <p><b>Warning:</b> the CRLF+SPACE separator that splits up long encoded words into shorter sequences (see the Subject: example above) gets lost when the field is unfolded, and so decoding after unfolding causes a spurious space to be left in the field. <i>THEREFORE: if you're going to decode, do so BEFORE unfolding!</i></p> <p>This method returns the self object.</p> <p><i>Thanks to Kent Boortz for providing the idea, and the baseline</i> <i>RFC-1522-decoding code.</i></p> </dd> 
<dt>delete TAG,[INDEX]</dt> 
<dd><i>Instance method, inherited.</i> Delete all occurrences of the field named TAG.  <pre>    ### Remove some MIME information:
    $head-&gt;delete('MIME-Version');
    $head-&gt;delete('Content-type');
    </pre> </dd> 
<dt>get TAG,[INDEX]</dt> 
<dd><i>Instance method, inherited.</i> Get the contents of field TAG. <p>If a <b>numeric INDEX</b> is given, returns the occurrence at that index, or undef if not present:</p>  <pre>    ### Print the first and last 'Received:' entries (explicitly):
    print &quot;First, or most recent: &quot;, $head-&gt;get('received', 0);
    print &quot;Last, or least recent: &quot;, $head-&gt;get('received',-1);
    </pre> <p>If <b>no INDEX</b> is given, but invoked in a <b>scalar</b> context, then INDEX simply defaults to 0:</p>  <pre>    ### Get the first 'Received:' entry (implicitly):
    my $most_recent = $head-&gt;get('received');
    </pre> <p>If <b>no INDEX</b> is given, and invoked in an <b>array</b> context, then <i>all</i> occurrences of the field are returned:</p>  <pre>    ### Get all 'Received:' entries:
    my @all_received = $head-&gt;get('received');
    </pre> <p><b>NOTE</b>: The header(s) returned may end with a newline. If you don't want this, then <b>chomp</b> the return value.</p> </dd> 
<dt>get_all FIELD</dt> 
<dd><i>Instance method.</i> Returns the list of <i>all</i> occurrences of the field, or the empty list if the field is not present:  <pre>    ### How did it get here?
    @history = $head-&gt;get_all('Received');
    </pre> <p><b>Note:</b> I had originally experimented with having get() return all occurrences when invoked in an array context... but that causes a lot of accidents when you get careless and do stuff like this:</p>  <pre>    print &quot;\u$field: &quot;, $head-&gt;get($field);
    </pre> <p>It also made the intuitive behaviour unclear if the INDEX argument was given in an array context. So I opted for an explicit approach to asking for all occurrences.</p> </dd> 
<dt>print [OUTSTREAM]</dt> 
<dd><i>Instance method, override.</i> Print the header out to the given OUTSTREAM, or the currently-selected filehandle if none. The OUTSTREAM may be a filehandle, or any object that responds to a <b>print()</b> message. <p>The override actually lets you print to any object that responds to a <b>print()</b> method. This is vital for outputting MIME entities to scalars.</p> <p>Also, it defaults to the <i>currently-selected</i> filehandle if none is given (not STDOUT!), so <i>please</i> supply a filehandle to prevent confusion.</p> </dd> 
<dt>stringify</dt> 
<dd><i>Instance method.</i> Return the header as a string. You can also invoke it as &quot;as_string&quot;. <p>If you set the variable $MIME::Entity::BOUNDARY_DELIMITER to a string, that string will be used as line-end delimiter. If it is not set, the line ending will be a newline character (\n)</p> </dd> 
<dt>unfold [FIELD]</dt> 
<dd><i>Instance method, inherited.</i> Unfold (remove newlines in) the text of all occurrences of the given FIELD. If the FIELD is omitted, <i>all</i> fields are unfolded. Returns the &quot;self&quot; object.</dd>
</dl> <h3>MIME-specific methods</h3>
<p>All of the following methods extract information from the following fields:</p>

<pre>    Content-type
    Content-transfer-encoding
    Content-disposition
</pre>
<p>Be aware that they do not just return the raw contents of those fields, and in some cases they will fill in sensible (I hope) default values. Use get() or mime_attr() if you need to grab and process the raw field text.</p>
<p><b>Note:</b> some of these methods are provided both as a convenience and for backwards-compatibility only, while others (like <b>recommended_filename()</b>) <i>really do have to be in MIME::Head to work</i> <i>properly,</i> since they look for their value in more than one field. However, if you know that a value is restricted to a single field, you should really use the Mail::Field interface to get it.</p>
<dl> 
<dt>mime_attr ATTR,[VALUE]</dt> 
<dd>A quick-and-easy interface to set/get the attributes in structured MIME fields:  <pre>    $head-&gt;mime_attr(&quot;content-type&quot;         =&gt; &quot;text/html&quot;);
    $head-&gt;mime_attr(&quot;content-type.charset&quot; =&gt; &quot;US-ASCII&quot;);
    $head-&gt;mime_attr(&quot;content-type.name&quot;    =&gt; &quot;homepage.html&quot;);
    </pre> <p>This would cause the final output to look something like this:</p>  <pre>    Content-type: text/html; charset=US-ASCII; name=&quot;homepage.html&quot;
    </pre> <p>Note that the special empty sub-field tag indicates the anonymous first sub-field.</p> <p><b>Giving VALUE as undefined</b> will cause the contents of the named subfield to be deleted:</p>  <pre>    $head-&gt;mime_attr(&quot;content-type.charset&quot; =&gt; undef);
    </pre> <p><b>Supplying no VALUE argument</b> just returns the attribute's value, or undefined if it isn't there:</p>  <pre>    $type = $head-&gt;mime_attr(&quot;content-type&quot;);      ### text/html
    $name = $head-&gt;mime_attr(&quot;content-type.name&quot;); ### homepage.html
    </pre> <p>In all cases, the new/current value is returned.</p> <p>The special sub-field tag @duplicate_parameters (which can never be a real tag) returns an arrayref of tags that were duplicated in the header, or &quot;undef&quot; if no such tags were found. For example, given the header:</p>  <pre>    Content-Type: multipart/mixed; boundary=&quot;foo&quot;; boundary=&quot;bar&quot;
    </pre> <p>Then:</p>  <pre>    $head-&gt;mime_attr('content-type.@duplicate_parameters')
    </pre> <p>would return:</p>  <pre>    [ 'boundary' ]
    </pre> <p>Similarly he special sub-field tag @empty_parameters (which can never be a real tag) returns an arrayref of tags that had an empty parameter value in the header, or &quot;undef&quot; if no such tags were found. For example, given the header:</p>  <pre>    Content-Type: multipart/mixed; boundary=;
    </pre> <p>Then:</p>  <pre>    $head-&gt;mime_attr('content-type.@emtpy_parameters')
    </pre> <p>would return:</p>  <pre>    [ 'boundary' ]
    </pre> <p>A duplicate or empty &quot;boundary&quot; tag should be treated as a security risk, as should duplicate Content-Type headers in a message. Since such messages cannot be parsed unambiguously, we strongly recommend that they never be delivered to end-users.</p> <p>Note also that a parameter explicitly set to blank via something like:</p>  <pre>    Content-Type: application/octet-stream; boundary=&quot;&quot;
    </pre> <p><i>will</i> populate @empty_parameters</p> </dd> 
<dt>mime_encoding</dt> 
<dd><i>Instance method.</i> Try <i>real hard</i> to determine the content transfer encoding (e.g., &quot;base64&quot;, &quot;binary&quot;), which is returned in all-lowercase. <p>If no encoding could be found, the default of &quot;7bit&quot; is returned I quote from RFC 2045 section 6.1:</p>  <pre>    This is the default value -- that is, &quot;Content-Transfer-Encoding: 7BIT&quot;
    is assumed if the Content-Transfer-Encoding header field is not present.
    </pre> <p>I do one other form of fixup: &quot;7_bit&quot;, &quot;7-bit&quot;, and &quot;7 bit&quot; are corrected to &quot;7bit&quot;; likewise for &quot;8bit&quot;.</p> </dd> 
<dt>mime_type [DEFAULT]</dt> 
<dd><i>Instance method.</i> Try &quot;real hard&quot; to determine the content type (e.g., &quot;text/plain&quot;, &quot;image/gif&quot;, &quot;x-weird-type&quot;, which is returned in all-lowercase. &quot;Real hard&quot; means that if no content type could be found, the default (usually &quot;text/plain&quot;) is returned. From RFC 2045 section 5.2:  <pre>   Default RFC 822 messages without a MIME Content-Type header are
   taken by this protocol to be plain text in the US-ASCII character
   set, which can be explicitly specified as:
      Content-type: text/plain; charset=us-ascii
   This default is assumed if no Content-Type header field is specified.
    </pre> <p>Unless this is a part of a &quot;multipart/digest&quot;, in which case &quot;message/rfc822&quot; is the default. Note that you can also <i>set</i> the default, but you shouldn't: normally only the MIME parser uses this feature.</p> </dd> 
<dt>multipart_boundary</dt> 
<dd><i>Instance method.</i> If this is a header for a multipart message, return the &quot;encapsulation boundary&quot; used to separate the parts. The boundary is returned exactly as given in the &quot;Content-type:&quot; field; that is, the leading double-hyphen (&quot;--&quot;) is <i>not</i> prepended. <p>Well, <i>almost</i> exactly... this passage from RFC 2046 dictates that we remove any trailing spaces:</p>  <pre>   If a boundary appears to end with white space, the white space
   must be presumed to have been added by a gateway, and must be deleted.
    </pre> <p>Returns undef (<b>not</b> the empty string) if either the message is not multipart or if there is no specified boundary.</p> </dd> 
<dt>recommended_filename</dt> 
<dd><i>Instance method.</i> Return the recommended external filename. This is used when extracting the data from the MIME stream. The filename is always returned as a string in Perl's internal format (the UTF8 flag may be on!) <p>Returns undef if no filename could be suggested.</p> </dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>Why have separate objects for the entity, head, and body?</dt> 
<dd>See the documentation for the MIME-tools distribution for the rationale behind this decision.</dd> 
<dt>Why assume that MIME headers are email headers?</dt> 
<dd>I quote from Achim Bohnet, who gave feedback on v.1.9 (I think he's using the word &quot;header&quot; where I would use &quot;field&quot;; e.g., to refer to &quot;Subject:&quot;, &quot;Content-type:&quot;, etc.):  <pre>    There is also IMHO no requirement [for] MIME::Heads to look
    like [email] headers; so to speak, the MIME::Head [simply stores]
    the attributes of a complex object, e.g.:
        new MIME::Head type =&gt; &quot;text/plain&quot;,
                       charset =&gt; ...,
                       disposition =&gt; ..., ... ;
    </pre> <p>I agree in principle, but (alas and dammit) RFC 2045 says otherwise. RFC 2045 [MIME] headers are a syntactic subset of RFC-822 [email] headers.</p> <p>In my mind's eye, I see an abstract class, call it MIME::Attrs, which does what Achim suggests... so you could say:</p>  <pre>     my $attrs = new MIME::Attrs type =&gt; &quot;text/plain&quot;,
                                 charset =&gt; ...,
                                 disposition =&gt; ..., ... ;
    </pre> <p>We could even make it a superclass of MIME::Head: that way, MIME::Head would have to implement its interface, <i>and</i> allow itself to be initialized from a MIME::Attrs object.</p> <p>However, when you read RFC 2045, you begin to see how much MIME information is organized by its presence in particular fields. I imagine that we'd begin to mirror the structure of RFC 2045 fields and subfields to such a degree that this might not give us a tremendous gain over just having MIME::Head.</p> </dd> 
<dt>Why all this &quot;occurrence&quot; and &quot;index&quot; jazz? Isn't every field unique?</dt> 
<dd>Aaaaaaaaaahh....no. <p>Looking at a typical mail message header, it is sooooooo tempting to just store the fields as a hash of strings, one string per hash entry. Unfortunately, there's the little matter of the &quot;Received:&quot; field, which (unlike &quot;From:&quot;, &quot;To:&quot;, etc.) will often have multiple occurrences; e.g.:</p>  <pre>    Received: from gsfc.nasa.gov by eryq.pr.mcs.net  with smtp
        (Linux Smail3.1.28.1 #5) id m0tStZ7-0007X4C;
         Thu, 21 Dec 95 16:34 CST
    Received: from rhine.gsfc.nasa.gov by gsfc.nasa.gov
         (5.65/Ultrix3.0-C) id AA13596;
         Thu, 21 Dec 95 17:20:38 -0500
    Received: (from eryq@localhost) by rhine.gsfc.nasa.gov
         (8.6.12/8.6.12) id RAA28069;
         Thu, 21 Dec 1995 17:27:54 -0500
    Date: Thu, 21 Dec 1995 17:27:54 -0500
    From: Eryq &lt;eryq@rhine.gsfc.nasa.gov&gt;
    Message-Id: &lt;199512212227.RAA28069@rhine.gsfc.nasa.gov&gt;
    To: eryq@eryq.pr.mcs.net
    Subject: Stuff and things
    </pre> <p>The &quot;Received:&quot; field is used for tracing message routes, and although it's not generally used for anything other than human debugging, I didn't want to inconvenience anyone who actually wanted to get at that information.</p> <p>I also didn't want to make this a special case; after all, who knows what other fields could have multiple occurrences in the future? So, clearly, multiple entries had to somehow be stored multiple times... and the different occurrences had to be retrievable.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::Header, Mail::Field, MIME::Words, MIME::Tools</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>). Dianne Skoll (dianne@skoll.ca)</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The more-comprehensive filename extraction is courtesy of Lee E. Brotzman, Advanced Data Solutions.</p>
