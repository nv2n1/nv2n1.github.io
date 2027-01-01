---
title: "Mail::SpamAssassin::Plugin::URIDNSBL(3)"
name: "mail-spamassassin-plugin-uridnsbl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-uridnsbl/"
description: "URIDNSBL – look up URLs against DNS blocklists"
---

<p>URIDNSBL – look up URLs against DNS blocklists</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin    Mail::SpamAssassin::Plugin::URIDNSBL
  uridnsbl      URIBL_SBLXBL    sbl-xbl.spamhaus.org.   TXT</code></pre><h2>DESCRIPTION</h2>
<p>This works by analysing message text and HTML for URLs, extracting host names from those, then querying various DNS blocklists for either: IP addresses of these hosts (uridnsbl,a) or their nameservers (uridnsbl,ns), or domain names of these hosts (urirhsbl), or domain names of their nameservers (urinsrhsbl, urifullnsrhsbl).</p> <h2>USER SETTINGS</h2>
<dl> 
<dt>skip_uribl_checks ( 0 | 1 ) (default: 0)</dt> 
<dd>Turning on the skip_uribl_checks setting will disable the URIDNSBL plugin. <p>By default, SpamAssassin will run URI DNSBL checks. Individual URI blocklists may be disabled selectively by setting a score of a corresponding rule to 0 or through the uridnsbl_skip_domain parameter.</p> <p>See also a related configuration parameter skip_rbl_checks, which controls the DNSEval plugin (documented in the Conf man page).</p> </dd> 
<dt>uridnsbl_skip_domain domain1 domain2 ...</dt> 
<dd>Specify a domain, or a number of domains, which should be skipped for the URIBL checks. This is very useful to specify very common domains which are not going to be listed in URIBLs. <p>In addition to trimmed domain, the full hostname is also checked from the list.</p> </dd> 
<dt>clear_uridnsbl_skip_domain [domain1 domain2 ...]</dt> 
<dd>If no argument is given, then clears the entire list of domains declared by <i>uridnsbl_skip_domain</i> configuration directives so far. Any subsequent <i>uridnsbl_skip_domain</i> directives will start creating a new list of skip domains. <p>When given a list of domains as arguments, only the specified domains are removed from the list of skipped domains.</p> </dd>
</dl> <h2>RULE DEFINITIONS AND PRIVILEGED SETTINGS</h2>
<dl> 
<dt>uridnsbl NAME_OF_RULE dnsbl_zone lookuptype</dt> 
<dd>Specify a lookup. &quot;NAME_OF_RULE&quot; is the name of the rule to be used, &quot;dnsbl_zone&quot; is the zone to look up IPs in, and &quot;lookuptype&quot; is the type of lookup (<b>TXT</b> or <b>A</b>). Note that you must also define a body-eval rule calling check_uridnsbl() to use this. <p>This works by collecting domain names from URLs and querying DNS blocklists with an IP address of host names found in URLs or with IP addresses of their name servers, according to tflags as follows.</p> <p>If the corresponding body rule has a tflag 'a', the DNS blocklist will be queried with an IP address of a host found in URLs.</p> <p>If the corresponding body rule has a tflag 'ns', DNS will be queried for name servers (NS records) of a domain name found in URLs, then these name server names will be resolved to their IP addresses, which in turn will be sent to DNS blocklist.</p> <p>Tflags directive may specify either 'a' or 'ns' or both flags. In absence of any of these two flags, a default is a 'ns', which is compatible with pre-3.4 versions of SpamAssassin.</p> <p>The choice of tflags must correspond to the policy and expected use of each DNS blocklist and is normally not a local decision. As an example, a blocklist expecting queries resulting from an 'a' tflag is a &quot;black_a.txt&quot; ( http://www.uribl.com/datasets.shtml ).</p> <p>Example:</p>  <pre> uridnsbl        URIBL_SBLXBL    sbl-xbl.spamhaus.org.   TXT
 body            URIBL_SBLXBL    eval:check_uridnsbl('URIBL_SBLXBL')
 describe        URIBL_SBLXBL    Contains a URL listed in the SBL/XBL blocklist
 tflags          URIBL_SBLXBL    net ns
    </pre> </dd> 
<dt>uridnssub NAME_OF_RULE dnsbl_zone lookuptype subtest</dt> 
<dd>Specify a DNSBL-style domain lookup with a sub-test. &quot;NAME_OF_RULE&quot; is the name of the rule to be used, &quot;dnsbl_zone&quot; is the zone to look up IPs in, and &quot;lookuptype&quot; is the type of lookup (<b>TXT</b> or <b>A</b>). <p>Tflags 'ns' and 'a' on a corresponding body rule are recognized and have the same meaning as in the uridnsbl directive.</p> <p>&quot;subtest&quot; is a sub-test to run against the returned data. The sub-test may be in one of the following forms: m, n1-n2, or n/m, where n,n1,n2,m can be any of: decimal digits, 0x followed by up to 8 hexadecimal digits, or an IPv4 address in quad-dot form. The 'A' records (IPv4 dotted address) as returned by DNSBLs lookups are converted into a numerical form (r) and checked against the specified sub-test as follows: for a range n1-n2 the following must be true: (r &gt;= n1 &amp;&amp; r &lt;= n3); for a n/m form the following must be true: (r &amp; m) == (n &amp; m); for a single value in quad-dot form the following must be true: r == n; for a single decimal or hex form the following must be true: <br/> ((r &amp; n) != 0) &amp;&amp; ((r &amp; 0xff000000) == 0x7f000000), i.e. within 127.0.0.0/8</p> <p>Some typical examples of a sub-test are: 127.0.1.2, 127.0.1.20-127.0.1.39, 127.0.1.0/255.255.255.0, 0.0.0.16/0.0.0.16, 0x10/0x10, 16, 0x10 .</p> <p>Note that, as with &quot;uridnsbl&quot;, you must also define a body-eval rule calling check_uridnsbl() to use this.</p> <p>Example:</p>  <pre>  uridnssub   URIBL_DNSBL_4    dnsbl.example.org.   A    127.0.0.4
  uridnssub   URIBL_DNSBL_8    dnsbl.example.org.   A    8
    </pre> </dd> 
<dt>urirhsbl NAME_OF_RULE rhsbl_zone lookuptype</dt> 
<dd>Specify a RHSBL-style domain lookup. &quot;NAME_OF_RULE&quot; is the name of the rule to be used, &quot;rhsbl_zone&quot; is the zone to look up domain names in, and &quot;lookuptype&quot; is the type of lookup (<b>TXT</b> or <b>A</b>). Note that you must also define a body-eval rule calling check_uridnsbl() to use this. <p>An RHSBL zone is one where the domain name is looked up, as a string; e.g. a URI using the domain &quot;foo.com&quot; will cause a lookup of &quot;foo.com.uriblzone.net&quot;. Note that hostnames are trimmed to the domain portion in the URIBL lookup, so the domain &quot;foo.bar.com&quot; will look up &quot;bar.com.uriblzone.net&quot;, and &quot;foo.bar.co.uk&quot; will look up &quot;bar.co.uk.uriblzone.net&quot;. Using tflag &quot;notrim&quot; will force full hostname lookup, but the specific uribl must support this method.</p> <p>If an URI consists of an IP address instead of a hostname, the IP address is looked up (using the standard reversed quads method) in each &quot;rhsbl_zone&quot;.</p> <p>Example:</p>  <pre>  urirhsbl        URIBL_RHSBL    rhsbl.example.org.   TXT
    </pre> </dd> 
<dt>urirhssub NAME_OF_RULE rhsbl_zone lookuptype subtest</dt> 
<dd>Specify a RHSBL-style domain lookup with a sub-test. &quot;NAME_OF_RULE&quot; is the name of the rule to be used, &quot;rhsbl_zone&quot; is the zone to look up domain names in, and &quot;lookuptype&quot; is the type of lookup (<b>TXT</b> or <b>A</b>). <p>&quot;subtest&quot; is a sub-test to run against the returned data. The sub-test may be in one of the following forms: m, n1-n2, or n/m, where n,n1,n2,m can be any of: decimal digits, 0x followed by up to 8 hexadecimal digits, or an IPv4 address in quad-dot form. The 'A' records (IPv4 dotted address) as returned by DNSBLs lookups are converted into a numerical form (r) and checked against the specified sub-test as follows: for a range n1-n2 the following must be true: (r &gt;= n1 &amp;&amp; r &lt;= n2); for a n/m form the following must be true: (r &amp; m) == (n &amp; m); for a single value in quad-dot form the following must be true: r == n; for a single decimal or hex form the following must be true: <br/> ((r &amp; n) != 0) &amp;&amp; ((r &amp; 0xff000000) == 0x7f000000), i.e. within 127.0.0.0/8</p> <p>Some typical examples of a sub-test are: 127.0.1.2, 127.0.1.20-127.0.1.39, 127.2.3.0/255.255.255.0, 0.0.0.16/0.0.0.16, 0x10/0x10, 16, 0x10 .</p> <p>Note that, as with &quot;urirhsbl&quot;, you must also define a body-eval rule calling check_uridnsbl() to use this. Hostname to domain trimming is also done similarly.</p> <p>Example:</p>  <pre>  urirhssub   URIBL_RHSBL_4    rhsbl.example.org.   A    127.0.0.4
  urirhssub   URIBL_RHSBL_8    rhsbl.example.org.   A    8
    </pre> </dd> 
<dt>urinsrhsbl NAME_OF_RULE rhsbl_zone lookuptype</dt> 
<dd>Perform a RHSBL-style domain lookup against the contents of the NS records for each URI. In other words, a URI using the domain &quot;foo.com&quot; will cause an NS lookup to take place; assuming that domain has an NS of &quot;ns0.bar.com&quot;, that will cause a lookup of &quot;bar.com.uriblzone.net&quot;. Note that hostnames are stripped from both the domain used in the URI, and the domain in the lookup. <p>&quot;NAME_OF_RULE&quot; is the name of the rule to be used, &quot;rhsbl_zone&quot; is the zone to look up domain names in, and &quot;lookuptype&quot; is the type of lookup (<b>TXT</b> or <b>A</b>).</p> <p>Note that, as with &quot;urirhsbl&quot;, you must also define a body-eval rule calling check_uridnsbl() to use this.</p> </dd> 
<dt>urinsrhssub NAME_OF_RULE rhsbl_zone lookuptype subtest</dt> 
<dd>Specify a RHSBL-style domain-NS lookup, as above, with a sub-test. &quot;NAME_OF_RULE&quot; is the name of the rule to be used, &quot;rhsbl_zone&quot; is the zone to look up domain names in, and &quot;lookuptype&quot; is the type of lookup (<b>TXT</b> or <b>A</b>). &quot;subtest&quot; is the sub-test to run against the returned data; see &quot;urirhssub&quot;. <p>Note that, as with &quot;urirhsbl&quot;, you must also define a body-eval rule calling check_uridnsbl() to use this.</p> </dd> 
<dt>urifullnsrhsbl NAME_OF_RULE rhsbl_zone lookuptype</dt> 
<dd>Perform a RHSBL-style domain lookup against the contents of the NS records for each URI. In other words, a URI using the domain &quot;foo.com&quot; will cause an NS lookup to take place; assuming that domain has an NS of &quot;ns0.bar.com&quot;, that will cause a lookup of &quot;ns0.bar.com.uriblzone.net&quot;. <p>&quot;NAME_OF_RULE&quot; is the name of the rule to be used, &quot;rhsbl_zone&quot; is the zone to look up domain names in, and &quot;lookuptype&quot; is the type of lookup (<b>TXT</b> or <b>A</b>).</p> <p>Note that, as with &quot;urirhsbl&quot;, you must also define a body-eval rule calling check_uridnsbl() to use this.</p> </dd> 
<dt>urifullnsrhssub NAME_OF_RULE rhsbl_zone lookuptype subtest</dt> 
<dd>Specify a RHSBL-style domain-NS lookup, as above, with a sub-test. &quot;NAME_OF_RULE&quot; is the name of the rule to be used, &quot;rhsbl_zone&quot; is the zone to look up domain names in, and &quot;lookuptype&quot; is the type of lookup (<b>TXT</b> or <b>A</b>). &quot;subtest&quot; is the sub-test to run against the returned data; see &quot;urirhssub&quot;. <p>Note that, as with &quot;urirhsbl&quot;, you must also define a body-eval rule calling check_uridnsbl() to use this.</p> </dd> 
<dt>tflags NAME_OF_RULE ips_only</dt> 
<dd>Only URIs containing IP addresses as the &quot;host&quot; component will be matched against the named &quot;urirhsbl&quot;/&quot;urirhssub&quot; rule.</dd> 
<dt>tflags NAME_OF_RULE domains_only</dt> 
<dd>Only URIs containing a non-IP-address &quot;host&quot; component will be matched against the named &quot;urirhsbl&quot;/&quot;urirhssub&quot; rule.</dd> 
<dt>tflags NAME_OF_RULE ns</dt> 
<dd>The 'ns' flag may be applied to rules corresponding to uridnsbl and uridnssub directives. Host names from URLs will be mapped to their name server IP addresses (a NS lookup followed by an A lookup), which in turn will be sent to blocklists. This is a default when neither 'a' nor 'ns' flags are specified.</dd> 
<dt>tflags NAME_OF_RULE a</dt> 
<dd>The 'a' flag may be applied to rules corresponding to uridnsbl and uridnssub directives. Host names from URLs will be mapped to their IP addresses, which will be sent to blocklists. When both 'ns' and 'a' flags are specified, both queries will be performed.</dd> 
<dt>tflags NAME_OF_RULE notrim</dt> 
<dd>The full hostname component will be matched against the named &quot;urirhsbl&quot;/&quot;urirhssub&quot; rule, instead of using the trimmed domain. This works better, but the specific uribl must support this method.</dd>
</dl> <h2>ADMINISTRATOR SETTINGS</h2>
<dl> 
<dt>uridnsbl_max_domains N		(default: 20)</dt> 
<dd>The maximum number of domains to look up.</dd> 
<dt>parse_dkim_uris ( 0 / 1 )</dt> 
<dd>Include DKIM uris in lookups. This option is documented in Mail::SpamAssassin::Conf.</dd> 
<dt>uridnsbl_skip_mailto ( 0 / 1)	(default: 1)</dt> 
<dd>Skip mailto links on uris lookups.</dd>
</dl> <h2>TAGS</h2>
<p>The following tags are added to the set, available for use in reports, header fields, other plugins, etc.:</p>

<pre>  _URIHOSTS_
    Hosts extracted from URIs;
  _URIDOMAINS_
    Domains extracted from URIs;
  _URICNAMES_
    Dns CNAMEs of hosts extracted from URIs;
</pre> <h2>NOTES</h2>
<p>The &quot;uridnsbl_timeout&quot; option has been obsoleted by the &quot;rbl_timeout&quot; option. See the &quot;Mail::SpamAssassin::Conf&quot; POD for details on &quot;rbl_timeout&quot;.</p>
