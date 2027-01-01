---
title: "Net::EmptyPort(3)"
name: "net-emptyport"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-emptyport/"
description: "Net::EmptyPort – find a free TCP/UDP port"
---

<p>Net::EmptyPort – find a free TCP/UDP port</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::EmptyPort qw(empty_port check_port);
    # get a socket listening on a random free port
    my $socket = listen_socket();
    # get a random free port
    my $port = empty_port();
    # check if a port is already used
    if (check_port(5000)) {
        say "Port 5000 already in use";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Net::EmptyPort helps finding an empty TCP/UDP port.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;listen_socket()&quot;</dt> 
 
<dt>&quot;listen_socket(\%args)&quot;</dt> 
<dd> <pre>    my $socket = listen_socket();
    </pre> <p>Returns a socket listening on a free port.</p> <p>The function recognizes the following keys in the hashref argument.</p> </dd>
</dl> <dl> 
<dt>&quot;host&quot;</dt> 
<dd>The address on which to listen. Default is 127.0.0.1.</dd> 
<dt>&quot;proto&quot;</dt> 
<dd>Name of the protocol. Default is &quot;tcp&quot;. You can get an UDP socket by specifying &quot;udp&quot;.</dd>
</dl> 
<dl> 
<dt>&quot;empty_port()&quot;</dt> 
 
<dt>&quot;empty_port(\%args)&quot;</dt> 
 
<dt>&quot;empty_port($port)&quot;</dt> 
 
<dt>&quot;empty_port($port, $proto)&quot;</dt> 
<dd> <pre>    my $port = empty_port();
    </pre> <p>Returns a port number that is NOT in use.</p> <p>The function recognizes the following keys when given a hashref as the argument.</p> </dd>
</dl> <dl> 
<dt>&quot;host&quot;</dt> 
<dd>specifies the address on which the search should be performed. Default is 127.0.0.1.</dd> 
<dt>&quot;port&quot;</dt> 
<dd>Lower bound of the search for an empty port. If omitted, the function searches for an empty port within 49152..65535. <p>See &lt;http://www.iana.org/assignments/port-numbers&gt;</p> </dd> 
<dt>&quot;proto&quot;</dt> 
<dd>Name of the protocol. Default is &quot;tcp&quot;. You can find an empty UDP port by specifying &quot;udp&quot;.</dd>
</dl> <p>To maintain backwards compatibility, the function accepts scalar arguments as well. For example, you can also find an empty UDP port by specifying the protocol as the second parameter:</p>

<pre>    my $port = empty_port(1024, 'udp');
    # use 49152..65535 range
    my $port = empty_port(undef, 'udp');
</pre> <dl> 
<dt>&quot;check_port(\%args)&quot;</dt> 
 
<dt>&quot;check_port($port)&quot;</dt> 
 
<dt>&quot;check_port($port, $proto)&quot;</dt> 
<dd> <pre>    my $true_or_false = check_port(5000);
    </pre> <p>Checks if the given port is already in use. Returns true if it is in use (i.e. if the port is NOT free). Returns false if the port is free.</p> <p>The function recognizes the following keys when given a hashref as the argument.</p> <p>When UDP is specified as the protocol, the `check_port` function sends a probe UDP packet to the designated port to see if an ICMP error message is returned, which indicates that the port is unassigned. The port is assumed to be assigned, unless such response is observed within 0.1 seconds.</p> </dd>
</dl> <dl> 
<dt>&quot;host&quot;</dt> 
<dd>specifies the address on which the search should be performed. Default is 127.0.0.1.</dd> 
<dt>&quot;port&quot;</dt> 
<dd>specifies the port to check. This argument is mandatory.</dd> 
<dt>&quot;proto&quot;</dt> 
<dd>name of the protocol. Default is &quot;tcp&quot;.</dd>
</dl> <p>To maintain backwards compatibility, the function accepts scalar arguments as well in the form described above.</p> <dl> 
<dt>&quot;wait_port(\%args)&quot;</dt> 
 
<dt>&quot;wait_port($port)&quot;</dt> 
 
<dt>&quot;wait_port($port, $max_wait)&quot;</dt> 
 
<dt>&quot;wait_port($port, $max_wait, $proto)&quot;</dt> 
<dd>Waits until a particular port becomes ready to connect to. Returns true if the port becomes ready, or false if otherwise. <p>The function recognizes the following keys when given a hashref as the argument.</p> </dd>
</dl> <dl> 
<dt>&quot;host&quot;</dt> 
<dd>specifies the address on which the search should be performed. Default is 127.0.0.1.</dd> 
<dt>&quot;port&quot;</dt> 
<dd>specifies the port to check. This argument is mandatory.</dd> 
<dt>&quot;max_wait&quot;</dt> 
<dd>maximum seconds to wait for (default is 10 seconds). Pass a negative value to wait infinitely.</dd> 
<dt>&quot;proto&quot;</dt> 
<dd>name of the protocol. Default is &quot;tcp&quot;.</dd>
</dl> <p>To maintain backwards compatibility, the function accepts scalar arguments as well in the form described above.</p>
<p><b>Incompatible changes</b>: Before 2.0, &quot;wait_port($port:Int[, $sleep:Number, $retry:Int, $proto:String])&quot; is a signature.</p> <dl> 
<dt>&quot;can_bind($host)&quot;</dt> 
 
<dt>&quot;can_bind($host, $port)&quot;</dt> 
 
<dt>&quot;can_bind($host, $port, $proto)&quot;</dt> 
<dd>Checks if the application is capable of binding to given port.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom@gmail.com&gt;</p> <h2>THANKS TO</h2>
<p>kazuhooku</p>
<p>dragon3</p>
<p>charsbar</p>
<p>Tatsuhiko Miyagawa</p>
<p>lestrrat</p>  <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
