---
title: "Mail::DMARC(3)"
name: "mail-dmarc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc/"
description: "Mail::DMARC – Perl implementation of DMARC"
---

<p>Mail::DMARC – Perl implementation of DMARC</p> <h2>VERSION</h2>
<p>version 1.20260306</p> <h2>SYNOPSIS</h2>
<p>DMARC: Domain-based Message Authentication, Reporting and Conformance</p><pre><code>  my $dmarc = Mail::DMARC::PurePerl-&gt;new(
    ... # see the documentation for the "new" method for required args
  );
  my $result = $dmarc-&gt;validate();
  if ( $result-&gt;result eq 'pass' ) {
     ...continue normal processing...
     return;
  };
  # any result that did not pass is a fail. Now for disposition
  if ( $result-&gt;disposition eq 'reject' ) {
     ...treat the sender to a 550 ...
  };
  if ( $result-&gt;disposition eq 'quarantine' ) {
     ...assign a bunch of spam points...
  };
  if ( $result-&gt;disposition eq 'none' ) {
     ...continue normal processing...
  };</code></pre><h2>DESCRIPTION</h2>
<p>This module is a suite of tools for implementing DMARC. It adheres to the 2013 DMARC draft, intending to implement every MUST and every SHOULD.</p>
<p>This module can be used by...</p>
<ul> <li>MTAs and filtering tools like SpamAssassin to validate that incoming messages are aligned with the purported sender's policy.</li> <li>email senders, to receive DMARC reports from other mail servers and display them via CLI and web interfaces.</li> <li>MTA operators to send DMARC reports to DMARC author domains.</li>
</ul>
<p>When a message arrives via SMTP, the MTA or filtering application can pass in a small amount of metadata about the connection (envelope details, SPF and DKIM results) to Mail::DMARC. When the <b>validate</b> method is called, Mail::DMARC will determine if:</p>

<pre> a. the header_from domain exists
 b. the header_from domain publishes a DMARC policy
 c. if a policy is published...
 d. does the message conform to the published policy?
 e. did the policy request reporting? If so, save details.
</pre>
<p>The validation results are returned as a Mail::DMARC::Result object. If the author domain requested a report, it was saved to the Report Store. The Store class includes a SQL implementation that is tested with SQLite, MySQL and PostgreSQL.</p>
<p>There is more information available in the $result object. See Mail::DMARC::Result for complete details.</p>
<p>Reports are viewed with the dmarc_view_reports program or with a web browser and the dmarc_httpd program.</p>
<p>Aggregate reports are sent to their requestors with the dmarc_send_reports program.</p>
<p>For aggregate reports that you have been sent, the dmarc_receive program will parse the email messages (from IMAP, Mbox, or files) and save the report results into the Report Store.</p>
<p>The report store can use the same database to store reports you have received as well as reports you will send. There are several ways to identify the difference, including:</p>
<ul> <li>received reports will have a null value for report_policy_published.rua</li> <li>outgoing reports will have null values for report.uuid and report_record.count</li>
</ul> <h2>CLASSES</h2>
<p>Mail::DMARC - the perl interface for DMARC</p>
<p>Mail::DMARC::Policy - a DMARC policy</p>
<p>Mail::DMARC::PurePerl - Pure Perl implementation of DMARC</p>
<p>Mail::DMARC::Result - the results of applying policy</p>
<p>Mail::DMARC::Report - Reporting: the R in DMARC</p>

<p>Mail::DMARC::Report::Send - send reports via SMTP &amp; HTTP</p><p>Mail::DMARC::Report::Receive - receive and store reports from email, HTTP</p>
<p>Mail::DMARC::Report::Store - a persistent data store for aggregate reports</p>
<p>Mail::DMARC::Report::View - CLI and CGI methods for viewing reports</p> <p>Mail::DMARC::libopendmarc &lt;http://search.cpan.org/~shari/Mail-DMARC-opendmarc&gt; - an XS implementation using libopendmarc</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a DMARC object.</p>

<pre>    my $dmarc = Mail::DMARC::PurePerl-&gt;new;
</pre>
<p>Populate it.</p>

<pre>    $dmarc-&gt;source_ip('192.0.1.1');
    $dmarc-&gt;envelope_to('recipient.example.com');
    $dmarc-&gt;envelope_from('sender.example.com');
    $dmarc-&gt;header_from('sender.example.com');
    $dmarc-&gt;dkim( $dkim_verifier );
    $dmarc-&gt;spf([
        {   domain =&gt; 'example.com',
            scope  =&gt; 'mfrom',
            result =&gt; 'pass',
        },
        {
            scope  =&gt; 'helo',
            domain =&gt; 'mta.example.com',
            result =&gt; 'fail',
        },
    ]);
</pre>
<p>Run the request:</p>

<pre>    my $result = $dmarc-&gt;validate();
</pre>
<p>Alternatively, pass in all the required parameters in one shot:</p>

<pre>    my $dmarc = Mail::DMARC::PurePerl-&gt;new(
            source_ip     =&gt; '192.0.1.1',
            envelope_to   =&gt; 'example.com',
            envelope_from =&gt; 'cars4you.info',
            header_from   =&gt; 'yahoo.com',
            dkim          =&gt; $dkim_results,  # same format
            spf           =&gt; $spf_results,   # as previous example
            );
    my $result = $dmarc-&gt;validate();
</pre> <h3>source_ip</h3>
<p>The remote IP that attempted sending the message. DMARC only uses this data for reporting to domains that request DMARC reports.</p> <h3>envelope_to</h3>
<p>The domain portion of the RFC5321.RcptTo, (aka, the envelope recipient), and the bold portion in the following example:</p>

<p>RCPT TO:&amp;lt;user@<b>example.com</b>&gt;</p> <h3>envelope_from</h3>
<p>The domain portion of the RFC5321.MailFrom, (aka, the envelope sender). That is the the bold portion in the following example:</p>

<p>MAIL FROM:&amp;lt;user@<b>example.com</b>&gt;</p> <h3>header_from</h3>
<p>The domain portion of the RFC5322.From, aka, the From message header.</p>

<p>From: Ultimate Vacation &amp;lt;sweepstakes@<b>example.com</b>&gt;</p>
<p>You can instead pass in the entire From: header with header_from_raw.</p> <h3>header_from_raw</h3>
<p>Retrieve the header_from domain by parsing it from a raw From field/header. The domain portion is extracted by get_dom_from_header, which is fast, generally effective, but also rather crude. It has limits, so read the description.</p> <h3>dkim</h3>
<p>If Mail::DKIM::Verifier was used to validate the message, just pass in the Mail::DKIM::Verifier object that processed the message:</p>

<pre>    $dmarc-&gt;dkim( $dkim_verifier );
</pre>
<p>Otherwise, pass in an array reference. Each member of the DKIM array results represents a DKIM signature in the message and consists of the 4 keys shown in this example:</p>

<pre>    $dmarc-&gt;dkim( [
            {
                domain      =&gt; 'example.com',
                selector    =&gt; 'apr2013',
                result      =&gt; 'fail',
                human_result=&gt; 'fail (body has been altered)',
            },
            {
                # 2nd signature, if present
            },
        ] );
</pre>
<p>The dkim results can also be build iteratively by passing in key value pairs or hash references for each signature in the message:</p>

<pre>    $dmarc-&gt;dkim( domain =&gt; 'sig1.com', result =&gt; 'fail' );
    $dmarc-&gt;dkim( domain =&gt; 'sig2.com', result =&gt; 'pass' );
    $dmarc-&gt;dkim( { domain =&gt; 'example.com', result =&gt; 'neutral' } );
</pre>
<p>Each hash or hashref is appended to the dkim array.</p>
<p>Finally, you can pass a coderef which won't be called until the dkim method is used to read the dkim results. It must return an array reference as described above.</p>
<p>The dkim result is an array reference.</p>
<p><i>domain</i></p>
<p>The d= parameter in the DKIM signature</p>
<p><i>selector</i></p>
<p>The s= parameter in the DKIM signature</p>
<p><i>result</i></p>
<p>The validation results of this signature. One of: none, pass, fail, policy, neutral, temperror, or permerror</p>
<p><i>human result</i></p>
<p>Additional information about the DKIM result. This is comparable to Mail::DKIM::Verifier-&gt;result_detail.</p> <h3>spf</h3>
<p>The spf method works exactly the same as dkim. It accepts named arguments, a hashref, an arrayref, or a coderef:</p>

<pre>    $dmarc-&gt;spf(
        domain =&gt; 'example.com',
        scope  =&gt; 'mfrom',
        result =&gt; 'pass',
    );
</pre>
<p>The SPF domain and result are required for DMARC validation and the scope is used for reporting.</p>
<p><i>domain</i></p>
<p>The SPF checked domain</p>
<p><i>scope</i></p>
<p>The scope of the checked domain: mfrom, helo</p>
<p><i>result</i></p>
<p>The SPF result code: none, neutral, pass, fail, softfail, temperror, or permerror.</p> <h2>DESIGN &amp; GOALS</h2> <h3>Correct</h3>
<p>The DMARC spec is lengthy and evolving, making correctness a moving target. In cases where correctness is ambiguous, options are generally provided.</p> <h3>Easy to use</h3>
<p>Providing an implementation of DMARC that SMTP utilities can utilize will aid DMARC adoption.</p>
<p>The list of dependencies appears long because of reporting. If this module is used without reporting, the number of dependencies not included with perl is about 5.</p> <h3>Maintainable</h3>
<p>Since DMARC is evolving, this implementation aims to be straight forward and easy to alter and extend. The programming style is primarily OO, which carries a small performance penalty but dividends in maintainability.</p>
<p>When multiple options are available, such as when sending reports via SMTP or HTTP, calls should be made to the parent Send class to broker the request. When storing reports, calls are made to the Store class which dispatches to the SQL class. The idea is that if someone desired a data store other than those provided by perl's DBI class, they could easily implement their own. If you do, please fork it on GitHub and share.</p> <h3>Fast</h3>
<p>If you deploy this in an environment where performance is insufficient, please profile the app and submit a report and preferably, patches.</p> <h2>SEE ALSO</h2>
<p>Mail::DMARC on GitHub &lt;https://github.com/msimerson/mail-dmarc&gt;</p>
<p>2015-03 RFC 7489 &lt;https://tools.ietf.org/html/rfc7489&gt;</p>
<p>DMARC Best Current Practices &lt;http://tools.ietf.org/html/draft-crocker-dmarc-bcp-03&gt;</p> <h2>HISTORY</h2>
<p>The daddy of this perl module was a DMARC module for the qpsmtpd MTA &lt;https://github.com/smtpd/qpsmtpd/blob/master/plugins/dmarc&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Benny Pedersen &lt;me@junc.eu&gt;</li> <li>Jean Paul Galea &lt;jeanpaul@yubico.com&gt;</li> <li>Marisa Clardy &lt;marisa@clardy.eu&gt;</li> <li>Priyadi Iman Nurcahyo &lt;priyadi@priyadi.net&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
