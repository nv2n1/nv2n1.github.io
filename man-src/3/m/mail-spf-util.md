---
title: "Mail::SPF::Util(3)"
name: "mail-spf-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-util/"
description: "Mail::SPF::Util – Mail::SPF utility class"
---

<p>Mail::SPF::Util – Mail::SPF utility class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::SPF::Util;
    $hostname = Mail::SPF::Util-&gt;hostname;
    $ipv6_address_v4mapped =
        Mail::SPF::Util-&gt;ipv4_address_to_ipv6($ipv4_address);
    $ipv4_address =
        Mail::SPF::Util-&gt;ipv6_address_to_ipv4($ipv6_address_v4mapped);
    $is_v4mapped =
        Mail::SPF::Util-&gt;ipv6_address_is_ipv4_mapped($ipv6_address);
    $ip_address_string  = Mail::SPF::Util-&gt;ip_address_to_string($ip_address);
    $reverse_name       = Mail::SPF::Util-&gt;ip_address_reverse($ip_address);
    $validated_domain = Mail::SPF::Util-&gt;valid_domain_for_ip_address(
        $spf_server, $request,
        $ip_address, $domain,
        $find_best_match,       # defaults to false
        $accept_any_domain      # defaults to false
    );
    $sanitized_string = Mail::SPF::Util-&gt;sanitize_string($string);</code></pre><h2>DESCRIPTION</h2>
<p><b>Mail::SPF::Util</b> is Mail::SPF's utility class.</p> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>hostname</b>: returns <i>string</i></dt> 
<dd>Returns the fully qualified domain name (FQDN) of the local host.</dd> 
<dt><b>ipv4_address_to_ipv6($ipv4_address)</b>: returns <i>NetAddr::IP</i>; throws <i>Mail::SPF::EInvalidOptionValue</i></dt> 
<dd>Converts the specified <i>NetAddr::IP</i> IPv4 address into an IPv4-mapped IPv6 address. Throws a <i>Mail::SPF::EInvalidOptionValue</i> exception if the specified IP address is not an IPv4 address.</dd> 
<dt><b>ipv6_address_to_ipv4($ipv6_address)</b>: returns <i>NetAddr::IP</i>; throws <i>Mail::SPF::EInvalidOptionValue</i></dt> 
<dd>Converts the specified <i>NetAddr::IP</i> IPv4-mapped IPv6 address into a proper IPv4 address. Throws a <i>Mail::SPF::EInvalidOptionValue</i> exception if the specified IP address is not an IPv4-mapped IPv6 address.</dd> 
<dt><b>ipv6_address_is_ipv4_mapped($ipv6_address)</b>: returns <i>boolean</i></dt> 
<dd>Returns <b>true</b> if the specified <i>NetAddr::IP</i> IPv6 address is an IPv4-mapped address, <b>false</b> otherwise.</dd> 
<dt><b>ip_address_to_string($ip_address)</b>: returns <i>string</i>; throws <i>Mail::SPF::EInvalidOptionValue</i></dt> 
<dd>Returns the given <i>NetAddr::IP</i> IPv4 or IPv6 address compactly formatted as a <i>string</i>. For IPv4 addresses, this is equivalent to calling NetAddr::IP's &quot;addr&quot; method. For IPv6 addresses, this is equivalent to calling NetAddr::IP's &quot;short&quot; method. Throws a <i>Mail::SPF::EInvalidOptionValue</i> exception if the specified object is not a <i>NetAddr::IP</i> IPv4 or IPv6 address object.</dd> 
<dt><b>ip_address_reverse($ip_address)</b>: returns <i>string</i>; throws <i>Mail::SPF::EInvalidOptionValue</i></dt> 
<dd>Returns the &quot;in-addr.arpa.&quot;/&quot;ip6.arpa.&quot; reverse notation of the given <i>NetAddr::IP</i> IPv4 or IPv6 address. Throws a <i>Mail::SPF::EInvalidOptionValue</i> exception if the specified object is not a <i>NetAddr::IP</i> IPv4 or IPv6 address object.</dd> 
<dt><b>valid_domain_for_ip_address($server, </b><b>$request</b><b>, </b><b>$ip_address</b><b>, </b><b>$domain</b><b>, </b><b>$find_best_match</b><b> = false, </b><b>$accept_any_domain</b><b> = false)</b>: returns <i>string</i> or <b>undef</b></dt> 
<dd>Finds a valid domain name for the given <i>NetAddr::IP</i> IP address that matches the given domain or a sub-domain thereof. A domain name is valid for the given IP address if the IP address reverse-maps to that domain name in DNS, and the domain name in turn forward-maps to the IP address. Uses the given <i>Mail::SPF::Server</i> and <i>Mail::SPF::Request</i> objects to perform DNS look-ups. Returns the validated domain name. <p>If $find_best_match is <b>true</b>, the one domain name is selected that best matches the given domain name, preferring direct matches over sub-domain matches. Defaults to <b>false</b>.</p> <p>If $accept_any_domain is <b>true</b>, <i>any</i> domain names are considered acceptable, even if they differ completely from the given domain name (which is then effectively unused unless a best match is requested). Defaults to <b>false</b>.</p> </dd> 
<dt><b>sanitize_string($string)</b>: returns <i>string</i> or <b>undef</b></dt> 
<dd>Replaces all non-printable or non-ascii characters in a string with their hex-escaped representation (e.g., &quot;\x00&quot;).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::SPF</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
