---
title: "perfdhcp(8)"
name: "perfdhcp"
section: "8"
letter: "p"
url: "/docs/linux/man/8-perfdhcp/"
description: "perfdhcp – DHCP benchmarking tool"
---

<p>perfdhcp – DHCP benchmarking tool</p> <h2>SYNOPSIS</h2>
<pre><code>perfdhcp [-1] [-4 | -6] [-A encapsulation-level] [-b base] [-B] [-c] [-C separator] [-d drop-time] [-D max-drop] [-e lease-type] [-E time-offset] [-f renew-rate] [-F release-rate] [-g thread-mode] [-h] [-i] [-I ip-offset] [-J remote-address-list-file] [-l local-address|interface] [-L local-port] [-M mac-list-file] [-n num-request] [-N remote-port] [-O random-offset] [-o code,hexstring] [--or encapsulation-level:code,hexstring] [-p test-period] [-P preload] [-r rate] [-R num-clients] [-s seed] [-S srvid-offset] [--scenario name] [-t report] [-T template-file] [-u] [-v] [-W exit-wait-time] [-w script_name] [-x diagnostic-selector] [-X xid-offset] [server]</code></pre><h2>DESCRIPTION</h2>
<p><b>perfdhcp</b> is a DHCP benchmarking tool. It provides a way to measure the performance of DHCP servers by generating large amounts of traffic from multiple simulated clients. It is able to test both IPv4 and IPv6 servers, and provides statistics concerning response times and the number of requests that are dropped.</p>
<p>The tool supports two different scenarios, which offer certain behaviors to be tested. By default (the basic scenario), tests are run using the full four-packet exchange sequence (DORA for DHCPv4, SARR for DHCPv6). An option is provided to run tests using the initial two-packet exchange (DO and SA) instead. It is also possible to configure <b>perfdhcp</b> to send DHCPv6 RENEW and RELEASE messages at a specified rate, in parallel with the DHCPv6 four-way exchanges. By default, if there is no response received with one second, a response is considered lost and <b>perfdhcp</b> continues with other transactions.</p>
<p>A second scenario, called avalanche, is selected via <b>--scenario avalanche</b>. It first sends the number of Discovery or Solicit messages specified by the <b>-R</b> option; then a retransmission (with an exponential back-off mechanism) is used for each simulated client, until all requests are answered. It generates a report when all clients receive their addresses, or when it is manually stopped. This scenario attempts to replicate a case where the server is not able to handle the traffic swiftly enough. Real clients will assume the packet or response was lost and will retransmit, further increasing DHCP traffic. This is sometimes called an avalanche effect, thus the scenario name. Option <b>-p</b> is ignored in the avalanche scenario.</p>
<p>When running a performance test, <b>perfdhcp</b> exchanges packets with the server under test as quickly as possible, unless the <b>-r</b> parameter is used to limit the request rate. The length of the test can be limited by setting a threshold on any or all of the number of requests made by <b>perfdhcp</b>, the elapsed time, or the number of requests dropped by the server.</p> <h2>TEMPLATES</h2>
<p>To allow the contents of packets sent to the server to be customized, <b>perfdhcp</b> allows the specification of template files that determine the contents of the packets. For example, the customized packet may contain a DHCPv6 ORO to request a set of options to be returned by the server, or it may contain the Client FQDN option to request that the server perform DNS updates. This may be used to discover performance bottlenecks for different server configurations (e.g. DDNS enabled or disabled).</p>
<p>Up to two template files can be specified on the command line, with each file representing the contents of a particular type of packet, and the type being determined by the test being carried out. For example, if testing DHCPv6:</p> <ul> <li>With no template files specified on the command line, <b>perfdhcp</b> generates both Solicit and Request packets.</li> <li>With one template file specified, that file is used as the pattern for Solicit packets: <b>perfdhcp</b> generates the Request packets.</li> <li>With two template files given on the command line, the first is used as the pattern for Solicit packets, and the second as the pattern for Request packets.</li>
</ul><p>(A similar determination applies to DHCPv4's DHCPDISCOVER and DHCPREQUEST packets.)</p>
<p>The template file holds the DHCP packet, represented as a stream of ASCII hexadecimal digits; it excludes any IP/UDP stack headers. The template file must not contain any characters other than hexadecimal digits and spaces. Spaces are discarded when the template file is parsed; in the file, <b>12B4</b> is the same as <b>12 B4</b>, which is the same as <b>1 2 B 4</b>.</p>
<p>The template files should be used in conjunction with the command-line parameters which specify offsets of the data fields being modified in outbound packets. For example, the <b>-E time-offset</b> switch specifies the offset of the DHCPv6 Elapsed Time option in the packet template. If the offset is specified, <b>perfdhcp</b> injects the current elapsed-time value into this field before sending the packet to the server.</p>
<p>In many scenarios, <b>perfdhcp</b> needs to simulate multiple clients, each having a unique client identifier. Since packets for each client are generated from the same template file, it is necessary to randomize the client identifier (or HW address in DHCPv4) in the packet created from it. The <b>-O random-offset</b> option allows specification of the offset in the template where randomization should be performed. It is important to note that this offset points to the end (not the beginning) of the client identifier (or HW address field). The number of bytes being randomized depends on the number of simulated clients. If the number of simulated clients is between 1 and 255, only one byte (to which the randomization offset points) is randomized. If the number of simulated clients is between 256 and 65535, two bytes are randomized. Note that the last two bytes of the client identifier are randomized in this case: the byte which the randomization offset parameter points to, and the one which precedes it (random-offset - 1). If the number of simulated clients exceeds 65535, three bytes are randomized, and so on.</p>
<p><b>perfdhcp</b> can simulate traffic from multiple subnets by enabling option <b>-J</b> and passing a path to a file that contains v4 or v6 addresses to be used as relays in generated messages. That enables testing of vast numbers of Kea shared networks. While testing DHCPv4, Kea should be started with the <b>KEA_TEST_SEND_RESPONSES_TO_SOURCE</b> environment variable, to force Kea to send generated messages to the source address of the incoming packet.</p>
<p>Templates may currently be used to generate packets being sent to the server in 4-way exchanges, i.e. Solicit, Request (DHCPv6) and DHCPDISCOVER, DHCPREQUEST (DHCPv4). They cannot be used when Renew or DHCPRELEASE packets are being sent.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-1</b></b></dt> 
<dd>Takes the <b>server-id</b> option from the first received message.</dd> 
<dt><b><b>-4</b></b></dt> 
<dd>Establishes DHCPv4 operation; this is the default. It is incompatible with the <b>-6</b> option.</dd> 
<dt><b><b>-6</b></b></dt> 
<dd>Establishes DHCPv6 operation. It is incompatible with the <b>-4</b> option.</dd> 
<dt><b><b>-b basetype=value</b></b></dt> 
<dd>Indicates the base MAC or DUID used to simulate different clients. The basetype may be &quot;mac&quot; or &quot;duid&quot;. (The keyword &quot;ether&quot; may alternatively used for MAC.) The <b>-b</b> option can be specified multiple times. The MAC address must consist of six octets separated by single (:) or double (::) colons; for example: mac=00:0c:01:02:03:04. The DUID value is a hexadecimal string; it must be at least six octets long and not longer than 64 bytes, and the length must be less than 128 hexadecimal digits. For example: duid=0101010101010101010110111F14.</dd> 
<dt><b><b>-d drop-time</b></b></dt> 
<dd>Specifies the time after which a request is treated as having been lost. The value is given in seconds and may contain a fractional component. The default is 1.</dd> 
<dt><b><b>-e lease-type</b></b></dt> 
<dd>Specifies the type of lease being requested from the server. It may be one of the following:</dd>
</dl> <dl> 
<dt><b><b>address-only</b></b></dt> 
<dd>Only regular addresses (v4 or v6) are requested.</dd> 
<dt><b><b>prefix-only</b></b></dt> 
<dd>Only IPv6 prefixes are requested.</dd> 
<dt><b><b>address-and-prefix</b></b></dt> 
<dd>Both IPv6 addresses and prefixes are requested.</dd>
</dl>
<p>The <b>-e prefix-only</b> and <b>-e address-and-prefix</b> forms may not be used with the <b>-4</b> option.</p>
<dl> 
<dt><b><b>-F release-rate</b></b></dt> 
<dd>Specifies the rate at which DHCPv4 DHCPRELEASE or DHCPv6 Release requests are sent to a server. This value is only valid when used in conjunction with the exchange rate (given by <b>-r rate</b>). Furthermore, the sum of this value and the renew-rate (given by <b>-f rate</b>) must be equal to or less than the exchange rate value.</dd> 
<dt><b><b>-f renew-rate</b></b></dt> 
<dd>Specifies the rate at which DHCPv4 DHCPREQUEST or DHCPv6 Renew requests are sent to a server. This value is only valid when used in conjunction with the exchange rate (given by <b>-r rate</b>). Furthermore, the sum of this value and the release-rate (given by <b>-F rate</b>) must be equal to or less than the exchange rate.</dd> 
<dt><b><b>-g thread-mode</b></b></dt> 
<dd>Allows selection of thread-mode, which can be either <b>single</b> or <b>multi</b>. In multi-thread mode, packets are received in a separate thread, which allows better utilisation of CPUs. In a single-CPU system it is better to run in one thread, to avoid threads blocking each other. If more than one CPU is present in the system, multi-thread mode is the default; otherwise single-thread is the default.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Prints help and exits.</dd> 
<dt><b><b>-i</b></b></dt> 
<dd>Performs only the initial part of the exchange: DISCOVER-OFFER if <b>-4</b> is selected, Solicit-Advertise if <b>-6</b> is chosen. <p><b>-i</b> is incompatible with the following options: <b>-1</b>, <b>-d</b>, <b>-D</b>, <b>-E</b>, <b>-S</b>, <b>-I</b> and <b>-F</b>. In addition, it cannot be used with multiple instances of <b>-O</b>, <b>-T</b>, and <b>-X</b>.</p> </dd> 
<dt><b><b>-J remote-address-list-file</b></b></dt> 
<dd>Specifies a text file that includes multiple addresses, and is designed to test shared networks. If provided, <b>perfdhcp</b> randomly chooses one of the addresses for each exchange, to generate traffic from multiple subnets. When testing DHCPv4, it should be started with the <b>KEA_TEST_SEND_RESPONSES_TO_SOURCE=ENABLE</b> environment variable; otherwise, <b>perfdhcp</b> will not be able to receive responses.</dd> 
<dt><b><b>-l local-addr|interface</b></b></dt> 
<dd>For DHCPv4 operation, specifies the local hostname/address to use when communicating with the server. By default, the interface address through which traffic would normally be routed to the server is used. For DHCPv6 operation, specifies the name of the network interface through which exchanges are initiated.</dd> 
<dt><b><b>-L local-port</b></b></dt> 
<dd>Specifies the local port to use. This must be zero or a positive integer up to 65535. A value of 0 (the default) allows <b>perfdhcp</b> to choose its own port.</dd> 
<dt><b><b>-M mac-list-file</b></b></dt> 
<dd>Specifies a text file containing a list of MAC addresses, one per line. If provided, a MAC address is chosen randomly from this list for every new exchange. In DHCPv6, MAC addresses are used to generate DUID-LLs. This parameter must not be used in conjunction with the <b>-b</b> parameter.</dd> 
<dt><b><b>-N remote-port</b></b></dt> 
<dd>Specifies the remote port to use. This must be zero or a positive integer up to 65535. A value of 0 (the default) allows <b>perfdhcp</b> to choose the standard service port.</dd> 
<dt><b><b>-o code,hexstring</b></b></dt> 
<dd>Forces <b>perfdhcp</b> to insert the specified extra option (or options if used multiple times) into packets being transmitted. The code specifies the option code, and the hexstring is a hexadecimal string that defines the content of the option. Care should be taken, as <b>perfdhcp</b> does not offer any kind of logic behind the options; they are simply inserted into packets and sent as is. Be careful not to duplicate options that are already inserted. For example, to insert the client-class identifier (option code 60) with the string &quot;docsis&quot;, use <b>-o 60,646f63736973</b>. The <b>-o</b> may be used multiple times. The protocol family (<b>-4</b> or <b>-6</b>) must be specified before using <b>-o</b>.</dd> 
<dt><b><b>-P preload</b></b></dt> 
<dd>Initiates preload exchanges back-to-back at startup. Must be 0 (the default) or a positive integer.</dd> 
<dt><b><b>-r rate</b></b></dt> 
<dd>Initiates the rate of DORA/SARR (or if <b>-i</b> is given, DO/SA) exchanges per second. A periodic report is generated showing the number of exchanges which were not completed, as well as the average response latency. The program continues until interrupted, at which point a final report is generated.</dd> 
<dt><b><b>-R num-clients</b></b></dt> 
<dd>Specifies how many different clients are used. With a value of 1 (the default), all requests appear to come from the same client. Must be a positive number.</dd> 
<dt><b><b>-s seed</b></b></dt> 
<dd>Specifies the seed for randomization, making runs of <b>perfdhcp</b> repeatable. This must be 0 or a positive integer. The value 0 means that a seed is not used; this is the default.</dd> 
<dt><b><b>--scenario name</b></b></dt> 
<dd>Specifies the type of scenario, and can be <b>basic</b> (the default) or <b>avalanche</b>.</dd> 
<dt><b><b>-T template-file</b></b></dt> 
<dd>Specifies a file containing the template to use as a stream of hexadecimal digits. This may be specified up to two times and controls the contents of the packets sent (see the &quot;Templates&quot; section above).</dd> 
<dt><b><b>-u</b></b></dt> 
<dd>Enables checks for address uniqueness. The lease valid-lifetime should not be shorter than the test duration, and clients should not request an address more than once without releasing it.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Displays the Kea version.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Displays the extended Kea version.</dd> 
<dt><b><b>-W exit-wait-time</b></b></dt> 
<dd>Specifies the exit-wait-time parameter, which causes <b>perfdhcp</b> to wait for a certain amount of time after an exit condition has been met, to receive all packets without sending any new packets. Expressed in microseconds. If not specified, 0 is used (i.e. exit immediately after exit conditions are met).</dd> 
<dt><b><b>-w script_name</b></b></dt> 
<dd>Specifies the name of the script to be run before/after <b>perfdhcp</b>. When called, the script is passed a single parameter, either &quot;start&quot; or &quot;stop&quot;, indicating whether it is being called before or after <b>perfdhcp</b>.</dd> 
<dt><b><b>-x diagnostic-selector</b></b></dt> 
<dd>Includes extended diagnostics in the output. This is a string of single keywords specifying the operations for which verbose output is desired. The selector key letters are:</dd>
</dl> <dl> 
<dt><b><b>a</b></b></dt> 
<dd>Prints the decoded command-line arguments.</dd> 
<dt><b><b>e</b></b></dt> 
<dd>Prints the exit reason.</dd> 
<dt><b><b>i</b></b></dt> 
<dd>Prints the rate-processing details.</dd> 
<dt><b><b>l</b></b></dt> 
<dd>Prints the received leases.</dd> 
<dt><b><b>s</b></b></dt> 
<dd>Prints the first server ID.</dd> 
<dt><b><b>t</b></b></dt> 
<dd>When finished, prints timers of all successful exchanges.</dd> 
<dt><b><b>T</b></b></dt> 
<dd>When finished, prints templates.</dd>
</dl>
<dl> 
<dt><b><b>-Y seconds</b></b></dt> 
<dd>Time in seconds after which <b>perfdhcp</b> starts simulating the client waiting longer for server responses. This increases the <b>secs</b> field in DHCPv4 and sends increased values in the <b>Elapsed Time</b> option in DHCPv6. Must be used with <b>-y</b>.</dd> 
<dt><b><b>-y seconds</b></b></dt> 
<dd>Time in seconds during which <b>perfdhcp</b> simulates the client waiting longer for server responses. This increases the <b>secs</b> field in DHCPv4 and sends increased values in the <b>Elapsed Time</b> option in DHCPv6. Must be used with <b>-Y</b>.</dd>
</dl><h2>DHCPV4-ONLY OPTIONS</h2>
<p>The following options only apply for DHCPv4 (i.e. when <b>-4</b> is given).</p> <dl> 
<dt><b><b>-B</b></b></dt> 
<dd>Forces broadcast handling.</dd>
</dl><h2>DHCPV6-ONLY OPTIONS</h2>
<p>The following options only apply for DHCPv6 (i.e. when <b>-6</b> is given).</p> <dl> 
<dt><b><b>-c</b></b></dt> 
<dd>Adds a rapid-commit option (exchanges are Solicit-Advertise).</dd> 
<dt><b><b>-A encapsulation-level</b></b></dt> 
<dd>Specifies that relayed traffic must be generated. The argument specifies the level of encapsulation, i.e. how many relay agents are simulated. Currently the only supported encapsulation-level value is 1, which means that the generated traffic is equivalent to the amount of traffic passing through a single relay agent.</dd> 
<dt><b><b>--or encapsulation-level:code,hexstring</b></b></dt> 
<dd>Forces <b>perfdhcp</b> to insert the specified extra option (or options if used multiple times) into a relayed DHCPv6 message at the given level of encapsulation; currently, the only supported encapsulation-level value is 1. This option is very similar to <b>-o</b>: the code specifies the option code, and the hexstring is a hexadecimal string that defines the content of the option. Care should be taken, as <b>perfdhcp</b> does not offer any kind of logic behind the options; they are simply inserted into packets and sent as is. <b>encapsulation-level:</b> is optional; if it is omitted, the default encapsulation-level value 1 is used. For example, to insert the Subscriber identifier (option code 38) with a value 1234 at the first level of encapsulation, use <b>--or 38,31323334</b> or <b>--or 1:38,31323334</b>. The <b>--or</b> may be used multiple times, and it must be used in conjunction with <b>-A</b>.</dd>
</dl><h2>TEMPLATE-RELATED OPTIONS</h2>
<p>The following options may only be used in conjunction with <b>-T</b> and control how <b>perfdhcp</b> modifies the template. The options may be specified multiple times on the command line; each occurrence affects the corresponding template file (see &quot;Templates&quot; above).</p> <dl> 
<dt><b><b>-E time-offset</b></b></dt> 
<dd>Specifies the offset of the <b>secs</b> field (DHCPv4) or <b>Elapsed Time</b> option (DHCPv6) in the second (i.e. Request) template; must be 0 or a positive integer. A value of 0 disables this.</dd> 
<dt><b><b>-I ip-offset</b></b></dt> 
<dd>Specifies the offset of the IP address (DHCPv4) in the <b>requested-ip</b> option or <b>IA_NA</b> option (DHCPv6) in the second (Request) template.</dd> 
<dt><b><b>-O random-offset</b></b></dt> 
<dd>Specifies the offset of the last octet to randomize in the template. This must be an integer greater than 3. The <b>-T</b> switch must be given to use this option.</dd> 
<dt><b><b>-S srvid-offset</b></b></dt> 
<dd>Specifies the offset of the <b>server-id</b> option in the second (Request) template. This must be a positive integer, and the switch can only be used when the template option (<b>-T</b>) is also given.</dd> 
<dt><b><b>-X xid-offset</b></b></dt> 
<dd>Specifies the offset of the transaction ID (xid) in the template. This must be a positive integer, and the switch can only be used when the template option (<b>-T</b>) is also given.</dd>
</dl><h2>OPTIONS CONTROLLING A TEST</h2> <dl> 
<dt><b><b>-D max-drop</b></b></dt> 
<dd>Aborts the test immediately if &quot;max-drop&quot; requests have been dropped. Use <b>-D 1</b> to abort if even a single request has been dropped. &quot;max-drop&quot; must be a positive integer. If &quot;max-drop&quot; includes the suffix <b>%</b>, it specifies the maximum percentage of requests that may be dropped before aborting. In this case, testing of the threshold begins after 10 requests are expected to have been received.</dd> 
<dt><b><b>-n num-requests</b></b></dt> 
<dd>Initiates &quot;num-request&quot; transactions. No report is generated until all transactions have been initiated/waited-for, after which a report is generated and the program terminates.</dd> 
<dt><b><b>-p test-period</b></b></dt> 
<dd>Sends requests for &quot;test-period&quot;, which is specified in the same manner as <b>-d</b>. This can be used as an alternative to <b>-n</b>, or both options can be given, in which case the testing is completed when either limit is reached.</dd> 
<dt><b><b>-t interval</b></b></dt> 
<dd>Sets the delay (in seconds) between two successive reports.</dd> 
<dt><b><b>-C separator</b></b></dt> 
<dd>Suppresses the preliminary output and causes the interim data to only contain the values delimited by <b>separator</b>. Used in conjunction with <b>-t</b> to produce easily parsable reports at <b>-t</b> intervals.</dd>
</dl><h2>ARGUMENTS</h2> <dl> 
<dt><b><b>server</b></b></dt> 
<dd>Indicates the server to test, specified as an IP address. In the DHCPv6 case, the special name <b>all</b> can be used to refer to <b>All_DHCP_Relay_Agents_and_Servers</b> (the multicast address FF02::1:2), or the special name <b>servers</b> to refer to <b>All_DHCP_Servers</b> (the multicast address FF05::1:3). The server is mandatory except where the <b>-l</b> option is given to specify an interface, in which case it defaults to <b>all</b>.</dd>
</dl><h2>ERRORS</h2>
<p><b>perfdhcp</b> can report the following errors in the packet exchange:</p> <dl> 
<dt><b>tooshort</b></dt> 
<dd>A message was received that was too short.</dd> 
<dt><b>orphans</b></dt> 
<dd>A message was received which does not match one sent to the server (i.e. it is a duplicate message, a message that has arrived after an excessive delay, or one that is just not recognized).</dd> 
<dt><b>locallimit</b></dt> 
<dd>Local system limits have been reached when sending a message.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>perfdhcp</b> exits with one of the following status codes:</p> <dl> 
<dt><b>0</b></dt> 
<dd>Success.</dd> 
<dt><b>1</b></dt> 
<dd>General error.</dd> 
<dt><b>2</b></dt> 
<dd>Error in command-line arguments.</dd> 
<dt><b>3</b></dt> 
<dd>No general failures in operation, but one or more exchanges were unsuccessful.</dd>
</dl><h2>USAGE EXAMPLES</h2>
<p>Here is an example that simulates regular DHCPv4 traffic of 100 DHCPv4 devices (-R 100), 10 packets per second (-r 10), shows the query/response rate details (-xi), shows a report every 2 seconds (-t 2), and sends the packets to the IP 192.0.2.1:</p> 
<pre>sudo perfdhcp -xi -t 2 -r 10 -R 100 192.0.2.1
</pre>
<p>Here's a similar case, but for DHCPv6. Note that the DHCPv6 protocol uses link-local addresses, so the interface (eth0 in this example) must be specified on which to send the traffic. <b>all</b> is a convenience alias for <b>All_DHCP_Relay_Agents_and_Servers</b> (the multicast address FF02::1:2). It is also possible to use the <b>servers</b> alias to refer to <b>All_DHCP_Servers</b> (the multicast address FF05::1:3). The default is <b>all</b>.</p> 
<pre>sudo perfdhcp -6 -xi -t 1 -r 1 -R 10 -l eth0 all
</pre>
<p>The following examples simulate normal DHCPv4 and DHCPv6 traffic that, after 3 seconds, starts pretending not to receive any responses from the server for 10 seconds. The DHCPv4 protocol signals this by an increased <b>secs</b> field, while DHCPv6 uses the <b>Elapsed Time</b> option. In real networks, this indicates that clients are not getting responses in a timely matter. This can be used to simulate some HA scenarios, as Kea uses the <b>secs</b> field and <b>Elapsed Time</b> option value as one of the indicators that the HA partner is not responding. When enabled with <b>-y</b> and <b>-Y</b>, the <b>secs</b> and <b>Elapsed Time</b> values increase steadily.</p> 
<pre>sudo perfdhcp -xi -t 1 -r 1 -y 10 -Y 3 192.0.2.1
sudo perfdhcp -6 -xi -t 1 -r 1 -y 10 -Y 3 2001:db8::1
</pre>
<h2>DOCUMENTATION</h2>
<p>Kea comes with an extensive Kea Administrator Reference Manual that covers all aspects of running the Kea software - compilation, installation, configuration, configuration examples, and much more. Kea also features a Kea Messages Manual, which lists all possible messages Kea can print with a brief description for each of them. Both documents are available in various formats (.txt, .html, .pdf) with the Kea distribution. The Kea documentation is available at &lt;https://kea.readthedocs.io&gt;.</p>
<p>Kea source code is documented in the Kea Developer's Guide, available at &lt;https://reports.kea.isc.org/dev_guide/&gt;.</p>
<p>The Kea project website is available at &lt;https://kea.isc.org&gt;.</p> <h2>MAILING LISTS AND SUPPORT</h2>
<p>There are two public mailing lists available for the Kea project. <b>kea-users</b> (kea-users at lists.isc.org) is intended for Kea users, while <b>kea-dev</b> (kea-dev at lists.isc.org) is intended for Kea developers, prospective contributors, and other advanced users. Both lists are available at &lt;https://lists.isc.org&gt;. The community provides best-effort support on both of those lists.</p>
<p>ISC provides professional support for Kea services. See &lt;https://www.isc.org/kea/&gt; for details.</p> <h2>HISTORY</h2>
<p>The <b>perfdhcp</b> tool was initially coded in October 2011 by John DuBois, Francis Dupont, and Marcin Siodelski of ISC. Kea 1.0.0, which included <b>perfdhcp</b>, was released in December 2015.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-kea-dhcp4/">kea-dhcp4</a>(8)</b>, <b><a href="/docs/linux/man/8-kea-dhcp6/">kea-dhcp6</a>(8)</b>, <b><a href="/docs/linux/man/8-kea-dhcp-ddns/">kea-dhcp-ddns</a>(8)</b>, <b>kea-ctrl-agent(8)</b>, <b><a href="/docs/linux/man/8-kea-admin/">kea-admin</a>(8)</b>, <b>kea-netconf(8)</b>, <b><a href="/docs/linux/man/8-keactrl/">keactrl</a>(8)</b>, <b><a href="/docs/linux/man/8-kea-lfc/">kea-lfc</a>(8)</b>, Kea Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2019-2025, Internet Systems Consortium</p>
