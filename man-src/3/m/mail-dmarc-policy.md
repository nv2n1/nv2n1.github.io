---
title: "Mail::DMARC::Policy(3)"
name: "mail-dmarc-policy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc-policy/"
description: "Mail::DMARC::Policy – a DMARC policy in object format"
---

<p>Mail::DMARC::Policy – a DMARC policy in object format</p> <h2>VERSION</h2>
<p>version 1.20260306</p> <h2>SYNOPSIS</h2>
<pre><code> my $pol = Mail::DMARC::Policy-&gt;new(
    'v=DMARC1; p=none; rua=mailto:dmarc@example.com'
    );
 print "not a valid DMARC version!"    if $pol-&gt;v ne 'DMARC1';
 print "take no action"                if $pol-&gt;p eq 'none';
 print "reject that unaligned message" if $pol-&gt;p eq 'reject';
 print "do not send aggregate reports" if ! $pol-&gt;rua;
 print "do not send forensic reports"  if ! $pol-&gt;ruf;</code></pre><h2>EXAMPLES</h2>
<p>A DMARC record in DNS format looks like this:</p>

<pre>    v=DMARC1; p=reject; adkim=s; aspf=s; rua=mailto:dmarc@example.com; pct=100;
</pre>
<p>DMARC records are stored in TXT resource records in the DNS, at _dmarc.example.com. To retrieve a DMARC record for a domain:</p> <h3>dig</h3>
<pre>    dig +short _dmarc.example.com TXT
</pre> <h3>perlishly</h3>
<pre>    print $_-&gt;txtdata.&quot;\n&quot;
      for Net::DNS::Resolver-&gt;new(dnsrch=&gt;0)-&gt;send('_dmarc.example.com','TXT')-&gt;answer;
</pre> <h3>dmarc_lookup</h3>
<pre>    dmarc_lookup example.com
</pre> <h2>METHODS</h2>
<p>All methods validate their input against the 2013 DMARC specification. Attempts to set invalid values will throw exceptions.</p> <h3>new</h3>
<p>Create a new empty policy:</p>

<pre> my $pol = Mail::DMARC::Policy-&gt;new;
</pre>
<p>Create a new policy from named arguments:</p>

<pre> my $pol = Mail::DMARC::Policy-&gt;new(
         v   =&gt; 'DMARC1',
         p   =&gt; 'none',
         pct =&gt; 50,
         );
</pre>
<p>Create a new policy from a DMARC DNS resource record:</p>

<pre> my $pol = Mail::DMARC::Policy-&gt;new(
         'v=DMARC1; p=reject; rua=mailto:dmarc@example.com; pct=50;'
         );
</pre>
<p>If a policy is passed in (the latter two examples), the resulting policy object will be an exact representation of the record as returned from DNS.</p> <h3>apply_defaults</h3>
<p>Several of the DMARC tags (adkim,aspf,fo,ri,rf) have default values when not specified in the published DNS record. Calling <i>apply_defaults</i> will apply those default values to the DMARC tags that were not specified in the DNS record. The resulting Policy object will be a perfect representation of the DMARC policy that is/was applied.</p> <h3>parse</h3>
<p>Accepts a string containing a DMARC Resource Record, as it would be retrieved via DNS.</p>

<pre>    my $pol = Mail::DMARC::Policy-&gt;new;
    $pol-&gt;parse( 'v=DMARC1; p=none; rua=mailto:dmarc@example.com' );
    $pol-&gt;parse( 'v=DMARC1' );       # external reporting record
</pre> <h3>stringify</h3>
<p>Returns the textual representation of the DMARC record.</p>

<pre>    my $pol = Mail::DMARC::Policy-&gt;new('v=DMARC1; p=none;');
    print $pol-&gt;stringify;
</pre> <h2>Record Tags</h2> <h3>Tag Overview</h3>
<pre> v=DMARC1;    (version)
 p=none;      (disposition policy : reject, quarantine, none (monitor))
 sp=reject;   (subdomain policy: same as p)
 adkim=s;     (dkim alignment: s=strict, r=relaxed)
 aspf=r;      (spf  alignment: s=strict, r=relaxed)
 rua=mailto:dmarc-feedback@example.com; (aggregate reports)
 ruf=mailto:dmarc-feedback@example.com; (forensic reports)
 rf=afrf;     (report format: afrf, iodef)
 ri=8400;     (report interval)
 pct=50;      (percent of messages to filter)
</pre> <h3>Tags in Detail</h3>
<p>The descriptions of each DMARC record tag and its corresponding values is from the March 31, 2013 draft of the DMARC spec:</p>
<p>https://datatracker.ietf.org/doc/draft-kucherawy-dmarc-base/?include_text=1</p>
<p>Each tag has a mutator that's a setter and getter. To set any of the tag values, pass in the new value. Examples:</p>

<pre>  $pol-&gt;p('none');                         set policy action to none
  print &quot;do nothing&quot; if $pol-&gt;p eq 'none'; get policy action
</pre> <h3>v</h3>
<p>Version (plain-text; REQUIRED). Identifies the record retrieved as a DMARC record. It MUST have the value of &quot;DMARC1&quot;. The value of this tag MUST match precisely; if it does not or it is absent, the entire retrieved record MUST be ignored. It MUST be the first tag in the list.</p> <h3>p</h3>
<p>Requested Mail Receiver policy (plain-text; REQUIRED for policy records). Indicates the policy to be enacted by the Receiver at the request of the Domain Owner. Policy applies to the domain queried and to sub-domains unless sub-domain policy is explicitly described using the &quot;sp&quot; tag. This tag is mandatory for policy records only, but not for third-party reporting records (see Section 8.2).</p> <h3>sp</h3>
<p>{R6} Requested Mail Receiver policy for subdomains (plain-text; OPTIONAL). Indicates the policy to be enacted by the Receiver at the request of the Domain Owner. It applies only to subdomains of the domain queried and not to the domain itself. Its syntax is identical to that of the &quot;p&quot; tag defined above. If absent, the policy specified by the &quot;p&quot; tag MUST be applied for subdomains.</p> <h3>adkim</h3>
<p>(plain-text; OPTIONAL, default is &quot;r&quot;.) Indicates whether or not strict DKIM identifier alignment is required by the Domain Owner. If and only if the value of the string is &quot;s&quot;, strict mode is in use. See Section 4.3.1 for details.</p> <h3>aspf</h3>
<p>(plain-text; OPTIONAL, default is &quot;r&quot;.) Indicates whether or not strict SPF identifier alignment is required by the Domain Owner. If and only if the value of the string is &quot;s&quot;, strict mode is in use. See Section 4.3.2 for details.</p> <h3>fo</h3>
<p>Failure reporting options (plain-text; OPTIONAL, default &quot;0&quot;)) Provides requested options for generation of failure reports. Report generators MAY choose to adhere to the requested options. This tag's content MUST be ignored if a &quot;ruf&quot; tag (below) is not also specified. The value of this tag is a colon-separated list of characters that indicate failure reporting options as follows:</p>

<pre>  0: Generate a DMARC failure report if all underlying
     authentication mechanisms failed to produce an aligned &quot;pass&quot;
     result.
  1: Generate a DMARC failure report if any underlying
     authentication mechanism failed to produce an aligned &quot;pass&quot;
     result.
  d: Generate a DKIM failure report if the message had a signature
     that failed evaluation, regardless of its alignment.  DKIM-
     specific reporting is described in [AFRF-DKIM].
  s: Generate an SPF failure report if the message failed SPF
     evaluation, regardless of its alignment. SPF-specific
     reporting is described in [AFRF-SPF].
</pre> <h3>rua</h3>
<p>Addresses to which aggregate feedback is to be sent (comma- separated plain-text list of DMARC URIs; OPTIONAL). {R11} A comma or exclamation point that is part of such a DMARC URI MUST be encoded per Section 2.1 of [URI] so as to distinguish it from the list delimiter or an OPTIONAL size limit. Section 8.2 discusses considerations that apply when the domain name of a URI differs from that of the domain advertising the policy. See Section 15.6 for additional considerations. Any valid URI can be specified. A Mail Receiver MUST implement support for a &quot;mailto:&quot; URI, i.e. the ability to send a DMARC report via electronic mail. If not provided, Mail Receivers MUST NOT generate aggregate feedback reports. URIs not supported by Mail Receivers MUST be ignored. The aggregate feedback report format is described in Section 8.3.</p> <h3>ruf</h3>
<p>Addresses to which message-specific failure information is to be reported (comma-separated plain-text list of DMARC URIs; OPTIONAL). {R11} If present, the Domain Owner is requesting Mail Receivers to send detailed failure reports about messages that fail the DMARC evaluation in specific ways (see the &quot;fo&quot; tag above). The format of the message to be generated MUST follow that specified in the &quot;rf&quot; tag. Section 8.2 discusses considerations that apply when the domain name of a URI differs from that of the domain advertising the policy. A Mail Receiver MUST implement support for a &quot;mailto:&quot; URI, i.e. the ability to send a DMARC report via electronic mail. If not provided, Mail Receivers MUST NOT generate failure reports. See Section 15.6 for additional considerations.</p> <h3>rf</h3>
<p>Format to be used for message-specific failure reports (comma- separated plain-text list of values; OPTIONAL; default &quot;afrf&quot;). The value of this tag is a list of one or more report formats as requested by the Domain Owner to be used when a message fails both [SPF] and [DKIM] tests to report details of the individual failure. The values MUST be present in the registry of reporting formats defined in Section 14; a Mail Receiver observing a different value SHOULD ignore it, or MAY ignore the entire DMARC record. Initial default values are &quot;afrf&quot; (defined in [AFRF]) and &quot;iodef&quot; (defined in [IODEF]). See Section 8.4 for details.</p> <h3>ri</h3>
<p>Interval requested between aggregate reports (plain-text, 32-bit unsigned integer; OPTIONAL; default 86400). {R14} Indicates a request to Receivers to generate aggregate reports separated by no more than the requested number of seconds. DMARC implementations MUST be able to provide daily reports and SHOULD be able to provide hourly reports when requested. However, anything other than a daily report is understood to be accommodated on a best- effort basis.</p> <h3>pct</h3>
<p>(plain-text integer between 0 and 100, inclusive; OPTIONAL; default is 100). {R8} Percentage of messages from the DNS domain's mail stream to which the DMARC mechanism is to be applied. However, this MUST NOT be applied to the DMARC-generated reports, all of which must be sent and received unhindered. The purpose of the &quot;pct&quot; tag is to allow Domain Owners to enact a slow rollout enforcement of the DMARC mechanism. The prospect of &quot;all or nothing&quot; is recognized as preventing many organizations from experimenting with strong authentication-based mechanisms. See Section 7.1 for details.</p> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
