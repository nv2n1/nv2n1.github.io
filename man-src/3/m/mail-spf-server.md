---
title: "Mail::SPF::Server(3)"
name: "mail-spf-server"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-server/"
description: "Mail::SPF::Server – Server class for processing SPF requests"
---

<p>Mail::SPF::Server – Server class for processing SPF requests</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::SPF;
    my $spf_server  = Mail::SPF::Server-&gt;new(
        # Optional custom default for authority explanation:
        default_authority_explanation =&gt;
            'See http://www.%{d}/why/id=%{S};ip=%{I};r=%{R}'
    );
    my $result      = $spf_server-&gt;process($request);</code></pre><h2>DESCRIPTION</h2>
<p><b>Mail::SPF::Server</b> is a server class for processing SPF requests. Each server instance can be configured with specific processing parameters. Also, the default <i>Net::DNS::Resolver</i> DNS resolver used for making DNS look-ups can be overridden with a custom resolver object.</p> <h3>Constructor</h3>
<p>The following constructor is provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Server</i></dt> 
<dd>Creates a new server object for processing SPF requests. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>default_authority_explanation</b></dt> 
<dd>A <i>string</i> denoting the default (not macro-expanded) authority explanation string to use if the authority domain does not specify an explanation string of its own. Defaults to:  <pre>    'Rejected by SPF record.'
    </pre> <p>As can be seen from the default, a non-standard &quot;_scope&quot; pseudo macro is supported that expands to the name of the identity's scope. (Note: Do <i>not</i> use any non-standard macros in explanation strings published in DNS.)</p> </dd> 
<dt><b>hostname</b></dt> 
<dd>A <i>string</i> denoting the local system's fully qualified host name that should be used for expanding the &quot;r&quot; macro in explanation strings. Defaults to the system's configured host name.</dd> 
<dt><b>dns_resolver</b></dt> 
<dd>An optional DNS resolver object. If none is specified, a new <i>Net::DNS::Resolver</i> object is used. The resolver object may be of a different class, but it must provide an interface similar to <i>Net::DNS::Resolver</i> -- at least the &quot;send&quot; and &quot;errorstring&quot; methods must be supported, and the &quot;send&quot; method must return either an object of class <i>Net::DNS::Packet</i>, or, in the case of an error, <b>undef</b>.</dd> 
<dt><b>query_rr_types</b></dt> 
<dd>For which RR types to query when looking up and selecting SPF records. The following values are supported:</dd>
</dl> <dl> 
<dt><b>Mail::SPF::Server-&gt;query_rr_type_all</b></dt> 
<dd>Both &quot;TXT&quot; and &quot;SPF&quot; type RRs.</dd> 
<dt><b>Mail::SPF::Server-&gt;query_rr_type_txt</b> (default)</dt> 
<dd>&quot;TXT&quot; type RRs only.</dd> 
<dt><b>Mail::SPF::Server-&gt;query_rr_type_spf</b></dt> 
<dd>&quot;SPF&quot; type RRs only.</dd>
</dl> <p>For years <b>Mail::SPF</b> has defaulted to looking up both &quot;SPF&quot; and &quot;TXT&quot; type RRs as recommended by RFC 4408. Experience has shown, however, that a significant portion of name servers suffer from serious brain damage with regard to the handling of queries for RR types that are unknown to them, such as the &quot;SPF&quot; RR type. Consequently <b>Mail::SPF</b> now defaults to looking up only &quot;TXT&quot; type RRs. This may be overridden by setting the <b>query_rr_types</b> option.</p>
<p>See RFC 4408, 3.1.1, for a discussion of the topic, as well as the description of the &quot;select_record&quot; method.</p> <dl> 
<dt><b>max_dns_interactive_terms</b></dt> 
<dd>An <i>integer</i> denoting the maximum number of terms (mechanisms and modifiers) per SPF check that perform DNS look-ups, as defined in RFC 4408, 10.1, paragraph 6. If <b>undef</b> is specified, there is no limit on the number of such terms. Defaults to <b>10</b>, which is the value defined in RFC 4408. <p>A value above the default is <i>strongly discouraged</i> for security reasons. A value below the default has implications with regard to the predictability of SPF results. Only deviate from the default if you know what you are doing!</p> </dd> 
<dt><b>max_name_lookups_per_term</b></dt> 
<dd>An <i>integer</i> denoting the maximum number of DNS name look-ups per term (mechanism or modifier), as defined in RFC 4408, 10.1, paragraph 7. If <b>undef</b> is specified, there is no limit on the number of look-ups performed. Defaults to <b>10</b>, which is the value defined in RFC 4408. <p>A value above the default is <i>strongly discouraged</i> for security reasons. A value below the default has implications with regard to the predictability of SPF results. Only deviate from the default if you know what you are doing!</p> </dd> 
<dt><b>max_name_lookups_per_mx_mech</b></dt> 
 
<dt><b>max_name_lookups_per_ptr_mech</b></dt> 
<dd>An <i>integer</i> denoting the maximum number of DNS name look-ups per <b>mx</b> or <b>ptr</b> mechanism, respectively. Defaults to the value of the &quot;max_name_lookups_per_term&quot; option. See there for additional information and security notes.</dd> 
<dt><b>max_void_dns_lookups</b></dt> 
<dd>An <i>integer</i> denoting the maximum number of &quot;void&quot; DNS look-ups per SPF check, i.e. the number of DNS look-ups that were caused by DNS-interactive terms and macros (as defined in RFC 4408, 10.1, paragraphs 6 and 7) and that are allowed to return an empty answer with RCODE 0 or RCODE 3 (&quot;NXDOMAIN&quot;) before processing is aborted with a &quot;permerror&quot; result. If <b>undef</b> is specified, there is no stricter limit on the number of void DNS look-ups beyond the usual processing limits. Defaults to <b>2</b>. <p>Specifically, the DNS look-ups that are subject to this limit are those caused by the &quot;a&quot;, &quot;mx&quot;, &quot;ptr&quot;, and &quot;exists&quot; mechanisms and the &quot;p&quot; macro.</p> <p>A value of <b>2</b> is likely to prevent effective DoS attacks against third-party victim domains. However, a definite limit may cause &quot;permerror&quot; results even with certain (overly complex) innocent sender policies where useful results would normally be returned.</p> </dd>
</dl>  <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>result_class</b>: returns <i>class</i></dt> 
 
<dt><b>result_class($name)</b>: returns <i>class</i></dt> 
<dd>Returns a <i>Mail::SPF::Result</i> descendent class determined from the given result name via the server's inherent result base class, or returns the server's inherent result base class if no result name is given. This method may also be used as an instance method. <p><i>Note</i>: Do not write code invoking class methods on <i>literal</i> result class names as this would ignore any derivative result classes provided by <b>Mail::SPF</b> extension modules.</p> </dd> 
<dt><b>throw_result($name, </b><b>$request</b><b>)</b>: throws <i>Mail::SPF::Result</i></dt> 
 
<dt><b>throw_result($name, </b><b>$request</b><b>, </b><b>$text</b><b>)</b>: throws <i>Mail::SPF::Result</i></dt> 
<dd>Throws a <i>Mail::SPF::Result</i> descendant determined from the given result name via the server's inherent result base class, passing an optional result text and associating the given <i>Mail::SPF::Request</i> object with the result object. This method may also be used as an instance method. <p><i>Note</i>: Do not write code invoking &quot;throw&quot; on <i>literal</i> result class names as this would ignore any derivative result classes provided by <b>Mail::SPF</b> extension modules.</p> </dd>
</dl> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>process($request)</b>: returns <i>Mail::SPF::Result</i></dt> 
<dd>Processes the given <i>Mail::SPF::Request</i> object, queries the authoritative domain for an SPF sender policy (see the description of the &quot;select_record&quot; method), evaluates the policy with regard to the given identity and other request parameters, and returns a <i>Mail::SPF::Result</i> object denoting the result of the policy evaluation. See RFC 4408, 4, and RFC 4406, 4, for details.</dd> 
<dt><b>select_record($request)</b>: returns <i>Mail::SPF::Record</i>; throws <i>Mail::SPF::EDNSError</i>, <i>Mail::SPF::ENoAcceptableRecord</i>, <i>Mail::SPF::ERedundantAcceptableRecords</i>, <i>Mail::SPF::ESyntaxError</i></dt> 
<dd>Queries the authority domain of the given <i>Mail::SPF::Request</i> object for SPF sender policy records and, if multiple records are available, selects the record of the highest acceptable record version that covers the requested scope. <p>More precisely, the following algorithm is performed (assuming that both &quot;TXT&quot; and &quot;SPF&quot; RR types are being queried):</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Determine the authority domain, the set of acceptable SPF record versions, and the identity scope from the given request object.</dd> 
<dt>2.</dt> 
<dd>Query the authority domain for SPF records of the &quot;SPF&quot; DNS RR type, discarding any records that are of an inacceptable version or do not cover the desired scope. <p>If this yields no SPF records, query the authority domain for SPF records of the &quot;TXT&quot; DNS RR type, discarding any records that are of an inacceptable version or do not cover the desired scope.</p> <p>If still no acceptable SPF records could be found, throw a <i>Mail::SPF::ENoAcceptableRecord</i> exception.</p> </dd> 
<dt>3.</dt> 
<dd>Discard all records but those of the highest acceptable version found. <p>If exactly one record remains, return it. Otherwise, throw a <i>Mail::SPF::ERedundantAcceptableRecords</i> exception.</p> </dd>
</dl> <p>If the querying of either RR type has been disabled via the &quot;new&quot; constructor's &quot;query_rr_types&quot; option, the respective part in step 2 will be skipped.</p>
<p><i>Mail::SPF::EDNSError</i> exceptions due to DNS look-ups and <i>Mail::SPF::ESyntaxError</i> exceptions due to invalid acceptable records may also be thrown.</p> <dl> 
<dt><b>get_acceptable_records_from_packet($packet, </b><b>$rr_type</b><b>, \@versions, </b><b>$scope</b><b>, </b><b>$domain</b><b>)</b>: returns <i>list</i> of <i>Mail::SPF::Record</i></dt> 
<dd>Filters from the given <i>Net::DNS::Packet</i> object all resource records of the given RR type and for the given domain name, discarding any records that are not SPF records at all, that are of an inacceptable SPF record version, or that do not cover the given scope. Returns a list of acceptable records.</dd> 
<dt><b>dns_lookup($domain, </b><b>$rr_type</b><b>)</b>: returns <i>Net::DNS::Packet</i>; throws <i>Mail::SPF::EDNSTimeout</i>, <i>Mail::SPF::EDNSError</i></dt> 
<dd>Queries the DNS using the configured resolver for resource records of the desired type at the specified domain and returns a <i>Net::DNS::Packet</i> object if an answer packet was received. Throws a <i>Mail::SPF::EDNSTimeout</i> exception if a DNS time-out occurred. Throws a <i>Mail::SPF::EDNSError</i> exception if an error (other than RCODE 3 AKA &quot;NXDOMAIN&quot;) occurred.</dd> 
<dt><b>count_dns_interactive_term($request)</b>: throws <i>Mail::SPF::EProcessingLimitExceeded</i></dt> 
<dd>Increments by one the count of DNS-interactive mechanisms and modifiers that have been processed so far during the evaluation of the given <i>Mail::SPF::Request</i> object. If this exceeds the configured limit (see the &quot;new&quot; constructor's &quot;max_dns_interactive_terms&quot; option), throws a <i>Mail::SPF::EProcessingLimitExceeded</i> exception. <p>This method is supposed to be called by the &quot;match&quot; and &quot;process&quot; methods of <i>Mail::SPF::Mech</i> and <i>Mail::SPF::Mod</i> sub-classes before (and only if) they do any DNS look-ups.</p> </dd> 
<dt><b>count_void_dns_lookup($request)</b>: throws <i>Mail::SPF::EProcessingLimitExceeded</i></dt> 
<dd>Increments by one the count of &quot;void&quot; DNS look-ups that have occurred so far during the evaluation of the given <i>Mail::SPF::Request</i> object. If this exceeds the configured limit (see the &quot;new&quot; constructor's &quot;max_void_dns_lookups&quot; option), throws a <i>Mail::SPF::EProcessingLimitExceeded</i> exception. <p>This method is supposed to be called by any code after any calls to the &quot;dns_lookup&quot; method whenever (i) no answer records were returned, and (ii) this fact is a possible indication of a DoS attack against a third-party victim domain, and (iii) the number of &quot;void&quot; look-ups is not already constrained otherwise (as for example is the case with the &quot;include&quot; mechanism and the &quot;redirect&quot; modifier). Specifically, this applies to look-ups performed by the &quot;a&quot;, &quot;mx&quot;, &quot;ptr&quot;, and &quot;exists&quot; mechanisms and the &quot;p&quot; macro.</p> </dd> 
<dt><b>default_authority_explanation</b>: returns <i>Mail::SPF::MacroString</i></dt> 
<dd>Returns the default authority explanation as a <i>MacroString</i> object. See the description of the &quot;new&quot; constructor's &quot;default_authority_explanation&quot; option.</dd> 
<dt><b>hostname</b>: returns <i>string</i></dt> 
<dd>Returns the local system's host name. See the description of the &quot;new&quot; constructor's &quot;hostname&quot; option.</dd> 
<dt><b>dns_resolver</b>: returns <i>Net::DNS::Resolver</i> or compatible object</dt> 
<dd>Returns the DNS resolver object of the server object. See the description of the &quot;new&quot; constructor's &quot;dns_resolver&quot; option.</dd> 
<dt><b>query_rr_types</b>: returns <i>integer</i></dt> 
<dd>Returns a value denoting the RR types for which to query when looking up and selecting SPF records. See the description of the &quot;new&quot; constructor's &quot;query_rr_types&quot; option.</dd> 
<dt><b>max_dns_interactive_terms</b>: returns <i>integer</i></dt> 
 
<dt><b>max_name_lookups_per_term</b>: returns <i>integer</i></dt> 
 
<dt><b>max_name_lookups_per_mx_mech</b>: returns <i>integer</i></dt> 
 
<dt><b>max_name_lookups_per_ptr_mech</b>: returns <i>integer</i></dt> 
 
<dt><b>max_void_dns_lookups</b>: returns <i>integer</i></dt> 
<dd>Return the limit values of the server object. See the description of the &quot;new&quot; constructor's corresponding options.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Request, Mail::SPF::Result</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
