---

title: "smbtorture(1)"
name: "smbtorture"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smbtorture/"
description: "smbtorture – Run a series of tests against a SMB server"
---

<p>smbtorture – Run a series of tests against a SMB server</p> <h2>SYNOPSIS</h2>
<pre><code>smbtorture {//server/share} [-d debuglevel] [-U user%pass] [-k] [-N numprocs] [-n netbios_name] [-W workgroup] [-e num files(entries)] [-O socket_options] [-m maximum_protocol] [-L] [-c CLIENT.TXT] [-t timelimit] [-C filename] [-A] [-p port] [-s seed] [-f max_failures] [-X] {BINDING-STRING|UNC} {TEST1} [TEST2] [...]</code></pre><h2>DESCRIPTION</h2>
<p>smbtorture is a testsuite that runs several tests against a SMB server. All tests are known to succeed against a Windows 2003 server (?). Smbtorture's primary goal is finding differences in implementations of the SMB protocol and testing SMB servers.</p>
<p>Any number of tests can be specified on the command-line. If no tests are specified, all tests are run.</p>
<p>If no arguments are specified at all, all available options and tests are listed.</p> <h3>Binding string format</h3>
<p>The binding string format is:</p>
<p>TRANSPORT:host[flags]</p>
<p>Where TRANSPORT is either ncacn_np for SMB, ncacn_ip_tcp for RPC/TCP or ncalrpc for local connections.</p>
<p>'host' is an IP or hostname or netbios name. If the binding string identifies the server side of an endpoint, 'host' may be an empty string.</p>
<p>'flags' can include a SMB pipe name if using the ncacn_np transport or a TCP port number if using the ncacn_ip_tcp transport, otherwise they will be auto-determined.</p>
<p>other recognised flags are:</p>
<p>sign</p>
<p>enable ntlmssp signing</p>
<p>seal</p>
<p>enable ntlmssp sealing</p>
<p>connect</p>
<p>enable rpc connect level auth (auth, but no sign or seal)</p>
<p>validate</p>
<p>enable the NDR validator</p>
<p>print</p>
<p>enable debugging of the packets</p>
<p>bigendian</p>
<p>use bigendian RPC</p>
<p>padcheck</p>
<p>check reply data for non-zero pad bytes</p>
<p>For example, these all connect to the samr pipe:</p>

<p>•ncacn_np:myserver</p>

<p>•ncacn_np:myserver[samr]</p>

<p>•ncacn_np:myserver[\\pipe\\samr]</p>

<p>•ncacn_np:myserver[/pipe/samr]</p>

<p>•ncacn_np:myserver[samr,sign,print]</p>

<p>•ncacn_np:myserver[\\pipe\\samr,sign,seal,bigendian]</p>

<p>•ncacn_np:myserver[/pipe/samr,seal,validate]</p>

<p>•ncacn_np:</p>

<p>•ncacn_np:[/pipe/samr]</p>

<p>•ncacn_ip_tcp:myserver</p>

<p>•ncacn_ip_tcp:myserver[1024]</p>

<p>•ncacn_ip_tcp:myserver[1024,sign,seal]</p>

<p>•ncalrpc:</p> <h3>UNC Format</h3>
<p>The UNC format is:</p>
<p>//server/share</p> <h2>OPTIONS</h2>
<p>-d debuglevel</p>
<p>Use the specified Samba debug level. A higher debug level means more output.</p>
<p>-U user%pass</p>
<p>Use the specified username/password combination when logging in to a remote server.</p>
<p>-k</p>
<p>Use kerberos when authenticating.</p>
<p>-W workgroup</p>
<p>Use specified name as our workgroup name.</p>
<p>-n netbios_name</p>
<p>Use specified name as our NetBIOS name.</p>
<p>-O socket_options</p>
<p>Use specified socket options, equivalent of the smb.conf option “socket options”. See the <a href="/docs/linux/man/5-smb-conf/">smb.conf</a>(5) manpage for details.</p>
<p>-m max_protocol</p>
<p>Specify the maximum SMB dialect that should be used. Possible values are: CORE, COREPLUS, LANMAN1, LANMAN2, NT1</p>
<p>-s seed</p>
<p>Initialize the randomizer using <i>seed</i> as seed.</p>
<p>-L</p>
<p>Use oplocks.</p>
<p>-X</p>
<p>Enable dangerous tests. Use with care! This might crash your server...</p>
<p>-t timelimit</p>
<p>Specify the NBENCH time limit in seconds. Defaults to 600.</p>
<p>-p ports</p>
<p>Specify ports to connect to.</p>
<p>-c file</p>
<p>Read NBENCH commands from <i>file</i> instead of from CLIENT.TXT.</p>
<p>-A</p>
<p>Show not just OK or FAILED but more detailed output. Used only by DENY test at the moment.</p>
<p>-C filename</p>
<p>Load a list of UNC names from the specified filename. Smbtorture instances will connect to a random host from this list.</p>
<p>-N numprocs</p>
<p>Specify number of smbtorture processes to launch.</p>
<p>-e num_files</p>
<p>Number of entries to use in certain tests (such as creating X files) (default: 1000).</p>
<p>-f max_failures</p>
<p>Number of failures before aborting a test (default: 1).</p> <h2>VERSION</h2>
<p>This man page is correct for version 4.0 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p>Samba</p> <h2>AUTHOR</h2>
<p>This utility is part of the <b>Samba</b>[1] suite, which is developed by the global <b>Samba Team</b>[2].</p>
<p>smbtorture was written by Andrew Tridgell.</p>
<p>This manpage was written by Jelmer Vernooij.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Samba</dd>
</dl>
<p>http://www.samba.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>Samba Team</dd>
</dl>
<p>http://www.samba.org/samba/team/</p>
