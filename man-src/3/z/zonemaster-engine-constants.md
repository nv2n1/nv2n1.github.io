---
title: "Zonemaster::Engine::Constants(3)"
name: "zonemaster-engine-constants"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-constants/"
description: "Zonemaster::Engine::Constants – module holding constants used in Test modules"
---

<p>Zonemaster::Engine::Constants – module holding constants used in Test modules</p> <h2>SYNOPSIS</h2>
<pre><code>   use Zonemaster::Engine::Constants ':all';</code></pre><h2>EXPORTED GROUPS</h2>
<dl> 
<dt>all</dt> 
<dd>All exportable names.</dd> 
<dt>algo</dt> 
<dd>DNSSEC algorithms.</dd> 
<dt>cname</dt> 
<dd>CNAME records.</dd> 
<dt>name</dt> 
<dd>Label and name lengths.</dd> 
<dt>ip</dt> 
<dd>IP version constants.</dd> 
<dt>soa</dt> 
<dd>SOA values limits.</dd> 
<dt>misc</dt> 
<dd>Other, uncategorized export names, e.g. UDP payload limit and minimum number of name servers per zone.</dd> 
<dt>addresses</dt> 
<dd>Address classes for IPv4 and IPv6.</dd>
</dl> <h2>EXPORTED NAMES</h2>
<ul> <li>$ALGO_STATUS_DEPRECATED</li> <li>$ALGO_STATUS_PRIVATE</li> <li>$ALGO_STATUS_RESERVED</li> <li>$ALGO_STATUS_UNASSIGNED</li> <li>$ALGO_STATUS_OTHER</li> <li>$ALGO_STATUS_NOT_RECOMMENDED</li> <li>$ALGO_STATUS_NOT_ZONE_SIGN</li> <li>$BLACKLISTING_ENABLED <p>A boolean, used to enable the name server blacklisting mechanism.</p> </li> <li>$CNAME_MAX_CHAIN_LENGTH <p>An integer, used to define the maximum length of a CNAME chain when doing consecutive recursive lookups.</p> </li> <li>$CNAME_MAX_RECORDS <p>An integer, used to define the maximum number of CNAME records in a response.</p> </li> <li>$DURATION_5_MINUTES_IN_SECONDS</li> <li>$DURATION_1_HOUR_IN_SECONDS</li> <li>$DURATION_4_HOURS_IN_SECONDS</li> <li>$DURATION_12_HOURS_IN_SECONDS</li> <li>$DURATION_1_DAY_IN_SECONDS</li> <li>$DURATION_1_WEEK_IN_SECONDS</li> <li>$DURATION_180_DAYS_IN_SECONDS</li> <li>$FQDN_MAX_LENGTH</li> <li>$LABEL_MAX_LENGTH</li> <li>$IP_VERSION_4</li> <li>$IP_VERSION_6</li> <li>$SERIAL_BITS <p>An integer, used to define the size of the serial number space, as defined in RFC1982, section 2.</p> </li> <li>$SERIAL_MAX_VARIATION</li> <li>$MINIMUM_NUMBER_OF_NAMESERVERS</li> <li>$UDP_PAYLOAD_LIMIT</li> <li>$EDNS_UDP_PAYLOAD_DEFAULT <p>An integer, used to define the EDNS0 UDP packet size in non-DNSSEC EDNS queries.</p> </li> <li>$EDNS_UDP_PAYLOAD_COMMON_LIMIT</li> <li>$EDNS_UDP_PAYLOAD_DNSSEC_DEFAULT <p>An integer, used to define the EDNS0 UDP packet size in DNSSEC queries.</p> </li> <li>@IPV4_SPECIAL_ADDRESSES</li> <li>@IPV6_SPECIAL_ADDRESSES</li>
</ul> <h2>METHODS</h2>
<dl> 
<dt><b>_extract_iana_ip_blocks()</b></dt> 
<dd> <pre>    my @array = _extract_iana_ip_blocks( $ip_version );
    </pre> <p>Internal method that is used to extract IP blocks details from IANA files for a given IP version (i.e. 4 or 6).</p> <p>Takes an integer (IP version).</p> <p>Returns a list of hashes - the keys of which are &quot;ip&quot; (Net::IP::XS object), &quot;name&quot; (string), &quot;reference&quot; (string) and &quot;globally_reachable&quot; (string).</p> </dd>
</dl>
