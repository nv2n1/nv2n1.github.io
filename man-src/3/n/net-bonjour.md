---
title: "Net::Bonjour(3)"
name: "net-bonjour"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-bonjour/"
description: "Net::Bonjour – Module for DNS service discovery (Apple's Bonjour)"
---

<p>Net::Bonjour – Module for DNS service discovery (Apple's Bonjour)</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::Bonjour;
        
        my $res = Net::Bonjour-&gt;new(&lt;service&gt;[, &lt;protocol&gt;]);
        $res-&gt;discover;
        foreach my $entry ( $res-&gt;entries ) {
                printf "%s %s:%s\n", $entry-&gt;name, $entry-&gt;address, $entry-&gt;port;
        }</code></pre><p>Or the cyclical way:</p><pre><code>        use Net::Bonjour;
        my $res = Net::Bonjour-&gt;new(&lt;service&gt;[, &lt;protocol&gt;]);
               
        $res-&gt;discover;
        while ( 1 ) {
           foreach my $entry ( $res-&gt;entries ) {
                   print $entry-&gt;name, "\n";
           }
           $res-&gt;discover;
        }</code></pre><h2>DESCRIPTION</h2>
<p>Net::Bonjour is a set of modules that allow one to discover local services via multicast DNS (mDNS) or enterprise services via traditional DNS. This method of service discovery has been branded as Bonjour by Apple Computer.</p> <h3>Base Object</h3>
<p>The base object would be of the Net::Bonjour class. This object contains the resolver for DNS service discovery.</p> <h3>Entry Object</h3>
<p>The base object (Net::Bonjour) will return entry objects of the class Net::Bonjour::Entry.</p> <h2>METHODS</h2> <h3>new([&lt;service&gt;, &lt;protocol&gt;, &lt;domain&gt;])</h3>
<p>Creates a new Net::Bonjour discovery object. First argument specifies the service to discover, e.g. http, ftp, afpovertcp, and ssh. The second argument specifies the protocol, i.e. tcp or udp. <i>The default protocol is TCP</i>. The third argument specifies the discovery domain, the default is 'local'.</p>
<p>If no arguments are specified, the resulting Net::Bonjour object will be empty and will not perform an automatic discovery upon creation.</p> <h3>all_services([&lt;domain&gt;])</h3>
<p>Returns an array of new Net::Renedezvous objects for each service type advertised in the domain. The argument specifies the discovery domain, the default is 'local'. Please note that the resulting Net::Bonjour objects will not have performed a discovery during the creation. Therefore, the discovery process will need to be run prior to retriving a list of entries for that Net::Bonjour object.</p> <h3>domain([&lt;domain&gt;])</h3>
<p>Get/sets current discovery domain. By default, the discovery domain is 'local'. Discovery for the 'local' domain is done via MDNS while all other domains will be done via traditional DNS.</p> <h3>discover</h3>
<p>Repeats the discovery process and reloads the entry list from this discovery.</p> <h3>entries</h3>
<p>Returns an array of Net::Renedezvous::Entry objects for the last discovery.</p> <h3>protocol([&lt;protocol&gt;])</h3>
<p>Get/sets current protocol of the service type, i.e. TCP or UDP. Please note that this is not the protocol for DNS connection.</p> <h3>service([&lt;service type&gt;])</h3>
<p>Get/sets current service type.</p> <h3>shift_entry</h3>
<p>Shifts off the first entry of the last discovery. The returned object will be a Net::Bonjour::Entry object.</p> <h2>EXAMPLES</h2> <h3>Print out a list of local websites</h3>
<pre>        print &quot;&lt;HTML&gt;&lt;TITLE&gt;Local Websites&lt;/TITLE&gt;&quot;;
        
        use Net::Bonjour;
        my $res = Net::Bonjour-&gt;new('http');
        $res-&gt;discover;
        foreach my $entry ( $res-&gt;entries) {
                printf &quot;&lt;A HREF='http://%s%s'&gt;%s&lt;/A&gt;&lt;BR&gt;&quot;, $entry-&gt;address, 
                        $entry-&gt;attribute('path'), $entry-&gt;name; 
        }
        
        print &quot;&lt;/HTML&gt;&quot;;
</pre> <h3>Find a service and connect to it</h3>
<pre>        use Socket;
        use Net::Bonjour;
        
        my $res = Net::Bonjour-&gt;new('custom');
        $res-&gt;discover;
        
        my $entry = $res-&gt;shift_entry;
        
        socket SOCK, PF_INET, SOCK_STREAM, scalar(getprotobyname('tcp'));
        
        connect SOCK, $entry-&gt;sockaddr;
        
        print SOCK &quot;Send a message to the service&quot;;
        
        while ($line = &lt;SOCK&gt;) { print $line; }
        
        close SOCK;
</pre> <h3>Find all service types and print.</h3>
<pre>        use Net::Bonjour;
        foreach my $res ( Net::Bonjour-&gt;all_services ) {
                printf &quot;%s (%s)\n&quot;, $res-&gt;service, $res-&gt;protocol;
        }
</pre> <h3>Find and print all service types and entries.</h3>
<pre>        use Net::Bonjour;
        foreach my $res ( Net::Bonjour-&gt;all_services ) {
                printf &quot;-- %s (%s) ---\n&quot;, $res-&gt;service, $res-&gt;protocol;
                $res-&gt;discover;
                foreach my $entry ( $res-&gt;entries) {
                        printf &quot;\t%s (%s:%s)\n&quot;, $entry-&gt;name, $entry-&gt;address, $entry-&gt;port;   
                }
        }
</pre> <h2>SEE ALSO</h2>
<p>Net::Bonjour::Entry</p> <h2>COPYRIGHT</h2>
<p>This library is free software and can be distributed or modified under the same terms as Perl itself.</p>
<p>Bonjour (in this context) is a trademark of Apple Computer, Inc.</p> <h2>AUTHORS</h2>
<p>The Net::Bonjour module was created by George Chlipala &lt;george@walnutcs.com&gt;</p>
