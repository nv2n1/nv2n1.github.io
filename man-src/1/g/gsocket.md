---
title: "gsocket(1)"
name: "gsocket"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsocket/"
description: "gsocket – connect like there is no firewall. Securely."
---

<p><code>gsocket</code> – connect like there is no firewall. Securely.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gsocket</code></td> <td>[<code>-qT</code>] [<code>-s</code> <var>secret</var>] [<code>-k</code> <var>keyfile</var>] [<code>-p</code> <var>port</var>] [<var>program</var>] [<var>args ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>gsocket</code> tool can be used to enable a program to communicate through a firewall in situations where it would not be possible to establish a direct connection to another host/workstation (NATed/firewalled). The typical scenario is two workstations that are on separate private networks and behind separate firewalls. The <code>gsocket</code> tool hijacks the network library functions (such as connect() and accept()) of the program and encrypts and redirects the traffic through the Global Socket Relay Network (GSRN).</p>
<p>Neither workstation needs to open a port in their firewall nor accept incoming TCP connections.</p>
<p>The connection is end-2-end encrypted using SRP (RFC 5054) with AES-256 and a 4096 Prime. The GSRN sees only the encrypted traffic.</p>
<p>Common uses include:</p>

<ul> <li>ssh from one workstation to another</li> <li>OpenVPN between two workstations</li> <li>netcat between two workstations</li> <li>and much, much more.</li>
</ul>
<p> <br/> ...while both workstations are behind NAT and firewalled.</p>
<p>Abandon the thought of IP addresses and port numbers: Two programs should be able to communicate with each other as long as they know the same secret (rather than each other's IP address and port number). The <code>gsocket</code> tools establishes such a connection regardless and independent of the local IP address or geographical location. It does so by analyzing the program and replacing the IP Layer with its own transport through GSRN. The connection is end-2-end encrypted. The GSRN sees only the encrypted traffic.</p>
<p>The typical scenario is a client/server arrangement such as ssh and sshd: Connections by ssh to any hostname ending in '.gsocket' are redirected (through the GSRN) to the (firewalled) sshd server.</p>
<p>The redirection is done per program (and limited to that program only). The <code>gsocket</code> tool does not change the routing table and does not change the NAT nor the firewall settings. It does not require superuser privileges either.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-s</code> <var>secret</var></dt> 
<dd>A secret chosen by the user. Both ends need to use the same secret to connect.</dd> 
<dt><code>-k</code> <var>file</var></dt> 
<dd>A file containing the secret.</dd> 
<dt><code>-g</code></dt> 
<dd>Generate a secure random secret and output it to standard output.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode. Do not output any warnings or errors.</dd> 
<dt><code>-T</code></dt> 
<dd>Use TOR. The <code>gsocket</code> tool will connect through TOR to the GSRN. This requires TOR to be installed and running.</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>TCP port range of listening ports to redirect [default=all].</dd>
</dl>
<p>Connections to any hostname ending in '*.gsocket' or to the IP Address '127.31.33.7' are redirected through the GSRN.</p>
<p>Connections to any hostname ending in '*.thc' or to the IP Address '127.31.33.8' are first redirected through TOR and then through the GSRN.</p> <h2>EXAMPLES</h2>
<p><code>Example 1</code> - OpenSSH between two firewalled workstations:</p>
<p>Server:</p>
<p><code>$ gsocket -s MySecret /usr/sbin/sshd</code></p><p>Client:</p><p><code>$ gsocket -s MySecret ssh xaitax@gsocket</code></p>
<p><code>Example 2</code> - netcat between two firewalled workstations:</p>
<p>Server:</p>
<p><code>$ gsocket -s MySecret nc -lp 31337</code></p><p>Client:</p><p><code>$ gsocket -s MySecret nc gsocket 31337</code></p>
<p><code>Example 3</code> - OpenVPN between two firewalled workstations:</p>
<p>Server:</p>
<p><code>$ gsocket -s MySecret openvpn --dev tun1 --proto tcp-server --ifconfig 10.9.8.1 10.9.8.2</code></p><p>Client:</p><p><code>$ gsocket -s MySecret openvpn --dev tun1 --proto tcp-client --ifconfig 10.9.8.2 10.9.8.1 --remote gsocket</code></p>
<p><code>Example 4</code> - IRCD between two firewalled workstations:</p>
<p>Server:</p>
<p><code>$ gsocket -s MySecret inspircd --nolog --nofork</code></p><p>Client:</p><p><code>$ gsocket -s MySecret irssi -c gsocket</code></p>
<p><code>Example 5</code> - Socat between two firewalled workstations:</p>
<p>Server:</p>
<p><code>$ gsocket -s MySecret socat - TCP_LISTEN:31337</code></p><p>Client:</p><p><code>$ gsocket -s MySecret socat - TCP:gsocket:31337</code></p> <h2>SYSTEMCTL INSTALLATION</h2>
<p>It is possible to make any service/daemon accessible through any firewall. The service is then only acessible through the GSRN and only if the client knows the secret. No port or service is exposed to the public Internet and the existence of the service remains hidden. This example makes openssh-server (sshd) accessible through the GSRN. Nobody, not even the GSRN operators, have access to the port, daemon or service (they do not know the secret). The new service coexists with the existing openssh-server and does not interfere with the existing openssh-server.</p>
<p>1. Copy /etc/systemd/system/sshd to /etc/systemd/system/gs-sshd</p>
<p>2. Edit /etc/systemd/system/gs-sshd and change this line:</p>
<p><code>ExecStart=/usr/sbin/sshd -D $SSHD_OPTS</code></p><p>to</p><p><code>ExecStart=gsocket -s MySecret /usr/sbin/sshd -D $SSHD_OPTS</code></p>
<p>3. Start the newly created service</p>
<p><code># systemctl start gs-sshd</code></p>
<p>4. Check the status</p>
<p><code># systemctl status gs-sshd</code></p>
<p>5. Connect from any other host to the newly created (hidden) openssh-server:</p>
<p><code>$ gsocket -s MySecret ssh user@gsocket</code></p> <h2>TESTING</h2>
<p>The <code>gsocket</code> tool uses the LD_PRELOAD method to hijack network calls from the calling process. It then concatenates the port number to the secret and spwans a gs-netcat process to forward the TCP connection. The setup can be tested with gs-netcat.</p>
<p><code>Test 1</code> - gsocket server and gs-netcat client:</p>
<p>Server:</p>
<p><code>$ gsocket -s MySecret nc -lp 1234 # TCP port is 1234</code></p><p>Client:</p><p><code>$ gs-netcat -s 1234-MySecret # Notice `&lt;port&gt;-&lt;SECRET&gt;`</code></p>
<p><code>Test 2</code> - gsocket client and gs-netcat server:</p>
<p>Server:</p>
<p><code>$ gs-netcat -s 1234-MySecret -l</code></p><p>Client:</p><p><code>$ gsocket -s MySecret nc blah.gsocket 1234</code></p>
<p>Internally the <code>gsocket</code> tool (on the client side) forks a background gs-netcat process listening on 127.31.33.7 on a random TCP port. The <code>gsocket</code> tool then detects `nc` trying to resolve `blah.gsocket` and returns 127.31.33.7 to `nc`. The `nc` process then connects to 127.31.33.7 instead and the gs-netcat process (that got started automatically) takes the connection and forwards the traffic via the GSRN. The `nc` tool can also directly connect to 127.31.33.7 instead of blah.gsocket (for testing):</p>
<p>Client:</p>
<p><code>$ gsocket -s MySecret nc -n 127.31.33.7 1234</code></p>
<p><code>Test 3</code> - SSHD via gsocket:</p>
<p>Server:</p>
<p><code>$ gsocket -s MySecret /usr/sbin/sshd -D -p 1234</code></p><p>Client:</p><p><code>$ gs-netcat -s 1234-MySecret</code></p>
<p><code>SSH-2.0-OpenSSH_8.4p1 Debian-2</code></p>
<p>Use gs-netcat as a port-forwarder and ssh to connect:</p>
<p>Client:</p>
<p><code>$ gs-netcat -s 1234-MySecret -p 44222</code></p>
<p><code>$ ssh -p 44222 user@127.1</code></p>
<p><code>Test 4</code> - SSH via gsocket:</p>
<p>On the server start a gs-netcat port forward to forward incoming GSRN connections to the SSHD on localhost:</p>
<p>Server:</p>
<p><code>$ gs-netcat -s 22-MySecret -l -d 127.0.0.1 -p 22</code></p><p>Client:</p><p><code>$ gsocket -s MySecret ssh user@gsocket</code></p> <h2>ENVIRONMENT</h2>
<p>The following environment variables can be set to control the behavior of <code>gsocket</code></p>
<p><code>GSOCKET_SOCKS_IP</code></p>
<p><code>Specify the IP address of the TOR server (or any other SOCKS server). Use together with -T. Default is 127.0.0.1.</code></p>
<p><code>GSOCKET_SOCKS_PORT</code></p>
<p><code>The port number of the TOR server (or any other SOCKS server). Use together with -T. Default is 9050.</code></p>
<p><code>GSOCKET_ARGS</code></p>
<p><code>A string containing additional command line parameters. First the normal command line parameters are processed and then the command line parameters from GSOCKET_ARGS.</code></p> <h2>SECURITY</h2>
<p>Passing the password as command line parameter is not secure. Consider using the -k option or GSOCKET_ARGS or enter the password when prompted:</p>

<p><code>$ gsocket -k &lt;file&gt;</code></p>

<p><code>$ export GSOCKET_ARGS=&quot;-s MySecret&quot;</code></p>
<p><code>$ gsocket</code></p>
<p><code>1.</code> The security is end-2-end. This means from user-2-user (and not just to the GSRN). The GSRN relays only (encrypted) data to and from the users.</p>
<p><code>2.</code> The session is 256 bit and ephemeral. It is freshly generated for every session and generated randomly (and is not based on the password). It uses OpenSSL's SRP with AES-256 and a 4096 Prime.</p>
<p><code>3.</code> The password can be 'weak' without weakening the security of the session. A brute force attack against a weak password requires a new TCP connection for every guess.</p>
<p><code>4.</code> Do not use stupid passwords like 'password123'. Malice might pick the same (stupid) password by chance and connect. If in doubt use gs-netcat -g to generate a strong one. Alice's and Bob's password should at least be strong enough so that Malice can not guess it by chance while Alice is waiting for Bob to connect.</p>
<p><code>5.</code> If Alice shares the same password with Bob and Charlie and either one of them connects then Alice can not tell if it is Bob or Charlie who connected.</p>
<p><code>6.</code> Assume Alice shares the same password with Bob and Malice. When Alice stops listening for a connection then Malice could start to listen for the connection instead. Bob (when opening a new connection) can not tell if he is connecting to Alice or to Malice. Use -a &lt;token&gt; if you worry about this. TL;DR: When sharing the same password with a group larger than 2 then it is assumed that everyone in that group plays nicely. Otherwise use SSH over the GS/TLS connection.</p>
<p><code>7.</code> SRP has Perfect Forward Secrecy. This means that past sessions can not be decrypted even if the password becomes known.</p> <h2>NOTES</h2>
<p>The latest version is available from https://github.com/hackerschoice/gsocket/.</p> <h2>SEE ALSO</h2>
<p>gs-netcat(1), gs-sftp(1), gs-mount(1), blitz(1), <a href="/docs/linux/man/1-nc/">nc</a>(1), <a href="/docs/linux/man/1-socat/">socat</a>(1)</p> <h2>BUGS</h2>
<p>Efforts have been made to have <code>gsocket</code> &quot;do the right thing&quot; in all its various modes. If you believe that it is doing the wrong thing under whatever circumstances, please notify me (skyper@thc.org) and tell me how you think it should behave.</p>
