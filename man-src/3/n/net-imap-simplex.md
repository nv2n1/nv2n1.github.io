---
title: "Net::IMAP::SimpleX(3)"
name: "net-imap-simplex"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-imap-simplex/"
description: "Net::IMAP::SimpleX – Addons for Net::IMAP::Simple"
---

<p>Net::IMAP::SimpleX – Addons for Net::IMAP::Simple</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use Net::IMAP::SimpleX;</code></pre><p>Net::IMAP::SimpleX uses Net::IMAP::Simple as a base so the object creation is the same as it is for the ancestor:</p><pre><code>    my $imap = Net::IMAP::SimpleX-&gt;new('imap.example.com') ||
       die "Unable to connect to IMAP: $Net::IMAP::Simple::errstr\n";
    $imap-&gt;select("INBOX");</code></pre><p>Net::IMAP::SimpleX is a collection of handy methods that are not simple, require Parse::RecDescent, or are experimental.</p><h2>DESCRIPTION</h2>
<p>This module adds some useful, yet not so simple, extensions on top of Net::IMAP::Simple.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>For details on the invocation, read Net::IMAP::Simple.</dd> 
<dt>body_summary</dt> 
<dd>Typical invocations will take this overall shape.  <pre>    # get an object representation of the message body
    my $summary = $imap-&gt;body_summary($message_number);
    # multipart message
    if ($summary-&gt;has_parts) {
        for my $subpart ($summary-&gt;parts) {
            if ($subpart-&gt;has_parts) { ... }
            # examine the message part
            my @attr = map { $subpart-&gt;$_ } qw/content_type encoding encoded_size/;
            # fetch the raw message part
            my $subpart_body = $imap-&gt;get($message_number, $subpart-&gt;part_number);
        }
    } else {
        my $body = $summary-&gt;body;
        my @attr = map { $body-&gt;$_ } qw/content_type encoding encoded_size/
    }
    </pre> <p>This method returns a simple object that contains a representation of the body of a message. The object is built by a Parse::RecDescent parser using the output of an IMAP <i>fetch body</i> command. The parser uses the formal syntax as defined by RFC3501 &lt;http://tools.ietf.org/html/rfc3501#section-9&gt;.</p>  <pre>    my $body = $summary-&gt;body;
    my @attr = map { $body-&gt;$_ } qw/
        content_description
        encoded_size
        charset
        content_type
        part_number
        format
        id
        encoding
    /;
    </pre> <p>For multipart messages, the object contains sub-objects for each message part, accessible via the <b>parts()</b> method and inspected via the <b>has_parts()</b> method. The type method describes the type of multipart (such as mixed or alternative). The parts method returns a list of sub parts, which themselves may have subparts, and so on.</p> <p>An example of a multipart, alternative message with a text body and an html version of the body would looke something like:</p>  <pre>    if ($summary-&gt;has_parts) {
        if ($summary-&gt;type eq 'alternative') {
            my ($html) = grep { $_-&gt;content_type eq 'text/html' } $summary-&gt;parts;
        }
    }
    </pre> <p>A really complex, multipart message could look something like this:</p>  <pre>    if ($summary-&gt;has_parts &amp;&amp; $summary-&gt;type eq 'mixed') {
        for my $part ($summary-&gt;parts) {
            if ($part-&gt;has_parts &amp;&amp; $part-&gt;type eq 'mixed') { ... }
            ...
        }
    }
    </pre> </dd> 
<dt>fetch</dt> 
<dd>The fetch command returns the various parts of messages that users request. It is fairly complicated (following RFC3501 using a grammar/parser), but there are some basic patterns that it follows.  <pre>    my $res  =$imap-&gt;fetch('30:32' =&gt; 'UID BODY.PEEK[HEADER.FIELDS (DATE)] FLAGS')
    # $res = {
    #   30 =&gt; {
    #           &quot;BODY[HEADER.FIELDS (DATE)]&quot; =&gt; &quot;Date: Sun, 18 Jul 2010 20:54:48 -0400\r\n\r\n&quot;,
    #           &quot;FLAGS&quot; =&gt; [&quot;\\Flagged&quot;, &quot;\\Seen&quot;],
    #           &quot;UID&quot; =&gt; 58890,
    #         },
    #   31 =&gt; {
    #           &quot;BODY[HEADER.FIELDS (DATE)]&quot; =&gt; &quot;Date: Wed, 21 Jul 2010 09:09:04 -0400\r\n\r\n&quot;,
    #           &quot;FLAGS&quot; =&gt; [&quot;\\Seen&quot;],
    #           &quot;UID&quot; =&gt; 58891,
    #         },
    #   32 =&gt; {
    #           &quot;BODY[HEADER.FIELDS (DATE)]&quot; =&gt; &quot;Date: Sat, 24 Jul 2010 05:12:06 -0700\r\n\r\n&quot;,
    #           &quot;FLAGS&quot; =&gt; [&quot;\\Seen&quot;],
    #           &quot;UID&quot; =&gt; 58892,
    #         },
    # }
    </pre> <p>So-called &quot;parenthized&quot; lists will be returned as an array (see &quot;FLAGS&quot;) but nearly everything else will come back as strings. This includes parenthized queries. Take &quot;BODY.PEAK[HEADER.FIELDS (DATE FROM SUBJECT)]&quot;), for example. The result would come back as the RFC822 header lines (as the above &quot;Date: Sun, ...&quot; has done).</p> <p>For more information about the different types of queries, see RFC3501. There's a surprising number of things that can be queried.</p> </dd> 
<dt>uidfetch</dt> 
<dd>This is roughly the same thing as the fetch() method above, but the query runs on UIDs instead of sequence numbers. The keys of the $res are still the sequence numbers though.  <pre>    my $res  =$imap-&gt;fetch('58890' =&gt; 'UID BODY.PEEK[HEADER.FIELDS (DATE)] FLAGS')
    # $res = {
    #   30 =&gt; {
    #           &quot;BODY[HEADER.FIELDS (DATE)]&quot; =&gt; &quot;Date: Sun, 18 Jul 2010 20:54:48 -0400\r\n\r\n&quot;,
    #           &quot;FLAGS&quot; =&gt; [&quot;\\Flagged&quot;, &quot;\\Seen&quot;],
    #           &quot;UID&quot; =&gt; 58890,
    #         },
    #   ...
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>INITIAL AUTHOR</dt> 
<dd>Jason Woodward &quot;&lt;woodwardj@jaos.org&gt;&quot;</dd> 
<dt>ADDITIONAL CONTRIBUTIONS</dt> 
<dd>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot; [<b><i>fetch()</i></b><i></i>]</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010 Jason Woodward</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>LICENSE</h2>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>BUGS</h2>
<p>&lt;https://rt.cpan.org/Dist/Display.html?Queue=Net-IMAP-Simple&gt;</p> <h2>SEE ALSO</h2>
<p>perl, Net::IMAP::Simple, Parse::RecDescent</p>
