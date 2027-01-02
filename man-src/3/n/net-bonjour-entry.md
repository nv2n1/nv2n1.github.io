---
title: "Net::Bonjour::Entry(3)"
name: "net-bonjour-entry"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-bonjour-entry/"
description: "Net::Bonjour::Entry – Support module for mDNS service discovery (Apple's Bonjour)"
---

<p>Net::Bonjour::Entry – Support module for mDNS service discovery (Apple's Bonjour)</p> <h2>SYNOPSIS</h2>
<pre><code>use Net::Bonjour;
my $res = Net::Bonjour-&gt;new(&lt;service&gt;[, &lt;protocol&gt;]); $res-&gt;discover;</code></pre><p>foreach my $entry ( $res-&gt;entries ) { print $entry-&gt;name, "\n"; }</p><h2>DESCRIPTION</h2>
<p>Net::Bonjour::Entry is a module used to manage entries returned by a mDNS service discovery (Apple's Bonjour). See Net::Bonjour for more information.</p> <h2>METHODS</h2> <h3>new([&lt;fqdn&gt;])</h3>
<p>Creates a new Net::Bonjour::Entry object. The optional argument defines the fully qualifed domain name (FQDN) of the entry. Normal usage of the Net::Bonjour module will not require the construction of Net::Bonjour::Entry objects, as they are automatically created during the discovery process.</p> <h3>address</h3>
<p>Returns the IP address of the entry.</p> <h3>all_attrs</h3>
<p>Returns all the current attributes in the form of hashed array.</p> <h3>attribute(&lt;attribute&gt;)</h3>
<p>Returns the specified attribute from the TXT record of the entry. TXT records are used to specify additional information, e.g. path for http.</p> <h3>dnsrr([&lt;record type&gt;])</h3>
<p>Returns an DNS answer packet of the entry. The output will be in the format of a Net::DNS::Packet object. The <i>record type</i> designates the resource record to answer with, i.e. PTR, SRV, or TXT. The default is PTR.</p> <h3>fetch</h3>
<p>Reloads the information for the entry via mDNS.</p> <h3>fqdn</h3>
<p>Returns the fully qualifed domain name (FQDN) of entry. An example FQDN is server._afpovertcp._tcp.local</p> <h3>hostname</h3>
<p>Returns the hostname of the server, e.g. 'server.local'.</p> <h3>name</h3>
<p>Returns the name of the entry. In the case of the fqdn example, the name would be 'server'. This name may not be the hostname of the server. For example, names for presence/tcp will be the name of the user and http/tcp will be title of the web resource.</p> <h3>port</h3>
<p>Returns the TCP or UDP port of the entry.</p> <h3>sockaddr</h3>
<p>Returns the binary socket address for the resource and can be used directly to <b>bind()</b> sockets.</p> <h2>EXAMPLES</h2> <h3>Print out a list of local websites</h3>
<pre>        print &quot;&lt;HTML&gt;&lt;TITLE&gt;Local Websites&lt;/TITLE&gt;&quot;;
        
        use Net::Bonjour;
        my $res = Net::Bonjour-&gt;new('http');
        $res-&gt;discover;
        foreach my $entry ( $res-&gt;entries) {
                printf &quot;&lt;A HREF='http://%s%s'&gt;%s&lt;/A&gt;&lt;BR&gt;&quot;, 
                        $entry-&gt;address, $entry-&gt;attribute('path'), 
                        $entry-&gt;name; 
        }
        
        print &quot;&lt;/HTML&gt;&quot;;
</pre> <h3>Find a service and connect to it</h3>
<pre>        use Net::Bonjour;
        
        my $res = Net::Bonjour-&gt;new('custom');
        $res-&gt;discover;
        
        my $entry = $res-&gt;shift_entry;
        
        socket SOCK, PF_INET, SOCK_STREAM, scalar(getprotobyname('tcp'));
        
        connect SOCK, $entry-&gt;sockaddr;
        
        print SOCK &quot;Send a message to the service&quot;;
        
        while ($line = &lt;SOCK&gt;) { print $line; }
        
        close SOCK;
</pre> <h2>SEE ALSO</h2>
<p>Net::Bonjour</p> <h2>COPYRIGHT</h2>
<p>This library is free software and can be distributed or modified under the same terms as Perl itself.</p>
<p>Bonjour (in this context) is a trademark of Apple Computer, Inc.</p> <h2>AUTHORS</h2>
<p>The Net::Bonjour::Entry module was created by George Chlipala &lt;george@walnutcs.com&gt;</p>
