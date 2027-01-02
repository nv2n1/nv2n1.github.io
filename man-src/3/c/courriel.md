---
title: "Courriel(3)"
name: "courriel"
section: "3"
letter: "c"
url: "/docs/linux/man/3-courriel/"
description: "Courriel – High level email parsing and manipulation"
---

<p>Courriel – High level email parsing and manipulation</p> <h2>VERSION</h2>
<p>version 0.49</p> <h2>SYNOPSIS</h2>
<pre><code>    my $email = Courriel-&gt;parse( text =&gt; $raw_email );
    print $email-&gt;subject;
    print $_-&gt;address for $email-&gt;participants;
    print $email-&gt;datetime-&gt;year;
    if ( my $part = $email-&gt;plain_body_part ) {
        print $part-&gt;content;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class exists to provide a high level API for working with emails, particular for processing incoming email. It is primarily a wrapper around the other classes in the Courriel distro, especially Courriel::Headers, Courriel::Part::Single, and Courriel::Part::Multipart. If you need lower level information about an email, it should be available from one of these classes.</p> <h2>API</h2>
<p>This class provides the following methods:</p> <h3>Courriel-&gt;parse( text =&gt; $raw_email, is_character =&gt; 0|1 )</h3>
<p>This parses the given text and returns a new Courriel object. The text can be provided as a string or a reference to a string.</p>
<p>If you pass a reference, then the scalar underlying the reference <i>will</i> be modified, so don't pass in something you don't want modified.</p>
<p>By default, Courriel expects that content passed in text is binary data. This means that it has not been decoded into utf-8 with &quot;Encode::decode()&quot; or by using a &quot;:encoding(UTF-8)&quot; IO layer.</p>
<p>In practice, this doesn't matter for most emails, since they either contain only ASCII data or they actually do contain binary (non-character) data. However, if an email is using the 8bit Content-Transfer-Encoding, then this does matter.</p>
<p>If the email has already been decoded, you must set &quot;is_character&quot; to a true value.</p>
<p>It's safest to simply pass binary data to Courriel and let it handle decoding internally.</p> <h3>$email-&gt;<b>parts()</b></h3>
<p>Returns an array (not a reference) of the parts this email contains.</p> <h3>$email-&gt;<b>part_count()</b></h3>
<p>Returns the number of parts this email contains.</p> <h3>$email-&gt;<b>is_multipart()</b></h3>
<p>Returns true if the top-level part is a multipart part, false otherwise.</p> <h3>$email-&gt;<b>top_level_part()</b></h3>
<p>Returns the actual top level part for the object. You're probably better off just calling &quot;$email-&gt;parts()&quot; most of the time, since when the email is multipart, the top level part is just a container.</p> <h3>$email-&gt;<b>subject()</b></h3>
<p>Returns the email's Subject header value, or &quot;undef&quot; if it doesn't have one.</p> <h3>$email-&gt;<b>datetime()</b></h3>
<p>Returns a DateTime object for the email. The DateTime object is always in the &quot;UTC&quot; time zone.</p>
<p>This uses the Date header by default one. Otherwise it looks at the date in each Received header, and then it looks for a Resent-Date header. If none of these exists, it just returns &quot;DateTime-&gt;now()&quot;.</p> <h3>$email-&gt;<b>from()</b></h3>
<p>This returns a single Email::Address::XS object based on the From header of the email. If the email has no From header or if the From header is broken, it returns &quot;undef&quot;.</p> <h3>$email-&gt;<b>participants()</b></h3>
<p>This returns a list of Email::Address::XS objects, one for each unique participant in the email. This includes any address in the From, To, or CC headers.</p>
<p>Just like with the From header, broken addresses will not be included.</p> <h3>$email-&gt;<b>recipients()</b></h3>
<p>This returns a list of Email::Address::XS objects, one for each unique recipient in the email. This includes any address in the To or CC headers.</p>
<p>Just like with the From header, broken addresses will not be included.</p> <h3>$email-&gt;<b>to()</b></h3>
<p>This returns a list of Email::Address::XS objects, one for each unique address in the To header.</p>
<p>Just like with the From header, broken addresses will not be included.</p> <h3>$email-&gt;<b>cc()</b></h3>
<p>This returns a list of Email::Address::XS objects, one for each unique address in the CC header.</p>
<p>Just like with the From header, broken addresses will not be included.</p> <h3>$email-&gt;<b>plain_body_part()</b></h3>
<p>This returns the first Courriel::Part::Single object in the email with a mime type of &quot;text/plain&quot; and an inline disposition, if one exists.</p> <h3>$email-&gt;<b>html_body_part()</b></h3>
<p>This returns the first Courriel::Part::Single object in the email with a mime type of &quot;text/html&quot; and an inline disposition, if one exists.</p> <h3>$email-&gt;<b>clone_without_attachments()</b></h3>
<p>Returns a new Courriel object that only contains inline parts from the original email, effectively removing all attachments.</p> <h3>$email-&gt;first_part_matching( sub { ... } )</h3>
<p>Given a subroutine reference, this method calls that subroutine for each part in the email, in a depth-first search.</p>
<p>The subroutine receives the part as its only argument. If it returns true, this method returns that part.</p> <h3>$email-&gt;all_parts_matching( sub { ... } )</h3>
<p>Given a subroutine reference, this method calls that subroutine for each part in the email, in a depth-first search.</p>
<p>The subroutine receives the part as its only argument. If it returns true, this method includes that part.</p>
<p>This method returns all of the parts that match the subroutine.</p> <h3>$email-&gt;<b>content_type()</b></h3>
<p>Returns the Courriel::Header::ContentType object associated with the email.</p> <h3>$email-&gt;<b>headers()</b></h3>
<p>Returns the Courriel::Headers object for this email.</p> <h3>$email-&gt;stream_to( output =&gt; $output )</h3>
<p>This method will send the stringified email to the specified output. The output can be a subroutine reference, a filehandle, or an object with a &quot;print()&quot; method. The output may be sent as a single string, as a list of strings, or via multiple calls to the output.</p>
<p>For large emails, streaming can be much more memory efficient than generating a single string in memory.</p> <h3>$email-&gt;<b>as_string()</b></h3>
<p>Returns the email as a string, along with its headers. Lines will be terminated with &quot;\r\n&quot;.</p> <h2>ROBUSTNESS PRINCIPLE</h2>
<p>Courriel aims to respect the common Internet robustness principle (aka Postel's law). Courriel is conservative in the output it generates, and liberal in what it accepts.</p>
<p>When parsing, the goal is to never die and always return as much information as possible. Any input that causes the &quot;Courriel-&gt;parse()&quot; to die means there's a bug in the parser. Please report these bugs.</p>
<p>Conversely, Courriel aims to respect all relevant RFCs in its output, except when it preserves the original data in a parsed email. If you're using Courriel::Builder to create emails from scratch, any output that isn't RFC-compliant is a bug.</p> <h2>FUTURE PLANS</h2>
<p>This release is still rough, and I have some plans for additional features:</p> <h3>More methods for walking all parts</h3>
<p>Some more methods for walking/collecting multiple parts would be useful.</p> <h3>More?</h3>
<p>Stay tuned for details.</p> <h2>WHY DID I WRITE THIS MODULE?</h2>
<p>There a lot of email modules/distros on CPAN. Why didn't I use/fix one of them?</p>
<ul> <li>Mail::Box <p>This one probably does everything this module does and more, but it's really, really big and complicated, forcing the end user to make a lot of choices just to get started. If you need it, it's great, but I generally find it to be too much module for me.</p> </li> <li>Email::Simple and Email::MIME <p>These are surprisingly <b>not</b> simple. They suffer from a problematic API (too high level in some spots, too low in others), and a poor separation of concerns. I've hacked on these enough to know that I can never make them do what I want.</p> </li> <li>Everything Else <p>There's a lot of other email modules on CPAN, but none of them really seem any better than the ones mentioned above.</p> </li>
</ul> <h2>CREDITS</h2>
<p>This module rips some chunks of code from a few other places, notably several of the Email suite modules.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-courriel@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Courriel/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Courriel can be found at &lt;https://github.com/houseabsolute/Courriel&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://www.urth.org/fs-donation.html&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Gregory Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Ricardo Signes &lt;rjbs@users.noreply.github.com&gt;</li> <li>Vitaly Gimly &lt;vgimly@gmail.com&gt;</li> <li>Zbigniew Łukasiak &lt;zzbbyy@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
