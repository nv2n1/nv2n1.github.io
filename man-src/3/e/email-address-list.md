---
title: "Email::Address::List(3)"
name: "email-address-list"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-address-list/"
description: "Email::Address::List – RFC close address list parsing"
---

<p>Email::Address::List – RFC close address list parsing</p> <h2>SYNOPSIS</h2>
<pre><code>    use Email::Address::List;
    my $header = &lt;&lt;'END';
    Foo Bar &lt;simple@example.com&gt;, (an obsolete comment),,,
     a group:
      a . weird . address @
      for-real .biz
     ; invalid thingy, &lt;
     more@example.com
     &gt;
    END
    my @list = Email::Address::List-&gt;parse($header);
    foreach my $e ( @list ) {
        if ($e-&gt;{'type'} eq 'mailbox') {
            print "an address: ", $e-&gt;{'value'}-&gt;format ,"\n";
        }
        else {
            print $e-&gt;{'type'}, "\n"
        }
    }
    # prints:
    # an address: "Foo Bar" &lt;simple@example.com&gt;
    # comment
    # group start
    # an address: a.weird.address@forreal.biz
    # group end
    # unknown
    # an address: more@example.com</code></pre><h2>DESCRIPTION</h2>
<p>Parser for From, To, Cc, Bcc, Reply-To, Sender and previous prefixed with Resent- (eg Resent-From) headers.</p> <h2>REASONING</h2>
<p>Email::Address is good at parsing addresses out of any text even mentioned headers and this module is derived work from Email::Address.</p>
<p>However, mentioned headers are structured and contain lists of addresses. Most of the time you want to parse such field from start to end keeping everything even if it's an invalid input.</p> <h2>METHODS</h2> <h3>parse</h3>
<p>A class method that takes a header value (w/o name and :) and a set of named options, for example:</p>

<pre>    my @list = Email::Address::List-&gt;parse( $line, option =&gt; 1 );
</pre>
<p>Returns list of hashes. Each hash at least has 'type' key that describes the entry. Types:</p>
<dl> 
<dt>mailbox</dt> 
<dd>A mailbox entry with Email::Address object under value key. <p>If mailbox has obsolete parts then 'obsolete' is true.</p> <p>If address (not display-name/phrase or comments, but local-part@domain) contains not ASCII chars then 'not_ascii' is set to true. According to RFC 5322 not ASCII chars are not allowed within mailbox. However, there are no big problems if those are used and actually RFC 6532 extends a few rules from 5322 with UTF8-non-ascii. Either use the feature or just skip such addresses with skip_not_ascii option.</p> <p>Whitespace and Unicode format characters (category &quot;\p{Cf}&quot;: ZERO WIDTH SPACE, ZWJ, ZWNJ, BOM, soft hyphen, bidi marks, etc.) are stripped from &quot;local-part&quot; and &quot;domain&quot;. Such characters are typically introduced by copy/paste; left in, they produce undeliverable mail. Stripping does not apply inside quoted local-parts (their contents are preserved literally), nor to the display-name or comments.</p> </dd> 
<dt>group start</dt> 
<dd>Some headers with mailboxes may contain groupped addresses. This element is returned for position where group starts. Under value key you find name of the group. <b>NOTE</b> that value is not post processed at the moment, so it may contain spaces, comments, quoted strings and other noise. Author willing to take patches and warns that this will be changed at some point without additional notifications, so if you need groups info then you better send a patch :) <p>Groups can not be nested, but one field may have multiple groups or mix of addresses that are in a group and not in any.</p> <p>See skip_groups option.</p> </dd> 
<dt>group end</dt> 
<dd>Returned when a group ends.</dd> 
<dt>comment</dt> 
<dd>Obsolete syntax allows one to use standalone comments between mailboxes that can not be addressed to any mailbox. In such situations a comment returned as an entry of this type. Comment itself is under value.</dd> 
<dt>unknown</dt> 
<dd>Returned if parser met something that shouldn't be there. Parser tries to recover by jumping over to next comma (or semicolon if inside group) that is out quoted string or comment, so &quot;foo, bar, baz&quot; string results in three unknown entries. Jumping over comments and quoted strings means that parser is very sensitive to unbalanced quotes and parens, but it's on purpose.</dd>
</dl>
<p>It can be controlled which elements are skipped, for example:</p>

<pre>    Email::Address::List-&gt;parse($line, skip_unknown =&gt; 1, ...);
</pre>
<dl> 
<dt>skip_comments</dt> 
<dd>Skips comments between mailboxes. Comments inside and next to a mailbox are not skipped, but returned as part of mailbox entry.</dd> 
<dt>skip_not_ascii</dt> 
<dd>Skips mailboxes where address part has not ASCII characters.</dd> 
<dt>skip_groups</dt> 
<dd>Skips group starts and end elements, however emails within groups are still returned.</dd> 
<dt>skip_unknown</dt> 
<dd>Skip anything that is not recognizable. It still tries to recover as described earlier.</dd>
</dl> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>BUGS</h2>
<p>All bugs should be reported via email to</p>

<pre>    L&lt;bug-Email-Address-List@rt.cpan.org|mailto:bug-Email-Address-List@rt.cpan.org&gt;
</pre>
<p>or via the web at</p>

<pre>    L&lt;rt.cpan.org|http://rt.cpan.org/Public/Dist/Display.html?Name=Email-Address-List&gt;.
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2012-2026 Best Practical Solutions, LLC.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
