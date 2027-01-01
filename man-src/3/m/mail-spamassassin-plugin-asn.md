---
title: "Mail::SpamAssassin::Plugin::ASN(3)"
name: "mail-spamassassin-plugin-asn"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-asn/"
description: "Mail::SpamAssassin::Plugin::ASN – SpamAssassin plugin to look up the Autonomous System Number (ASN) of the connecting IP address."
---

<p>Mail::SpamAssassin::Plugin::ASN – SpamAssassin plugin to look up the Autonomous System Number (ASN) of the connecting IP address.</p> <h2>SYNOPSIS</h2>
<pre><code> loadplugin Mail::SpamAssassin::Plugin::ASN
 # Default / recommended settings
 asn_use_geodb 1
 asn_use_dns 1
 asn_prefer_geodb 1
 # Do lookups and add tags / X-Spam-ASN header
 asn_lookup asn.routeviews.org _ASN_ _ASNCIDR_
 asn_lookup_ipv6 origin6.asn.cymru.com _ASN_ _ASNCIDR_
 add_header all ASN _ASN_ _ASNCIDR_
 # Rules to test ASN or Organization
 # NOTE: Do not use rules that check metadata X-ASN header,
 # only check_asn() eval function works correctly.
 # Rule argument is full regexp to match.
 # ASN Number: GeoIP ASN or DNS
 # Matched string includes asn_prefix if defined, and normally
 # looks like "AS1234" (DNS) or "AS1234 Google LLC" (GeoIP)
 header AS_1234 eval:check_asn('/^AS1234\b/')
 # ASN Organisation: GeoIP ASN has, DNS lists might not have
 # Note the second parameter which checks MYASN tag (default is ASN)
 asn_lookup myview.example.com _MYASN_ _MYASNCIDR_
 header AS_GOOGLE eval:check_asn('/\bGoogle\b/i', 'MYASN')</code></pre><h2>DESCRIPTION</h2>
<p>This plugin uses DNS lookups to the services of an external DNS zone such as at &quot;https://www.routeviews.org/&quot; to do the actual work. Please make sure that your use of the plugin does not overload their infrastructure - this generally means that <b>you should not use this plugin in a</b> <b>high-volume environment</b> or that you should use a local mirror of the zone (see &quot;ftp://ftp.routeviews.org/dnszones/&quot;). Other similar zones may also be used.</p>
<p>GeoDB (GeoIP ASN) database lookups are supported since SpamAssassin 4.0 and it's recommended to use them instead of DNS queries, unless &quot;_ASNCIDR_&quot; is needed.</p> <h2>TEMPLATE TAGS</h2>
<p>This plugin allows you to create template tags containing the connecting IP's AS number and route info for that AS number.</p>
<p>If you use add_header as documented in the example before, a header field is added that looks like this:</p>

<pre> X-Spam-ASN: AS24940 213.239.192.0/18
</pre>
<p>where &quot;24940&quot; is the ASN and &quot;213.239.192.0/18&quot; is the route announced by that ASN where the connecting IP address came from. If the AS announces multiple networks (more/less specific), they will all be added to the &quot;_ASNCIDR_&quot; tag, separated by spaces, eg:</p>

<pre> X-Spam-ASN: AS1680 89.138.0.0/15 89.139.0.0/16
</pre>
<p>Note that the literal &quot;AS&quot; before the ASN in the _ASN_ tag is configurable through the <i>asn_prefix</i> directive and may be set to an empty string.</p>
<p>&quot;_ASNCIDR_&quot; is not available with local GeoDB ASN lookups.</p> <h2>USER SETTINGS</h2>
<dl> 
<dt>clear_asn_lookups</dt> 
<dd>Removes all previously declared <i>asn_lookup</i> or <i>asn_lookup_ipv6</i> entries from the list of queries.</dd> 
<dt>asn_prefix 'prefix_string' (default: 'AS')</dt> 
<dd>The string specified in the argument is prepended to each ASN when storing it as a tag. This prefix is rather redundant, but its default value 'AS' is kept for backward compatibility with versions of SpamAssassin earlier than 3.4.0. A sensible setting is an empty string. The argument may be (but need not be) enclosed in single or double quotes for clarity.</dd>
</dl> <h2>RULE DEFINITIONS AND PRIVILEGED SETTINGS</h2>
<dl> 
<dt>asn_lookup asn-zone.example.com [ _ASNTAG_ _ASNCIDRTAG_ ]</dt> 
<dd>Use this to lookup the ASN info in the specified zone for the first external IPv4 address and add the AS number to the first specified tag and routing info to the second specified tag. <p>If no tags are specified the AS number will be added to the _ASN_ tag and the routing info will be added to the _ASNCIDR_ tag. You must specify either none or both of the tag names. Tag names must start and end with an underscore.</p> <p>If two or more <i>asn_lookup</i>s use the same set of template tags, the results of their lookups will be appended to each other in the template tag values in no particular order. Duplicate results will be omitted when combining results. In a similar fashion, you can also use the same template tag for both the AS number tag and the routing info tag.</p> <p>Examples:</p>  <pre>  asn_lookup asn.routeviews.org
  asn_lookup asn.routeviews.org _ASN_ _ASNCIDR_
  asn_lookup myview.example.com _MYASN_ _MYASNCIDR_
  asn_lookup asn.routeviews.org _COMBINEDASN_ _COMBINEDASNCIDR_
  asn_lookup myview.example.com _COMBINEDASN_ _COMBINEDASNCIDR_
  asn_lookup in1tag.example.net _ASNDATA_ _ASNDATA_
    </pre> </dd> 
<dt>asn_lookup_ipv6 asn-zone6.example.com [_ASN_ _ASNCIDR_]</dt> 
<dd>Use specified zone for lookups of IPv6 addresses. If zone supports both IPv4 and IPv6 queries, use both asn_lookup and asn_lookup_ipv6 for the same zone.</dd>
</dl> <h2>ADMINISTRATOR SETTINGS</h2>
<dl> 
<dt>asn_use_geodb ( 0 / 1 ) (default: 1)</dt> 
<dd>Use Mail::SpamAssassin::GeoDB module to lookup ASN numbers. You need suitable supported module like GeoIP2 or GeoIP with ISP or ASN database installed (for example, add EditionIDs GeoLite2-ASN in GeoIP.conf for geoipupdate program). <p>GeoDB can only set _ASN_ tag, it has no data for _ASNCIDR_. If you need both, then set asn_prefer_geodb 0 so DNS rules are tried.</p> </dd> 
<dt>asn_prefer_geodb ( 0 / 1 ) (default: 1)</dt> 
<dd>If set, DNS lookups (asn_lookup rules) will not be run if GeoDB successfully finds ASN. Set this to 0 to get _ASNCIDR_ even if GeoDB finds _ASN_.</dd> 
<dt>asn_use_dns ( 0 / 1 ) (default: 1)</dt> 
<dd>Set to 0 to never allow DNS queries.</dd>
</dl> <h2>BAYES</h2>
<p>The bayes tokenizer will use ASN data for bayes calculations, and thus affect which BAYES_* rule will trigger for a particular message. No in-depth analysis of the usefulness of bayes tokenization of ASN data has been performed.</p> <h2>SEE ALSO</h2>
<p>https://www.routeviews.org/ - all data regarding routing, ASNs, etc....</p>
