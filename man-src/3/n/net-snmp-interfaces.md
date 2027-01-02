---
title: "Net::SNMP::Interfaces(3)"
name: "net-snmp-interfaces"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-snmp-interfaces/"
description: "Net::SNMP::Interfaces – provide simple methods to gain interface data via"
---

<p>Net::SNMP::Interfaces – provide simple methods to gain interface data via</p>
<p>SNMP</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SNMP::Interfaces;
    my $interfaces = Net::SNMP::Interfaces-&gt;new(Hostname =&gt; 'localhost',
                                                Community =&gt; 'public' );
    my @ifnames = $interfaces-&gt;all_interfaces();</code></pre><h2>DESCRIPTION</h2>
<p>Net::SNMP::Interfaces aims to provide simple object methods to obtain information about a host's network interfaces ( be it a server a router or whatever ). The motivation was largely to allow a programmer to use SNMP to obtain this information without needing to know a great deal about the gory details.</p>
<p>The module uses Net::SNMP under the hood to do the dirty work although the user shouldn't have to worry about that ( the Net::SNMP object is available though for those who might feel the need ).</p>
<p>The actual details for a particular interface are obtained from the methods of Net::SNMP::Interfaces::Details - objects of which type can be obtained for the methods <b>all_interfaces()</b> and <b>interface()</b>.</p>
<p>Of course the simpler interface has its limitations and there may well be things that you would like to do which you cant do with this module - in which case I would recommend that you get a good book on SNMP and use Net::SNMP :)</p>
<p>The module uses blocking SNMP requests at the current time so if some of the methods are taking too long you may want to time them out yourself using <b>alarm()</b>.</p> <h3>METHODS</h3>
<dl> 
<dt>new( HASH %args )</dt> 
<dd>The constructor of the class. It takes several arguments that are passed to Net::SNMP :</dd>
</dl> <dl> 
<dt>Hostname</dt> 
<dd>The name of the host which you want to connect to. Defaults to 'localhost'.</dd> 
<dt>Community</dt> 
<dd>The SNMP community string which you want to use for this session. The default is 'public'.</dd> 
<dt>Port</dt> 
<dd>The UDP port that the SNMP service is listening on. The default is 161.</dd> 
<dt>Version</dt> 
<dd>The SNMP version (as described in the Net::SNMP documentation) to be used. The default is 'snmpv1'. Support for SNMPv3 is currently somewhat limited.</dd>
</dl> <p>There is a also an optional argument 'RaiseError' which determines the behaviour of the module in the event there is an error while creating the SNMP. Normally <b>new()</b> will return undef if there was an error but if RaiseError is set to a true value it will <b>die()</b> printing the error string to STDERR. If this is not set and an error occurs undef will be return and the variable $Net::SNMP::Interfaces::error will contain the test of the error.</p>
<p>Because the interfaces are discovered in the constructor, if the module is to be used in a long running program to monitor a host where interfaces might be added or removed it is recommended that the object returned by <b>new()</b> is periodically destroyed and a new one constructed.</p> <dl> 
<dt><b>if_names()</b></dt> 
<dd>Returns a list of the interface names.</dd> 
<dt><b>if_indices()</b></dt> 
<dd>Returns a list of the indices of the interfaces - this probably shouldn't be necessary but is here for completeness anyway. If you don't know what the index is for you are safe to ignore this.</dd> 
<dt><b>error()</b></dt> 
<dd>Returns the text of the last Net::SNMP error. This method only makes sense if the previous method call indicated an error by a false return.</dd> 
<dt><b>session()</b></dt> 
<dd>Returns the Net::SNMP session object for this instance. Or a false value if there is no open session. This might be used to call methods on the Net::SNMP object if some facility is needed that isn't supplied by this module.</dd> 
<dt><b>all_interfaces()</b></dt> 
<dd>Returns a list of Net::SNMP::Interface::Details objects corresponding to the interfaces discovered on this host. In scalar context it will return a reference to an array.</dd> 
<dt>interface( SCALAR $name )</dt> 
<dd>Returns a Net::SNMP::Interfaces::Details object for the named interface. Returns undef if the supplied name is not a known interface.</dd>
</dl>
<p>In addition to the methods above, you can also use the methods from Net::SNMP::Interfaces::Details but with the addition of the interface name as an argument. e.g:</p>

<pre>      $in_octs = $self-&gt;ifInOctets('eth0');
</pre>
<p>Please see the documentation for Net::SNMP::Interfaces::Details for more on these methods.</p> <h2>SUPPORT</h2>
<p>The code is host on Github at</p>

<pre>     https://github.com/jonathanstowe/Net-SNMP-Interfaces
</pre>
<p>Pull requests are welcome, especially if they help support SNMPv3 better.</p>
<p>Email to &lt;bug-Net-SNMP-Interfaces@rt.cpan.org&gt; is preferred for non-patch requests.</p> <h2>AUTHOR</h2>
<p>Jonathan Stowe &lt;jns@gellyfish.co.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Jonathan Stowe 2000 -2013. All rights reserved. This is free software it can be ditributed and/or modified under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Net::SNMP, Net::SNMP::Interfaces::Details.</p>
