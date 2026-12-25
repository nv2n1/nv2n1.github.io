---
title: "openvpn-examples(5)"
name: "openvpn-examples"
section: "5"
letter: "o"
url: "/docs/linux/man/5-openvpn-examples/"
description: "openvpn examples – Secure IP tunnel daemon"
---

<p>openvpn examples - Secure IP tunnel daemon</p> <h2>INTRODUCTION</h2>
<p>This man page gives a few simple examples to create OpenVPN setups and configuration files.</p> <h2>Small OpenVPN setup with peer-fingerprint</h2>
<p>This section consists of instructions how to build a small OpenVPN setup with the <b>peer-fingerprint</b> option. This has the advantage of being easy to setup and should be suitable for most small lab and home setups without the need for a PKI. For bigger scale setup setting up a PKI (e.g. via easy-rsa) is still recommended.</p>
<p>Both server and client configuration can be further modified to customise the setup.</p> <h3>Server setup</h3> <dl> 
<dt>1.</dt> 
<dd>Install openvpn <p>Compile from source-code (see <b>INSTALL</b> file) or install via a distribution (apt/yum/ports) or via installer (Windows).</p> </dd> 
<dt>2.</dt> 
<dd>Generate a self-signed certificate for the server:</dd>
</dl> 
<pre>openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:secp384r1 -keyout server.key -out server.crt -nodes -sha256 -days 3650 -subj '/CN=server'
</pre>
<dl> 
<dt>3.</dt> 
<dd>Generate SHA256 fingerprint of the server certificate <p>Use the OpenSSL command line utility to view the fingerprint of just created certificate:</p> </dd>
</dl> 
<pre>openssl x509 -fingerprint -sha256 -in server.crt -noout
</pre>
<p>This outputs something similar to:</p> 
<pre>SHA256 Fingerprint=00:11:22:33:44:55:66:77:88:99:aa:bb:cc:dd:ee:ff:00:11:22:33:44:55:66:77:88:99:aa:bb:cc:dd:ee:ff
</pre>
<dl> 
<dt>4.</dt> 
<dd>Write a server configuration (<b>server.conf</b>):</dd>
</dl> 
<pre># The server certificate we created in step 1
cert server.crt
key server.key
dh none
dev tun
# Listen on IPv6+IPv4 simultaneously
proto udp6
# The ip address the server will distribute
server 10.8.0.0 255.255.255.0
server-ipv6 fd00:6f76:706e::/64
# A tun-mtu of 1400 avoids problems of too big packets after VPN encapsulation
tun-mtu 1400
# The fingerprints of your clients. After adding/removing one here restart the
# server
&lt;peer-fingerprint&gt;
&lt;/peer-fingerprint&gt;
# Notify clients when you restart the server to reconnect quickly
explicit-exit-notify 1
# Ping every 60s, restart if no data received for 5 minutes
keepalive 60 300
# Uncomment the line below if you want to have persistent IP addresses
# ifconfig-pool-persist  /etc/openvpn/server/ipp.txt
# Uncomment the line below to push a DNS server to clients
# push &quot;dhcp-option DNS 1.1.1.1&quot;
</pre>
<dl> 
<dt>5.</dt> 
<dd>Add at least one client as described in the client section.</dd> 
<dt>6.</dt> 

</dl> <dl> 
<dt><b>Start the server.</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>On systemd based distributions move <b>server.crt</b>, <b>server.key</b> and <b>server.conf</b> to <b>/etc/openvpn/server</b> and start it via systemctl:</dd>
</dl> 
<pre>sudo mv server.conf server.key server.crt /etc/openvpn/server
sudo systemctl start openvpn-server@server
</pre>
<h3>Adding a client</h3> <dl> 
<dt>1.</dt> 
<dd>Install OpenVPN</dd> 
<dt>2.</dt> 
<dd>Generate a self-signed certificate for the client. In this example the client name is alice. Each client should have a unique name. Replace alice with a different name for each client.</dd>
</dl> 
<pre>openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:secp384r1 -keyout - -nodes -sha256 -days 3650 -subj '/CN=alice'
</pre>
<p>This generate a certificate and a key for the client. The output of the command will look something like this:</p> 
<pre>-----BEGIN PRIVATE KEY-----
[base64 content]
-----END PRIVATE KEY-----
-----
-----BEGIN CERTIFICATE-----
[base 64 content]
-----END CERTIFICATE-----
</pre>
<dl> 
<dt>3.</dt> 
<dd>Create a new client configuration file. In this example we will name the file <b>alice.ovpn</b>:</dd>
</dl> 
<pre># The name of your server to connect to
remote yourserver.example.net
client
# use a random source port instead the fixed 1194
nobind
# Uncomment the following line if you want to route
# all traffic via the VPN
# redirect-gateway def1 ipv6
# To set a DNS server
# dhcp-option DNS 192.168.234.1
&lt;key&gt;
-----BEGIN PRIVATE KEY-----
[Insert here the key created in step 2]
-----END PRIVATE KEY-----
&lt;/key&gt;
&lt;cert&gt;
-----BEGIN CERTIFICATE-----
[Insert here the certificate created in step 2]
-----END CERTIFICATE-----
&lt;/cert&gt;
# This is the fingerprint of the server that we trust. We generated this fingerprint
# in step 2 of the server setup
peer-fingerprint 00:11:22:33:44:55:66:77:88:99:aa:bb:cc:dd:ee:ff:00:11:22:33:44:55:66:77:88:99:aa:bb:cc:dd:ee:ff
# The tun-mtu of the client should match the server MTU
tun-mtu 1400
dev tun
</pre>
<dl> 
<dt>4.</dt> 
<dd>Generate the fingerprint of the client certificate. For that we will let OpenSSL read the client configuration file as the x509 command will ignore anything that is not between the begin and end markers of the certificate:</dd>
</dl> 
<pre>openssl x509 -fingerprint -sha256 -noout -in alice.ovpn
</pre>
<p>This will again output something like:</p> 
<pre>SHA256 Fingerprint=ff:ee:dd:cc:bb:aa:99:88:77:66:55:44:33:22:11:00:ff:ee:dd:cc:bb:aa:99:88:77:66:55:44:33:22:11:00
</pre>
<dl> 
<dt>5.</dt> 
<dd>Edit the <b>server.conf</b> configuration file and add this new client fingerprint as additional line between <b>&lt;peer-fingerprint&gt;</b> and <b>&lt;/peer-fingerprint&gt;</b> <p>After adding <i>two</i> clients the part of configuration would look like this:</p> </dd>
</dl> 
<pre>&lt;peer-fingerprint&gt;
ff:ee:dd:cc:bb:aa:99:88:77:66:55:44:33:22:11:00:ff:ee:dd:cc:bb:aa:99:88:77:66:55:44:33:22:11:00
99:88:77:66:55:44:33:22:11:00:ff:ee:dd:cc:bb:aa:99:88:77:66:55:44:33:22:11:00:88:77:66:55:44:33
&lt;/peer-fingerprint&gt;
</pre>
<dl> 
<dt>6.</dt> 
<dd>(optional) if the client is an older client that does not support the <b>peer-fingerprint</b> (e.g. OpenVPN 2.5 and older, OpenVPN Connect 3.3 and older), the client config <b>alice.ovpn</b> can be modified to still work with these clients. <p>Remove the line starting with <b>peer-fingerprint</b>. Then add a new <b>&lt;ca&gt;</b> section at the end of the configuration file with the contents of the <b>server.crt</b> created in step 2 of the server setup. The end of <b>alice.ovpn</b> file should look like:</p> </dd>
</dl> 
<pre>[...]  # Beginning of the file skipped
&lt;/cert&gt;
# The tun-mtu of the client should match the server MTU
tun-mtu 1400
dev tun
&lt;ca&gt;
[contents of the server.crt]
&lt;/ca&gt;
</pre>
<p>Note that we put the <b>&lt;ca&gt;</b> section after the <b>&lt;cert&gt;</b> section to make the fingerprint generation from step 4 still work since it will only use the first certificate it finds.</p>
<dl> 
<dt>7.</dt> 
<dd>Import the file into the OpenVPN client or just use the <b>openvpn alice.ovpn</b> to start the VPN.</dd>
</dl><h2>EXAMPLES</h2>
<p>Prior to running these examples, you should have OpenVPN installed on two machines with network connectivity between them. If you have not yet installed OpenVPN, consult the INSTALL file included in the OpenVPN distribution.</p> <h3>Firewall Setup:</h3>
<p>If firewalls exist between the two machines, they should be set to forward the port OpenVPN is configured to use, in both directions. The default for OpenVPN is 1194/udp. If you do not have control over the firewalls between the two machines, you may still be able to use OpenVPN by adding <b>--ping 15</b> to each of the <b>openvpn</b> commands used below in the examples (this will cause each peer to send out a UDP ping to its remote peer once every 15 seconds which will cause many stateful firewalls to forward packets in both directions without an explicit firewall rule).</p>
<p>Please see your operating system guides for how to configure the firewall on your systems.</p> <h3>VPN Address Setup:</h3>
<p>For purposes of our example, our two machines will be called <b>bob.example.com</b> and <b>alice.example.com</b>. If you are constructing a VPN over the internet, then replace <b>bob.example.com</b> and <b>alice.example.com</b> with the internet hostname or IP address that each machine will use to contact the other over the internet.</p>
<p>Now we will choose the tunnel endpoints. Tunnel endpoints are private IP addresses that only have meaning in the context of the VPN. Each machine will use the tunnel endpoint of the other machine to access it over the VPN. In our example, the tunnel endpoint for bob.example.com will be 10.4.0.1 and for alice.example.com, 10.4.0.2.</p>
<p>Once the VPN is established, you have essentially created a secure alternate path between the two hosts which is addressed by using the tunnel endpoints. You can control which network traffic passes between the hosts (a) over the VPN or (b) independently of the VPN, by choosing whether to use (a) the VPN endpoint address or (b) the public internet address, to access the remote host. For example if you are on bob.example.com and you wish to connect to <b>alice.example.com</b> via <b>ssh</b> without using the VPN (since <b>ssh</b> has its own built-in security) you would use the command <b>ssh alice.example.com</b>. However in the same scenario, you could also use the command <b>telnet 10.4.0.2</b> to create a telnet session with alice.example.com over the VPN, that would use the VPN to secure the session rather than <b>ssh</b>.</p>
<p>You can use any address you wish for the tunnel endpoints but make sure that they are private addresses (such as those that begin with 10 or 192.168) and that they are not part of any existing subnet on the networks of either peer, unless you are bridging. If you use an address that is part of your local subnet for either of the tunnel endpoints, you will get a weird feedback loop.</p> <h3>Example 1: A simple tunnel without security (not recommended)</h3>
<p>Since <b>tun</b> is the default device type, <b>--dev</b> is optional; when it is omitted OpenVPN creates a dynamically-named <b>tunX</b> device. The examples below still name the device (<b>--dev tun1</b>) explicitly for clarity.</p>
<p>On bob:</p> 
<pre>openvpn --remote alice.example.com --dev tun1 \
         --ifconfig 10.4.0.1 10.4.0.2 --verb 9
</pre>
<p>On alice:</p> 
<pre>openvpn --remote bob.example.com --dev tun1 \
         --ifconfig 10.4.0.2 10.4.0.1 --verb 9
</pre>
<p>Now verify the tunnel is working by pinging across the tunnel.</p>
<p>On bob:</p> 
<pre>ping 10.4.0.2
</pre>
<p>On alice:</p> 
<pre>ping 10.4.0.1
</pre>
<p>The <b>--verb 9</b> option will produce verbose output, similar to the <b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a></b>(8) program. Omit the <b>--verb 9</b> option to have OpenVPN run quietly.</p> <h3>Example 2: A tunnel with self-signed certificates and fingerprint</h3>
<p>First build a self-signed certificate on bob and display its fingerprint.</p> 
<pre>openssl req -x509 -newkey ec:&lt;(openssl ecparam -name secp384r1) -keyout bob.pem -out bob.pem -nodes -sha256 -days 3650 -subj '/CN=bob'
openssl x509 -noout -sha256 -fingerprint -in bob.pem
</pre>
<p>and the same on alice:</p> 
<pre>openssl req -x509 -newkey ec:&lt;(openssl ecparam -name secp384r1) -keyout alice.pem -out alice.pem -nodes -sha256 -days 3650 -subj '/CN=alice'
openssl x509 -noout -sha256 -fingerprint -in alice.pem
</pre>
<p>These commands will build a text file called <b>bob.pem</b> or <b>alice.pem</b> (in ascii format) that contain both self-signed certificate and key and show the fingerprint of the certificates. Transfer the fingerprints over a secure medium such as by using the <b><a href="/docs/linux/man/1-scp/">scp</a></b>(1) or <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) program.</p>
<p>On bob:</p> 
<pre>openvpn --ifconfig 10.4.0.1 10.4.0.2 --tls-server --dev tun --dh none \
        --cert bob.pem --key bob.pem --cipher AES-256-GCM \
        --peer-fingerprint &quot;$fingerprint_of_alices_cert&quot;
</pre>
<p>On alice:</p> 
<pre>openvpn --remote bob.example.com --tls-client --dev tun1   \
        --ifconfig 10.4.0.2 10.4.0.1 --cipher AES-256-GCM  \
        --cert alice.pem --key alice.pem                   \
        --peer-fingerprint &quot;$fingerprint_of_bobs_cert&quot;
</pre>
<p>Now verify the tunnel is working by pinging across the tunnel.</p>
<p>On bob:</p> 
<pre>ping 10.4.0.2
</pre>
<p>On alice:</p> 
<pre>ping 10.4.0.1
</pre>
<p>Note: This example use a elliptic curve (<b>secp384</b>), which allows <b>--dh</b> to be set to <b>none</b>.</p> <h3>Example 3: A tunnel with full PKI and TLS-based security</h3>
<p>For this test, we will designate <b>bob</b> as the TLS client and <b>alice</b> as the TLS server.</p> <dl> 
<dt><b><i>Note:</i></b></dt> 
<dd>The client or server designation only has meaning for the TLS subsystem. It has no bearing on OpenVPN's peer-to-peer, UDP-based communication model.*</dd>
</dl><p>First, build a separate certificate/key pair for both bob and alice (see above where <b>--cert</b> is discussed for more info). Then construct Diffie Hellman parameters (see above where <b>--dh</b> is discussed for more info). You can also use the included test files <b>client.crt</b>, <b>client.key</b>, <b>server.crt</b>, <b>server.key</b> and <b>ca.crt</b>. The <b>.crt</b> files are certificates/public-keys, the <b>.key</b> files are private keys, and <b>ca.crt</b> is a certification authority who has signed both <b>client.crt</b> and <b>server.crt</b>. For Diffie Hellman parameters you can use the included file <b>dh2048.pem</b>.</p> <dl> 
<dt><b><i>WARNING:</i></b></dt> 
<dd>All client, server, and certificate authority certificates and keys included in the OpenVPN distribution are totally insecure and should be used for testing only.</dd>
</dl><p>On bob:</p> 
<pre>openvpn --remote alice.example.com --dev tun1    \
        --ifconfig 10.4.0.1 10.4.0.2             \
        --tls-client --ca ca.crt                 \
        --cert client.crt --key client.key       \
        --reneg-sec 60 --verb 5
</pre>
<p>On alice:</p> 
<pre>openvpn --remote bob.example.com --dev tun1      \
        --ifconfig 10.4.0.2 10.4.0.1             \
        --tls-server --dh dh1024.pem --ca ca.crt \
        --cert server.crt --key server.key       \
        --reneg-sec 60 --verb 5
</pre>
<p>Now verify the tunnel is working by pinging across the tunnel.</p>
<p>On bob:</p> 
<pre>ping 10.4.0.2
</pre>
<p>On alice:</p> 
<pre>ping 10.4.0.1
</pre>
<p>Notice the <b>--reneg-sec 60</b> option we used above. That tells OpenVPN to renegotiate the data channel keys every minute. Since we used <b>--verb 5</b> above, you will see status information on each new key negotiation.</p>
<p>For production operations, a key renegotiation interval of 60 seconds is probably too frequent. Omit the <b>--reneg-sec 60</b> option to use OpenVPN's default key renegotiation interval of one hour.</p> <h3>Routing:</h3>
<p>Assuming you can ping across the tunnel, the next step is to route a real subnet over the secure tunnel. Suppose that bob and alice have two network interfaces each, one connected to the internet, and the other to a private network. Our goal is to securely connect both private networks. We will assume that bob's private subnet is <i>10.0.0.0/24</i> and alice's is <i>10.0.1.0/24</i>.</p>
<p>First, ensure that IP forwarding is enabled on both peers. On Linux, enable routing:</p> 
<pre>echo 1 &gt; /proc/sys/net/ipv4/ip_forward
</pre>
<p>This setting is not persistent. Please see your operating systems documentation how to properly configure IP forwarding, which is also persistent through system boots.</p>
<p>If your system is configured with a firewall. Please see your operating systems guide on how to configure the firewall. You typically want to allow traffic coming from and going to the tun/tap adapter OpenVPN is configured to use.</p>
<p>On bob:</p> 
<pre>route add -net 10.0.1.0 netmask 255.255.255.0 gw 10.4.0.2
</pre>
<p>On alice:</p> 
<pre>route add -net 10.0.0.0 netmask 255.255.255.0 gw 10.4.0.1
</pre>
<p>Now any machine on the <i>10.0.0.0/24</i> subnet can access any machine on the <i>10.0.1.0/24</i> subnet over the secure tunnel (or vice versa).</p>
<p>In a production environment, you could put the route command(s) in a script and execute with the <b>--up</b> option.</p>
