---

title: "ssh-keyscan(1)"
name: "ssh-keyscan"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-keyscan/"
description: "ssh-keyscan – gather SSH public keys from servers"
---

<p><code>ssh-keyscan</code> – gather SSH public keys from servers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ssh-keyscan</code></td> <td>[<code>-46cDHqv</code>] [<code>-f</code> <var>file</var>] [<code>-O</code> <var>option</var>] [<code>-p</code> <var>port</var>] [<code>-T</code> <var>timeout</var>] [<code>-t</code> <var>type</var>] [<var>host</var> | <var>addrlist namelist</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ssh-keyscan</code> is a utility for gathering the public SSH host keys of a number of hosts. It was designed to aid in building and verifying ssh_known_hosts files, the format of which is documented in <a href="/docs/linux/man/8-sshd/">sshd</a>(8). <code>ssh-keyscan</code> provides a minimal interface suitable for use by shell and perl scripts.</p>
<p><code>ssh-keyscan</code> uses non-blocking socket I/O to contact as many hosts as possible in parallel, so it is very efficient. The keys from a domain of 1,000 hosts can be collected in tens of seconds, even when some of those hosts are down or do not run <a href="/docs/linux/man/8-sshd/">sshd</a>(8). For scanning, one does not need login access to the machines that are being scanned, nor does the scanning process involve any encryption.</p>
<p>Hosts to be scanned may be specified by hostname, address or by CIDR network range (e.g. 192.168.16/28). If a network range is specified, then all addresses in that range will be scanned.</p>
<p><code>ssh-keyscan</code> cannot verify the authenticity of the host keys it obtains, and an attacker on the network with the ability to intercept traffic could substitute their own host keys to enable impersonation of servers. Because of this, <code>ssh-keyscan</code> output should be verified out of band, or only used directly for host authentication if the network is trusted.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-4</code></dt> 
<dd>Force <code>ssh-keyscan</code> to use IPv4 addresses only.</dd> 
<dt><code>-6</code></dt> 
<dd>Force <code>ssh-keyscan</code> to use IPv6 addresses only.</dd> 
<dt><code>-c</code></dt> 
<dd>Request certificates from target hosts instead of plain keys.</dd> 
<dt><code>-D</code></dt> 
<dd>Print keys found as SSHFP DNS records. The default is to print keys in a format usable as an <a href="/docs/linux/man/1-ssh/">ssh</a>(1) known_hosts file.</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>Read hosts or “addrlist namelist” pairs from <var>file</var>, one per line. If ‘-’ is supplied instead of a filename, <code>ssh-keyscan</code> will read from the standard input. Names read from a file must start with an address, hostname or CIDR network range to be scanned. Addresses and hostnames may optionally be followed by comma-separated name or address aliases that will be copied to the output. For example: <pre>192.168.11.0/24
10.20.1.1
happy.example.org
10.0.0.1,sad.example.org</pre> </dd> 
<dt><code>-H</code></dt> 
<dd>Hash all hostnames and addresses in the output. Hashed names may be used normally by <a href="/docs/linux/man/1-ssh/">ssh</a>(1) and <a href="/docs/linux/man/8-sshd/">sshd</a>(8), but they do not reveal identifying information should the file's contents be disclosed.</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>Specify a key/value option. At present, only a single option is supported: <dl> 
<dt><code>hashalg</code>=<var>algorithm</var></dt> 
<dd>Selects a hash algorithm to use when printing SSHFP records using the <code>-D</code> flag. Valid algorithms are “sha1” and “sha256”. The default is to print both.</dd> </dl> </dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>Connect to <var>port</var> on the remote host.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode: do not print server host name and banners in comments.</dd> 
<dt><code>-T</code> <var>timeout</var></dt> 
<dd>Set the timeout for connection attempts. If <var>timeout</var> seconds have elapsed since a connection was initiated to a host or since the last time anything was read from that host, the connection is closed and the host in question considered unavailable. The default is 5 seconds.</dd> 
<dt><code>-t</code> <var>type</var></dt> 
<dd>Specify the type of the key to fetch from the scanned hosts. The possible values are “ecdsa”, “ed25519”, “ecdsa-sk”, “ed25519-sk”, or “rsa”. Multiple values may be specified by separating them with commas. The default is to fetch all the above key types.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode: print debugging messages about progress.</dd>
</dl>
<p>If an ssh_known_hosts file is constructed using <code>ssh-keyscan</code> without verifying the keys, users will be vulnerable to <i>man in the middle</i> attacks. On the other hand, if the security model allows such a risk, <code>ssh-keyscan</code> can help in the detection of tampered keyfiles or man in the middle attacks which have begun after the ssh_known_hosts file was created.</p> <h2>FILES</h2>
<p>/etc/ssh/ssh_known_hosts</p> <h2>EXAMPLES</h2>
<p>Print the RSA host key for machine <var>hostname</var>:</p>

<p><code>$ ssh-keyscan -t rsa hostname</code></p>
<p>Search a network range, printing all supported key types:</p>

<p><code>$ ssh-keyscan 192.168.0.64/25</code></p>
<p>Find all hosts from the file ssh_hosts which have new or different keys from those in the sorted file ssh_known_hosts:</p> <pre>$ ssh-keyscan -t rsa,ecdsa,ed25519 -f ssh_hosts | \
	sort -u - ssh_known_hosts | diff ssh_known_hosts -</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p>
<p><cite>Using DNS to Securely Publish Secure Shell (SSH) Key Fingerprints, RFC 4255, 2006.</cite></p> <h2>AUTHORS</h2>
<p>David Mazieres &lt;<a href="mailto:dm@lcs.mit.edu">dm@lcs.mit.edu</a>&gt; wrote the initial version, and Wayne Davison &lt;<a href="mailto:wayned@users.sourceforge.net">wayned@users.sourceforge.net</a>&gt; added support for protocol version 2.</p>
