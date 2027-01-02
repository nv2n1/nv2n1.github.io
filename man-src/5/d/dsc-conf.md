---
title: "dsc.conf(5)"
name: "dsc-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dsc-conf/"
description: "dsc.conf – Configuration for the DNS Statistics Collector"
---

<p>dsc.conf – Configuration for the DNS Statistics Collector</p> <h2>DESCRIPTION</h2>
<p>The file <i>dsc.conf</i> contains defaults for the program <b>dsc(1) .</b> Each line is a configuration option and may have arguments in the form <i>option value;</i>. Comment lines must have a hash sign (#) in the first column.</p>
<p>Since <b>dsc(1)</b> version 2.2.0, a configuration line may not be divided with CR/LF and quoted characters are not understood (\quote).</p> <h2>CONFIGURATION</h2>
<dl> 
<dt><b>local_address</b> IP [ MASK / BITS ] ;</dt> 
<dd>Specifies the DNS server's local IP address with an optional mask/bits for local networks. It is used to determine the direction of an IP packet: sending, receiving, or other. You may specify multiple local addresses by repeating the <b>local_address</b> line any number of times.</dd> 
<dt><b>run_dir</b> PATH ;</dt> 
<dd>A directory that will become <i>dsc</i> current directory after it starts. Output files will be written here, as will any core dumps.</dd> 
<dt><b>minfree_bytes</b> BYTES ;</dt> 
<dd>If the filesystem where <i>dsc</i> writes its output files does not have at least this much free space, then <i>dsc</i> will not write the files. This prevents <i>dsc</i> from filling up the filesystem. The files that would have been written are simply lost and cannot be recovered. Output files will be written again when the filesystem has the necessary free space.</dd> 
<dt><b>pid_file</b> &quot; FILE &quot; ;</dt> 
<dd>The file where <i>dsc</i> will store its process id.</dd> 
<dt><b>bpf_program</b> &quot; RULE &quot; ;</dt> 
<dd>A Berkeley Packet Filter program string. You may use this to further restrict the traffic seen but note that <i>dsc</i> currently has one indexer that looks at all IP packets. If you specify something like <b>udp port 53</b> that indexer will not work. <p>However, if you want to monitor multiple DNS servers with separate <i>dsc</i> instances on one collector box, then you may need to use <b>bpf_program</b> to make sure that each <i>dsc</i> process sees only the traffic it should see.</p> <p>Note that this directive must go before the <b>interface</b> directive because <i>dsc</i> makes only one pass through the configuration file and the BPF filter is set when the interface is initialized.</p> </dd> 
<dt><b>dns_port</b> NUMBER ;</dt> 
<dd><i>dsc</i> will only parse traffic coming to or leaving the DNS port (default 53), this option lets you control which port that is in case it's not standard.</dd> 
<dt><b>pcap_buffer_size</b> NUMBER ;</dt> 
<dd>Set the buffer size (in bytes) for pcap, increasing this may help if you see dropped packets by the kernel but increasing it too much may have other side effects. <p>Note that this directive must go before the <b>interface</b> directive because <i>dsc</i> makes only one pass through the configuration file and the pcap buffer size is set when the interface is initialized.</p> </dd> 
<dt><b>pcap_thread_timeout</b> MILLISECONDS ;</dt> 
<dd>Set the internal timeout pcap-thread uses when waiting for packets, the default is 100 ms. <p>Note that this directive must go before the <b>interface</b> directive.</p> </dd> 
<dt><b>drop_ip_fragments</b> ;</dt> 
<dd>Drop all packets that are fragments. <p>Note that this directive must go before the <b>interface</b> directive.</p> </dd> 
<dt><b>interface</b> IFACE | FILE ;</dt> 
<dd>The interface name to sniff packets from or a pcap file to read packets from. You may specify multiple interfaces by repeating the <b>interface</b> line any number of times. <p>Under Linux (kernel v2.2+) libpcap can use an &quot;any&quot; interface which will include any interfaces the host has but these interfaces will not be put into promiscuous mode which may prevent capturing traffic that is not directly related to the host.</p> </dd> 
<dt><b>dnstap_file</b> FILE ;</dt> 
 
<dt><b>dnstap_unixsock</b> FILE [ USER ][ :GROUP ] [ UMASK ] ;</dt> 
 
<dt><b>dnstap_tcp</b> IP PORT ;</dt> 
 
<dt><b>dnstap_udp</b> IP PORT ;</dt> 
<dd>Specify DNSTAP input from a file, UNIX socket, UDP or TCP connections (dsc will listen for incoming connections). This type of input is delivered directly from the DNS software itself as encapsulated DNS packets as seen or as made by the software. See <a href="https://dnstap.info">https://dnstap.info</a> for more information about DNSTAP. <p>For UNIX sockets there are additional optional options to control access to it. The user and group access are specified together as strings (USER:GROUP), separated with a colon if a group is specified. The file permissions are controlled by a file mode creation mask (UMASK, must being with 0) which is set temporarily during socket creation. It is not necessary to specify all options, you can specify only USER, only :GROUP or only UMASK.</p> <p>Example below shows how to give read and write access to somegroup, remove permissions for others and how the resulting socket file permissions would be:</p>  <pre>  dnstap_unixsock /path/to/file.sock :somegroup 0007;
  srwxrwx--- 1 root somegroup    0 Date dd HH:MM /path/to/file.sock
    </pre> <p>NOTE:</p> </dd>
</dl> <dl> 
<dt>-</dt> 
<dd>Only one DNSTAP input can be specified at a time currently.</dd> 
<dt>-</dt> 
<dd>Configuration needs to match that of the DNS software.</dd>
</dl> <dl> 
<dt><b>dnstap_network</b> IPV4 IPV6 PORT ;</dt> 
<dd>Specify DNSTAP network information. <p>Per DNSTAP specification, some information may be not included such as receiver or sender of DNS. To be able to produce statistics, <i>dsc</i> needs to know what to put in place when that information is missing. This is configured by <i>dnstap_network</i> and should be the primary IP addresses and port of the DNS software.</p> <p>Default values are <b>127.0.0.1 ::1 53</b>.</p> </dd> 
<dt><b>qname_filter</b> NAME FILTER ;</dt> 
<dd>This directive allows you to define custom filters to match query names in DNS messages. Please see section QNAME FILTERS for more information.</dd> 
<dt><b>datasets</b> NAME TYPE LABEL:FIRST LABEL:SECOND FILTERS [ PARAMETERS ] ;</dt> 
<dd>This directive is the heart of <b>dsc</b>. However, it is also the most complex (see section DATASETS). <p>See section EXAMPLE for a set of defined good datasets which is also installed as <b>dsc.conf.sample</b>.</p> </dd> 
<dt><b>bpf_vlan_tag_byte_order</b> TYPE ;</dt> 
<dd><i>dsc</i> knows about VLAN tags. Some operating systems (FreeBSD-4.x) have a bug whereby the VLAN tag id is byte-swapped. Valid values for this directive are <b>host</b> and <b>net</b> (the default). Set this to <b>host</b> if you suspect your operating system has the VLAN tag byte order bug.</dd> 
<dt><b>match_vlan</b> ID [ ID ... ] ;</dt> 
<dd>A white-space separated list of VLAN identifiers. If set, only the packets belonging to these VLANs are analyzed.</dd> 
<dt><b>statistics_interval</b> SECONDS ;</dt> 
<dd>Specify how often <b>dsc</b> should write statistics, default to 60 seconds.</dd> 
<dt><b>no_wait_interval</b> ;</dt> 
<dd>Do not wait on interval sync to start capturing, normally DSC will sleep for time() % statistics_interval to align with the minute (as was the default interval before) but now if you change the interval to more then a minute you can use with option to begin capture right away.</dd> 
<dt><b>output_format</b> FORMAT ;</dt> 
<dd>Specify the output format. You may specify multiple formats by repeating the <b>output_format</b> line any number of times. Default output format is XML, see section DATA FORMATS and FILE NAMING CONVENTIONS.</dd> 
<dt><b>output_user</b> USER ;</dt> 
<dd>Specify which user should own the output file, default to the user running <i>dsc</i>.</dd> 
<dt><b>output_group</b> GROUP ;</dt> 
<dd>Specify which group should own the output file, default to the group of the user running <i>dsc</i>.</dd> 
<dt><b>output_mod</b> FILE_MODE_BITS ;</dt> 
<dd>Specify the file mode bits (in octal) for the output file permissions, default to 0664.</dd> 
<dt><b>dump_reports_on_exit</b> ;</dt> 
<dd>Dump any remaining report before exiting. <p>NOTE: Timing in the data files will be off!</p> </dd> 
<dt><b>geoip_v4_dat</b> &quot; FILE &quot; [ OPTION ... ] ;</dt> 
<dd>Specify the GeoIP dat file to open for IPv4 country lookup, see section GEOIP for options.</dd> 
<dt><b>geoip_v6_dat</b> &quot; FILE &quot; [ OPTION ... ] ;</dt> 
<dd>Specify the GeoIP dat file to open for IPv6 country lookup, see section GEOIP for options.</dd> 
<dt><b>geoip_asn_v4_dat</b> &quot; FILE &quot; [ OPTION ... ] ;</dt> 
<dd>Specify the GeoIP dat file to open for IPv4 AS number lookup, see section GEOIP for options.</dd> 
<dt><b>geoip_asn_v6_dat</b> &quot; FILE &quot; [ OPTION ... ] ;</dt> 
<dd>Specify the GeoIP dat file to open for IPv6 AS number lookup, see section GEOIP for options.</dd> 
<dt><b>asn_indexer_backend</b> BACKEND ;</dt> 
<dd>Specify what backend to use for the ASN indexer, either &quot;geoip&quot; for GeoIP Legacy or &quot;maxminddb&quot; for MaxMind DB (GeoIP2).</dd> 
<dt><b>country_indexer_backend</b> BACKEND ;</dt> 
<dd>Specify what backend to use for the country indexer, either &quot;geoip&quot; for GeoIP Legacy or &quot;maxminddb&quot; for MaxMind DB (GeoIP2).</dd> 
<dt><b>maxminddb_asn</b> &quot; FILE &quot; ;</dt> 
<dd>Specify the MaxMind DB file to use for ASN lookups.</dd> 
<dt><b>maxminddb_country</b> &quot; FILE &quot; ;</dt> 
<dd>Specify the MaxMind DB file to use for country lookups.</dd> 
<dt><b>client_v4_mask</b> NETMASK ;</dt> 
<dd>Set the IPv4 MASK for client_subnet INDEXERS.</dd> 
<dt><b>client_v6_mask</b> NETMASK ;</dt> 
<dd>Set the IPv6 MASK for client_subnet INDEXERS.</dd> 
<dt><b>response_time_mode</b> MODE ;</dt> 
<dd>Set the output MODE of the response time indexer:</dd>
</dl> <dl> 
<dt><b>bucket</b></dt> 
<dd>Count response time in buckets of microseconds, see <b>response_time_bucket_size</b> for setting the size of the buckets.</dd> 
<dt><b>log10</b></dt> 
<dd>Count response time in logarithmic scale with base 10.</dd> 
<dt><b>log2</b></dt> 
<dd>Count response time in logarithmic scale with base 2.</dd>
</dl> <dl> 
<dt><b>response_time_max_queries</b> NUMBER ;</dt> 
<dd>Set the maximum number of queries to keep track of.</dd> 
<dt><b>response_time_full_mode</b> MODE ;</dt> 
<dd>If the number of queries tracked exceeds <b>response_time_max_queries</b> the MODE will control how to handle it:</dd>
</dl> <dl> 
<dt><b>drop_query</b></dt> 
<dd>Drop the incoming query.</dd> 
<dt><b>drop_oldest</b></dt> 
<dd>Drop the oldest query being tracked and accept the incoming one.</dd>
</dl> <dl> 
<dt><b>response_time_max_seconds</b> SECONDS ;</dt> 
<dd>Set the maximum seconds to keep a query but a query can still be matched to a response while being outside this limit, see <b>response_time_max_sec_mode</b> on how to handle those situations.</dd> 
<dt><b>response_time_max_sec_mode</b> MODE ;</dt> 
<dd>Control how to handle queries and responses which are match successfully but exceeds <b>response_time_max_seconds</b>:</dd>
</dl> <dl> 
<dt><b>ceil</b></dt> 
<dd>The query will be counted as successful but the time it took will be the maximum seconds (think ceiling, or ceil()).</dd> 
<dt><b>timed_out</b></dt> 
<dd>The query will be counted as timed out.</dd>
</dl> <dl> 
<dt><b>response_time_bucket_size</b> SIZE ;</dt> 
<dd>Control the size of bucket (microseconds) in bucket mode.</dd> 
<dt><b>knowntlds_file</b> FILE ;</dt> 
<dd>Load known TLDs from FILE, this should be or have the same format as <i>https://data.iana.org/TLD/tlds-alpha-by-domain.txt</i>.</dd> 
<dt><b>tld_list</b> FILE ;</dt> 
<dd>This option changes what DSC considers a TLD (similar to Public Suffix List) and affects any indexers that gathers statistics on TLDs, such as the <i>tld</i>, <i>second_ld</i> and <i>third_ld</i> indexers. The file format is simply one line per suffix and supports commenting out lines with <b>#</b>. You can use <b>dsc-psl-convert</b> to convert the Public Suffix List to this format, see <i>dsc-psl-convert</i>(5) for more information and examples on how to setup.</dd>
</dl> <h2>DATASETS</h2>
<p>A <b>dataset</b> is a 2-D array of counters. For example, you might have a dataset with “Query Type” along one dimension and “Query Name Length” on the other. The result is a table that shows the distribution of query name lengths for each query type.</p>
<p>A dataset has the following format:</p>
<p><b>datasets</b> NAME TYPE LABEL:FIRST LABEL:SECOND FILTERS [ PARAMETERS ] ;</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The name of the dataset, this must be unique and is used in the filename for the output files.</dd> 
<dt><b>TYPE</b></dt> 
<dd>The protocol layer, available layers are: <pre>    ip
    dns</pre> </dd> 
<dt><b>LABEL</b></dt> 
<dd>The label of the dimensions.</dd> 
<dt><b>FIRST</b></dt> 
<dd>The indexer for the first dimension, see INDEXERS sections.</dd> 
<dt><b>SECOND</b></dt> 
<dd>The indexer for the second dimension, see INDEXERS sections.</dd> 
<dt><b>FILTERS</b></dt> 
<dd>One or more filters, see FILTERS sections.</dd> 
<dt><b>PARAMETERS</b></dt> 
<dd>Zero or more parameters, see section PARAMETERS.</dd>
</dl> <h2>INDEXERS AND FILTERS</h2>
<p>An <i>indexer</i> is simply a function that transforms the attributes of an IP/DNS message into an array index. For some attributes the transformation is straightforward. For example, the “Query Type” indexer simply extracts the query type value from a DNS message and uses this 16-bit value as the array index.</p>
<p>Other attributes are slightly more complicated. For example, the “TLD” indexer extracts the TLD of the QNAME field of a DNS message and maps it to an integer. The indexer maintains a simple internal table of TLD-to-integer mappings. The actual integer values are unimportant because the TLD strings, not the integers, appear in the resulting data.</p>
<p>When you specify an indexer on a <b>dataset</b> line, you must provide both the name of the indexer and a label. The Label appears as an attribute in the output.</p>
<p>For example the following line:</p>

<pre>    dataset the_dataset dns Foo:foo Bar:bar queries-only;</pre>
<p>Would produce the following XML output:</p>

<pre>    &lt;array name=&quot;the_dataset&quot; dimensions=&quot;2&quot; start_time=&quot;1091663940&quot; ...
      &lt;dimension number=&quot;1&quot; type=&quot;Foo&quot;/&gt;
      &lt;dimension number=&quot;2&quot; type=&quot;Bar&quot;/&gt;
      &lt;data&gt;
        &lt;Foo val=&quot;1&quot;&gt;
          &lt;Bar val=&quot;0&quot; count=&quot;4&quot;/&gt;
          ...
          &lt;Bar val=&quot;100&quot; count=&quot;41&quot;/&gt;
        &lt;/Foo&gt;
        &lt;Foo val=&quot;2&quot;&gt;
          ...
        &lt;/Foo&gt;
      &lt;/data&gt;
    &lt;/array&gt;</pre> <h2>IP INDEXERS</h2>
<p><i>dsc</i> includes only minimal support for collecting IP-layer stats. Mostly we are interested in finding out the mix of IP protocols received by the DNS server. It can also show us if/when the DNS server is the subject of denial-of-service attack.</p>
<dl> 
<dt><b>ip_direction</b></dt> 
<dd>One of three values: <b>sent</b>, <b>recv</b> or <b>else</b>. Direction is determined based on the setting for <b>local_address</b> in the configuration file.</dd> 
<dt><b>ip_proto</b></dt> 
<dd>The IP protocol type, e.g.: <b>tcp</b>, <b>udp</b> or <b>icmp</b>. Note that the <b>bpf_program</b> setting affects all traffic seen. If the program contains the word “udp” then you won't see any counts for non-UDP traffic.</dd> 
<dt><b>ip_version</b></dt> 
<dd>The IP version number, e.g.: <b>4</b> or <b>6</b>. Can be used to compare how much traffic comes in via IPv6 compared to IPv4.</dd>
</dl> <h2>IP FILTERS</h2>
<p>Currently there is only one IP protocol filter: <b>any</b>. It includes all received packets.</p> <h2>DNS INDEXERS</h2>
<dl> 
<dt><b>certain_qnames</b></dt> 
<dd>This indexer isolates the two most popular query names seen by DNS root servers: <i>localhost</i> and <i>[a--m].root-servers.net</i>.</dd> 
<dt><b>client_subnet</b></dt> 
<dd>Groups DNS messages together by the subnet of the client's IP address. The subnet is masked by /24 for IPv4 and by /96 for IPv6. We use this to make datasets with large, diverse client populations more manageable and to provide a small amount of privacy and anonymization.</dd> 
<dt><b>client</b></dt> 
<dd>The IP (v4 and v6) address of the DNS client.</dd> 
<dt><b>server</b></dt> 
<dd>The IP (v4 and v6) address of the DNS server.</dd> 
<dt><b>country</b></dt> 
<dd>The country code of the IP (v4 and v6), see section GEOIP.</dd> 
<dt><b>asn</b></dt> 
<dd>The AS (autonomous system) number of the IP (v4 and v6), see section GEOIP.</dd> 
<dt><b>do_bit</b></dt> 
<dd>This indexer has only two values: 0 or 1. It indicates whether or not the “DO” bit is set in a DNS query. According to RFC 2335: <i>Setting the DO bit to one in a query indicates</i> <i>to the server that the resolver is able to accept DNSSEC security RRs.</i></dd> 
<dt><b>edns_version</b></dt> 
<dd>The EDNS version number, if any, in a DNS query. EDNS Version 0 is documented in RFC 2671.</dd> 
<dt><b>edns_bufsiz</b></dt> 
<dd>The EDNS buffer size per 512 chunks (0-511, 512-1023 etc).</dd> 
<dt><b>edns_cookie</b></dt> 
<dd>Indicates whether or not a EDNS(0) Cookie (RFC7873) was present with &quot;yes&quot; or &quot;no&quot;.</dd> 
<dt><b>edns_cookie_len</b></dt> 
<dd>The combined length of the EDNS(0) client and server cookies.</dd> 
<dt><b>edns_cookie_client</b></dt> 
<dd>The EDNS(0) Client Cookie bytes as a hexadecimal string.</dd> 
<dt><b>edns_cookie_server</b></dt> 
<dd>The EDNS(0) Server Cookie bytes as a hexadecimal string.</dd> 
<dt><b>edns_ecs</b></dt> 
<dd>Indicates whether or not a EDNS(0) Client Subnet (RFC7871) was present with &quot;yes&quot; or &quot;no&quot;.</dd> 
<dt><b>edns_ecs_family</b></dt> 
<dd>The EDNS(0) Client Subnet address family.</dd> 
<dt><b>edns_ecs_source_prefix</b></dt> 
<dd>The EDNS(0) Client Subnet source prefix-length.</dd> 
<dt><b>edns_ecs_scope_prefix</b></dt> 
<dd>The EDNS(0) Client Subnet scope prefix-length.</dd> 
<dt><b>edns_ecs_address</b></dt> 
<dd>The EDNS(0) Client Subnet address bytes as a hexadecimal string.</dd> 
<dt><b>edns_ecs_subnet</b></dt> 
<dd>The EDNS(0) Client Subnet address as an IPv4/IPv6 textual address.</dd> 
<dt><b>edns_ede</b></dt> 
<dd>Indicates whether or not a EDNS(0) Extended DNS Errors (RFC8914) was present with &quot;yes&quot; or &quot;no&quot;.</dd> 
<dt><b>edns_ede_code</b></dt> 
<dd>The EDNS(0) Extended DNS Errors code.</dd> 
<dt><b>edns_ede_textlen</b></dt> 
<dd>The length of the EDNS(0) Extended DNS Errors extra-text.</dd> 
<dt><b>edns_ede_text</b></dt> 
<dd>The EDNS(0) Extended DNS Errors extra-text.</dd> 
<dt><b>edns_nsid</b></dt> 
<dd>Indicates whether or not a EDNS(0) DNS Name Server Identifier (RFC5001) was present with &quot;yes&quot; or &quot;no&quot;.</dd> 
<dt><b>edns_nsid_len</b></dt> 
<dd>The length of the EDNS(0) DNS Name Server Identifier (NSID).</dd> 
<dt><b>edns_nsid_data</b></dt> 
<dd>The EDNS(0) DNS Name Server Identifier (NSID) bytes as a hexadecimal string.</dd> 
<dt><b>edns_nsid_text</b></dt> 
<dd>The EDNS(0) DNS Name Server Identifier (NSID) as a string of printable characters. Unprintable characters are replaced with &quot;.&quot;.</dd> 
<dt><b>idn_qname</b></dt> 
<dd>This indexer has only two values: 0 or 1. It returns 1 when the first QNAME in the DNS message question section is an internationalized domain name (i.e., containing non-ASCII characters). Such QNAMEs begin with the string <i>xn--</i>. This convention is documented in RFC 3490.</dd> 
<dt><b>msglen</b></dt> 
<dd>The overall length (size) of the DNS message.</dd> 
<dt><b>null</b></dt> 
<dd>A “no-op” indexer that always returns the same value. This can be used to effectively turn the 2-D table into a 1-D array.</dd> 
<dt><b>opcode</b></dt> 
<dd>The DNS message opcode is a four-bit field. QUERY is the most common opcode. Additional currently defined opcodes include: IQUERY, STATUS, NOTIFY, and UPDATE.</dd> 
<dt><b>qclass</b></dt> 
<dd>The DNS message query class (QCLASS) is a 16-bit value. IN is the most common query class. Additional currently defined query class values include: CHAOS, HS, NONE, and ANY.</dd> 
<dt><b>qname</b></dt> 
<dd>The full QNAME string from the first (and usually only) QNAME in the question section of a DNS message.</dd> 
<dt><b>qnamelen</b></dt> 
<dd>The length of the first (and usually only) QNAME in a DNS message question section. Note this is the “expanded” length if the message happens to take advantage of DNS message “compression”.</dd> 
<dt><b>label_count</b></dt> 
<dd>The number of labels (between &quot;.&quot; dots) in the first (and usually only) QNAME in a DNS message question section. Note that a value of 0 (zero) means DNS root (.).</dd> 
<dt><b>qtype</b></dt> 
<dd>The query type (QTYPE) for the first QNAME in the DNS message question section. Well-known query types include: A, AAAA, A6, CNAME, PTR, MX, NS, SOA, and ANY.</dd> 
<dt><b>query_classification</b></dt> 
<dd>A stateless classification of “bogus” queries:</dd>
</dl> <dl> 
<dt>non-auth-tld</dt> 
<dd>When the TLD is not one of the IANA-approved TLDs.</dd> 
<dt>root-servers.net</dt> 
<dd>A query for a root server IP address.</dd> 
<dt>localhost</dt> 
<dd>A query for the localhost IP address.</dd> 
<dt>a-for-root</dt> 
<dd>An “A” query for the DNS root (.).</dd> 
<dt>a-for-a</dt> 
<dd>An “A” query for an IPv4 address.</dd> 
<dt>rfc1918-ptr</dt> 
<dd>A PTR query for an RFC 1918 address.</dd> 
<dt>funny-class</dt> 
<dd>A query with an unknown/undefined query class, based on IANA DNS parameters.</dd> 
<dt>funny-qtype</dt> 
<dd>A query with an unknown/undefined query type, based on IANA DNS parameters.</dd> 
<dt>src-port-zero</dt> 
<dd>When the UDP message's source port equals zero.</dd> 
<dt>malformed</dt> 
<dd>A malformed DNS message that could not be entirely parsed.</dd>
</dl> <dl> 
<dt><b>rcode</b></dt> 
<dd>The RCODE value in a DNS response. The most common response codes are 0 (NO ERROR) and 3 (NXDOMAIN).</dd> 
<dt><b>rd_bit</b></dt> 
<dd>This indexer returns 1 if the RD (recursion desired) bit is set in the query. Usually only stub resolvers set the RD bit. Usually authoritative servers do not offer recursion to their clients.</dd> 
<dt><b>tc_bit</b></dt> 
<dd>This indexer returns 1 if the TC (truncated) bit is set (in a response). An authoritative server sets the TC bit when the entire response won't fit into a UDP message.</dd> 
<dt><b>tld</b></dt> 
<dd>The TLD of the first QNAME in a DNS message's question section.</dd> 
<dt><b>second_ld</b></dt> 
<dd>The Second LD of the first QNAME in a DNS message's question section.</dd> 
<dt><b>third_ld</b></dt> 
<dd>The Third LD of the first QNAME in a DNS message's question section.</dd> 
<dt><b>transport</b></dt> 
<dd>Indicates whether the DNS message is carried via UDP or TCP.</dd> 
<dt><b>dns_ip_version</b></dt> 
<dd>The IP version number that carried the DNS message.</dd> 
<dt><b>dns_source_port</b></dt> 
<dd>The source port of the DNS message.</dd> 
<dt><b>dns_sport_range</b></dt> 
<dd>The source port of the DNS message per 1024 chunks (0-1023, 1024-2047 etc).</dd> 
<dt><b>qr_aa_bits</b></dt> 
<dd>The &quot;qr_aa_bits&quot; dataset may be useful when <b>dsc</b> is monitoring an authoritative name server. This dataset counts the number of DNS messages received with each combination of QR,AA bits. Normally the authoritative name server should *receive* only *queries*. If the name server is the target of a DNS reflection attack, it will probably receive DNS *responses* which have the QR bit set.</dd> 
<dt><b>response_time</b></dt> 
<dd>An indexer to track queries and return the response time in buckets along with other state buckets for timeouts, missing queries (received a response but have never seen the query), dropped queries (due to memory limitations) and internal errors. Queries are matched against responses by checking (in this order) the DNS ID, the IP version and protocol, client IP, client port, server IP and last server port. There are a few configuration options to control how response time statistics are gathered and handled, please see CONFIGURATION. NOTE: Only one instance of this indexer can be used in a dataset, this is due to the state to stores and the design of DSC.</dd> 
<dt><b>encryption</b></dt> 
<dd>Indicates whether the DNS message was carried over an encrypted connection or not, and if so over which. For example &quot;unencrypted&quot;, &quot;dot&quot; (DNS-over-TLS), &quot;doh&quot; (DNS-over-HTTPS). This information is only available via DNSTAP and if supported by the software generating it.</dd>
</dl> <h2>DNS FILTERS</h2>
<p>You must specify one or more of the following filters (separated by commas) on the <b>dataset</b> line. Note that multiple filters are <i>AND</i>ed together. That is, they narrow the input stream, rather than broaden it.</p>
<dl> 
<dt><b>any</b></dt> 
<dd>The no-op filter, counts all messages.</dd> 
<dt><b>queries-only</b></dt> 
<dd>Count only DNS query messages. A query is a DNS message where the QR bit is set to 0.</dd> 
<dt><b>replies-only</b></dt> 
<dd>Count only DNS response messages. A response is a DNS message where the QR bit is set to 1.</dd> 
<dt><b>nxdomains-only</b></dt> 
<dd>Count only NXDOMAIN responses.</dd> 
<dt><b>popular-qtypes</b></dt> 
<dd>Count only DNS messages where the query type is one of: A, NS, CNAME, SOA, PTR, MX, AAAA, A6, ANY.</dd> 
<dt><b>idn-only</b></dt> 
<dd>Count only DNS messages where the query name is in the internationalized domain name format.</dd> 
<dt><b>aaaa-or-a6-only</b></dt> 
<dd>Count only DNS messages where the query type is AAAA or A6.</dd> 
<dt><b>root-servers-net-only</b></dt> 
<dd>Count only DNS messages where the query name is within the <i>root-servers.net</i> domain.</dd> 
<dt><b>chaos-class</b></dt> 
<dd>Counts only DNS messages where QCLASS is equal to CHAOS (3). The CHAOS class is generally used for only the special <i>hostname.bind</i> and <i>version.bind</i> queries.</dd> 
<dt><b>priming-query</b></dt> 
<dd>Count only DNS messages where the query type is NS and QNAME is “.”.</dd> 
<dt><b>servfail-only</b></dt> 
<dd>Count only SERVFAIL responses.</dd> 
<dt><b>authentic-data-only</b></dt> 
<dd>Count only DNS messages with the AD bit is set.</dd> 
<dt><b>edns0-only</b></dt> 
<dd>Count only DNS messages with EDNS(0) options.</dd> 
<dt><b>edns0-cookie-only</b></dt> 
<dd>Count only DNS messages with EDNS(0) Cookie option.</dd> 
<dt><b>edns0-nsid-only</b></dt> 
<dd>Count only DNS messages with EDNS(0) DNS Name Server Identifier option.</dd> 
<dt><b>edns0-ede-only</b></dt> 
<dd>Count only DNS messages with EDNS(0) Extended DNS Errors option.</dd> 
<dt><b>edns0-ecs-only</b></dt> 
<dd>Count only DNS messages with EDNS(0) Client Subnet option.</dd>
</dl> <h2>QNAME FILTERS</h2>
<p>Defines a custom QNAME-based filter for DNS messages. If you refer to this named filter on a dataset line, then only queries or replies for matching QNAMEs will be counted. The QNAME argument is a regular expression. For example:</p>

<pre>    qname_filter WWW-Only ^www. ;
    dataset qtype dns All:null Qtype:qtype queries-only,WWW-Only ;</pre> <h2>PARAMETERS</h2>
<p><i>dsc</i> currently supports the following optional parameters:</p>
<dl> 
<dt><b>min-count</b>=NN</dt> 
<dd>Cells with counts less than <b>NN</b> are not included in the output. Instead, they are aggregated into the special values <i>-:SKIPPED:-</i> and <i>-:SKIPPED_SUM:-</i>. This helps reduce the size of datasets with a large number of small counts.</dd> 
<dt><b>max-cells</b>=NN</dt> 
<dd>A different, perhaps better, way of limiting the size of a dataset. Instead of trying to determine an appropriate <b>min-count</b> value in advance, <b>max-cells</b> allows you put a limit on the number of cells to include for the second dataset dimension. If the dataset has 9 possible first-dimension values, and you specify a <b>max-cell</b> count of 100, then the dataset will not have more than 900 total values. The cell values are sorted and the top <b>max-cell</b> values are output. Values that fall below the limit are aggregated into the special <i>-:SKIPPED:-</i> and <i>-:SKIPPED_SUM:-</i> entries.</dd>
</dl> <h2>FILE NAMING CONVENTIONS</h2>
<p>The filename is in the format:</p>
<pre>    ${timestamp}.dscdata.${format}</pre>
<p>For example:</p>
<pre>    1154649660.dscdata.xml</pre> <h2>DATA FORMATS</h2>
<dl> 
<dt><b>XML</b></dt> 
<dd>A dataset XML file has the following structure:</dd>
</dl>

<pre>&lt;array name=&quot;dataset-name&quot; dimensions=&quot;2&quot; start_time=&quot;unix-seconds&quot;
        stop_time=&quot;unix-seconds&quot;&gt;
  &lt;dimension number=&quot;1&quot; type=&quot;Label1&quot;/&gt;
  &lt;dimension number=&quot;2&quot; type=&quot;Label2&quot;/&gt;
  &lt;data&gt;
    &lt;Label1 val=&quot;D1-V1&quot;&gt;
      &lt;Label2 val=&quot;D2-V1&quot; count=&quot;N1&quot;/&gt;
      &lt;Label2 val=&quot;D2-V2&quot; count=&quot;N2&quot;/&gt;
      &lt;Label2 val=&quot;D2-V3&quot; count=&quot;N3&quot;/&gt;
    &lt;/Label1&gt;
    &lt;Label1 val=&quot;D1-V2&quot;&gt;
      &lt;Label2 val=&quot;D2-V1&quot; count=&quot;N1&quot;/&gt;
      &lt;Label2 val=&quot;D2-V2&quot; count=&quot;N2&quot;/&gt;
      &lt;Label2 val=&quot;D2-V3&quot; count=&quot;N3&quot;/&gt;
    &lt;/Label1&gt;
  &lt;/data&gt;
&lt;/array&gt;</pre>
<dl> 
<dt><b>JSON</b></dt> 
<dd>A dataset JSON file has the following structure:</dd>
</dl>

<pre>{
  &quot;name&quot;: &quot;dataset-name&quot;,
  &quot;start_time&quot;: unix-seconds,
  &quot;stop_time&quot;: unix-seconds,
  &quot;dimensions&quot;: [ &quot;Label1&quot;, &quot;Label2&quot; ],
  &quot;data&quot;: [
    {
      &quot;Label1&quot;: &quot;D1-V1&quot;,
      &quot;Label2&quot;: [
        { &quot;val&quot;: &quot;D2-V1&quot;, &quot;count&quot;: N1 },
        { &quot;val&quot;: &quot;D2-V2&quot;, &quot;count&quot;: N2 },
        { &quot;val&quot;: &quot;D2-V3&quot;, &quot;count&quot;: N3 }
      ]
    },
    {
      &quot;Label1&quot;: &quot;D1-V2-base64&quot;,
      &quot;base64&quot;: true,
      &quot;Label2&quot;: [
        { &quot;val&quot;: &quot;D2-V1&quot;, &quot;count&quot;: N1 },
        { &quot;val&quot;: &quot;D2-V2-base64&quot;, &quot;base64&quot;: true, &quot;count&quot;: N2 },
        { &quot;val&quot;: &quot;D2-V3&quot;, &quot;count&quot;: N3 }
      ]
    }
  ]
}</pre>
<p><b>dataset-name</b>, <b>Label1</b>, and <b>Label2</b> come from the dataset definition.</p>
<p>The <b>start_time</b> and <b>stop_time</b> attributes are given in Unix seconds. They are normally 60-seconds apart. <i>dsc</i> usually starts a new measurement interval on 60 second boundaries. That is:</p>

<pre>    stop_time mod{60} == 0</pre>
<p>The <b>Label1</b> attributes (<i>D1-V1</i>, <i>D1-V2</i>) are values for the first dimension indexer. Similarly, the <b>Label2</b> attributes (<i>D2-V1</i>, <i>D2-V2</i> <i>D2-V3</i>) are values for the second dimension indexer. For some indexers these values are numeric, for others they are strings. If the value contains certain non-printable characters, the string is base64-encoded and the optional BASE64 attribute is set to 1/true.</p>
<p>There are two special <b>val</b>s that help keep large datasets down to a reasonable size: <i>-:SKIPPED:-</i> and <i>-:SKIPPED_SUM:-</i>. These may be present on datasets that use the <i>min-count</i> and <i>max-cells</i> parameters (see section PARAMETERS). <i>-:SKIPPED:-</i> is the number of cells that were not included in the output. <i>-:SKIPPED_SUM:-</i>, is the sum of the counts for all the skipped cells.</p>
<p>Note that “one-dimensional datasets” still use two dimensions in the output. The first dimension type and value will be “All” as shown in the example below:</p>

<pre>    &lt;array name=&quot;rcode&quot; dimensions=&quot;2&quot; start_time=&quot;1154649600&quot;
            stop_time=&quot;1154649660&quot;&gt;
      &lt;dimension number=&quot;1&quot; type=&quot;All&quot;/&gt;
      &lt;dimension number=&quot;2&quot; type=&quot;Rcode&quot;/&gt;
      &lt;data&gt;
        &lt;All val=&quot;ALL&quot;&gt;
          &lt;Rcode val=&quot;0&quot; count=&quot;70945&quot;/&gt;
          &lt;Rcode val=&quot;3&quot; count=&quot;50586&quot;/&gt;
          &lt;Rcode val=&quot;4&quot; count=&quot;121&quot;/&gt;
          &lt;Rcode val=&quot;1&quot; count=&quot;56&quot;/&gt;
          &lt;Rcode val=&quot;5&quot; count=&quot;44&quot;/&gt;
        &lt;/All&gt;
      &lt;/data&gt;
    &lt;/array&gt;</pre>
<p>The <b>count</b> values are always integers. If the count for a particular tuple is zero, it should not be included in the output.</p>
<p>Note that the contents of the output do not indicate where it came from. In particular, the server and node that it came from are not present.</p> <h2>GEOIP</h2>
<p>Country code and AS number lookup is available using MaxMind GeoIP Legacy API if it was enabled during compilation.</p>
<p>Multiple options can be give to the database and are directly linked to the options for <i>GeoIP_open()</i> but without the prefix of <b>GEOIP_</b>, example:</p>

<pre>    geoip_v4_dat &quot;/usr/local/share/GeoIP/GeoIP.dat&quot; STANDARD MEMORY_CACHE;
    geoip_asn_v6_dat &quot;/usr/local/share/GeoIP/GeoIPASNumv6.dat&quot; MEMORY_CACHE;</pre>
<p>GeoIP documentation says:</p>
<dl> 
<dt><b>STANDARD</b></dt> 
<dd>Read database from file system. This uses the least memory.</dd> 
<dt><b>MEMORY_CACHE</b></dt> 
<dd>Load database into memory. Provides faster performance but uses more memory.</dd> 
<dt><b>CHECK_CACHE</b></dt> 
<dd>Check for updated database. If database has been updated, reload file handle and/or memory cache.</dd> 
<dt><b>INDEX_CACHE</b></dt> 
<dd>Cache only the the most frequently accessed index portion of the database, resulting in faster lookups than GEOIP_STANDARD, but less memory usage than GEOIP_MEMORY_CACHE. This is useful for larger databases such as GeoIP Legacy Organization and GeoIP Legacy City. Note: for GeoIP Legacy Country, Region and Netspeed databases, GEOIP_INDEX_CACHE is equivalent to GEOIP_MEMORY_CACHE.</dd> 
<dt><b>MMAP_CACHE</b></dt> 
<dd>Load database into mmap shared memory. MMAP is not available for 32bit Windows.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>local_address 127.0.0.1;
local_address ::1;
#local_address 127.0.0.0 255.0.0.0;
#local_address 192.168.0.0 24;
#local_address 10.0.0.0 8;
run_dir &quot;/var/lib/dsc&quot;;
minfree_bytes 5000000;
pid_file &quot;/run/dsc.pid&quot;;
# Example filters
#
#bpf_program &quot;udp port 53&quot;;
#bpf_program &quot;tcp port 53 or udp port 53&quot;;
# Use this to see only DNS *queries*
#
#bpf_program &quot;udp dst port 53 and udp[10:2] &amp; 0x8000 = 0&quot;;
#dns_port 53;
#pcap_buffer_size 4194304;
#pcap_thread_timeout 100;
#drop_ip_fragments;
interface eth0;
#interface any;
#dnstap_file /path/to/file.dnstap;
#dnstap_unixsock /path/to/unix.sock;
#dnstap_tcp 127.0.0.1 5353;
#dnstap_udp 127.0.0.1 5353;
#dnstap_network 127.0.0.1 ::1 53;
dataset qtype dns All:null Qtype:qtype queries-only;
dataset rcode dns All:null Rcode:rcode replies-only;
dataset opcode dns All:null Opcode:opcode queries-only;
dataset rcode_vs_replylen dns Rcode:rcode ReplyLen:msglen replies-only;
dataset client_subnet dns All:null ClientSubnet:client_subnet queries-only max-cells=200;
dataset qtype_vs_qnamelen dns Qtype:qtype QnameLen:qnamelen queries-only;
dataset qtype_vs_tld dns Qtype:qtype TLD:tld queries-only,popular-qtypes max-cells=200;
dataset certain_qnames_vs_qtype dns CertainQnames:certain_qnames Qtype:qtype queries-only;
dataset client_subnet2 dns Class:query_classification ClientSubnet:client_subnet queries-only max-cells=200;
dataset client_addr_vs_rcode dns Rcode:rcode ClientAddr:client replies-only max-cells=50;
dataset chaos_types_and_names dns Qtype:qtype Qname:qname chaos-class,queries-only;
#dataset country_code dns All:null CountryCode:country queries-only;
#dataset asn_all dns IPVersion:dns_ip_version ASN:asn queries-only max-cells=200;
dataset idn_qname dns All:null IDNQname:idn_qname queries-only;
dataset edns_version dns All:null EDNSVersion:edns_version queries-only;
dataset edns_bufsiz dns All:null EDNSBufSiz:edns_bufsiz queries-only;
dataset do_bit dns All:null D0:do_bit queries-only;
dataset rd_bit dns All:null RD:rd_bit queries-only;
dataset idn_vs_tld dns All:null TLD:tld queries-only,idn-only;
dataset ipv6_rsn_abusers dns All:null ClientAddr:client queries-only,aaaa-or-a6-only,root-servers-net-only max-cells=50;
dataset transport_vs_qtype dns Transport:transport Qtype:qtype queries-only;
dataset client_port_range dns All:null PortRange:dns_sport_range queries-only;
#dataset second_ld_vs_rcode dns Rcode:rcode SecondLD:second_ld replies-only max-cells=50;
#dataset third_ld_vs_rcode dns Rcode:rcode ThirdLD:third_ld replies-only max-cells=50;
dataset direction_vs_ipproto ip Direction:ip_direction IPProto:ip_proto any;
#dataset dns_ip_version_vs_qtype dns IPVersion:dns_ip_version Qtype:qtype queries-only;
#dataset response_time dns All:null ResponseTime:response_time;
#dataset priming_queries dns Transport:transport EDNSBufSiz:edns_bufsiz priming-query,queries-only;
#dataset priming_responses dns All:null ReplyLen:msglen priming-query,replies-only;
#dataset qr_aa_bits dns Direction:ip_direction QRAABits:qr_aa_bits any;
#dataset servfail_qname dns ALL:null Qname:qname servfail-only,replies-only;
#dataset ad_qname dns ALL:null Qname:qname authentic-data-only,replies-only;
#dataset label_count dns All:null LabelCount:label_count any;
#dataset encryption dns All:null Encryption:encryption queries-only;
#statistics_interval 60;
#no_wait_interval;
output_format XML;
#output_format JSON;
#output_user root;
#output_group root;
#output_mod 0664;
#geoip_v4_dat &quot;/usr/share/GeoIP/GeoIP.dat&quot; STANDARD MEMORY_CACHE MMAP_CACHE;
#geoip_v6_dat &quot;/usr/share/GeoIP/GeoIPv6.dat&quot;;
#geoip_asn_v4_dat &quot;/usr/share/GeoIP/GeoIPASNum.dat&quot; MEMORY_CACHE;
#geoip_asn_v6_dat &quot;/usr/share/GeoIP/GeoIPASNumv6.dat&quot; MEMORY_CACHE;
#asn_indexer_backend geoip;
#country_indexer_backend geoip;
#maxminddb_asn &quot;/path/to/GeoLite2/ASN.mmdb&quot;;
#maxminddb_country &quot;/path/to/GeoLite2/Country.mmdb&quot;;
#client_v4_mask 255.255.255.0;
#client_v6_mask ffff:ffff:ffff:ffff:ffff:ffff:0000:0000;
#response_time_mode log10;
#response_time_max_queries 1000000;
#response_time_full_mode drop_query;
#response_time_max_seconds 5;
#response_time_max_sec_mode ceil;
#response_time_bucket_size 100;
#knowntlds_file file;</pre> <h2>FILES</h2>
<p>/etc/dsc/dsc.conf <br/> /etc/dsc/dsc.conf.sample</p> <h2>SEE ALSO</h2>
<p>dsc(1), dsc-psl-convert(1)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC <br/> Duane Wessels, Measurement Factory / Verisign <br/> Ken Keys, Cooperative Association for Internet Data Analysis <br/> Sebastian Castro, New Zealand Registry Services</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/tools/dsc</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dsc/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
