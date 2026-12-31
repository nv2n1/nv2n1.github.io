---

title: "knsupdate(1)"
name: "knsupdate"
section: "1"
letter: "k"
url: "/docs/linux/man/1-knsupdate/"
description: "knsupdate – Dynamic DNS update utility"
---

<p>knsupdate – Dynamic DNS update utility</p> <h2>SYNOPSIS</h2>
<p>knsupdate [-v] [options] [filename]</p><p>knsupdate [-q] [quic_options] [options] [filename]</p><h2>DESCRIPTION</h2>
<p>This utility sends Dynamic DNS update messages to a DNS server. Update content is read from a file (if the parameter <i>filename</i> is given) or from the standard input.</p>
<p>The format of updates is textual and is made up of commands. Every command is placed on the separate line of the input. Lines starting with a semicolon are comments and are not processed.</p> <h3>Parameters</h3> <dl> 
<dt><b><i>filename</i></b></dt> 
<dd>Path to the file with knsupdate commands.</dd>
</dl><h3>Options</h3> <dl> 
<dt><b>-T</b>, <b>--tcp</b></dt> 
<dd>Use a TCP connection. (<b>-v</b> can be used for compatibility with nsupdate).</dd> 
<dt><b>-S</b>, <b>--tls</b></dt> 
<dd>Use a TLS connection.</dd> 
<dt><b>-Q</b>, <b>--quic</b></dt> 
<dd>Use a QUIC connection.</dd> 
<dt><b>-p</b>, <b>--port</b> <i>number</i></dt> 
<dd>Set the port to use for connections to the server (if not explicitly specified in the update). The default is 53 for UDP/TCP or 853 for QUIC.</dd> 
<dt><b>-r</b>, <b>--retry</b> <i>count</i></dt> 
<dd>The number of retries for UDP requests. The default is 3.</dd> 
<dt><b>-t</b>, <b>--timeout</b> <i>seconds</i></dt> 
<dd>The total timeout (for all UDP update tries) of the update request in seconds. The default is 12. If set to zero, the timeout is infinite.</dd> 
<dt><b>-y</b>, <b>--tsig</b> [<i>alg</i>:]<i>name</i>:<i>key</i></dt> 
<dd>Use the TSIG key with a name <i>name</i> to authenticate the request. The <i>alg</i> part specifies the algorithm (the default is hmac-sha256) and <i>key</i> specifies the shared secret encoded in Base64.</dd> 
<dt><b>-k</b>, <b>--tsigfile</b> <i>path</i></dt> 
<dd>Use the TSIG key stored in a file <i>keyfile</i> to authenticate the request. The file should contain the key in the same format, which is accepted by the <b>-y</b> option.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable debug messages.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the program help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version. The option <b>-VV</b> makes the program print the compile time configuration summary.</dd>
</dl><h3>QUIC/TLS options</h3> <dl> 
<dt><b>-H</b>, <b>--hostname</b> <i>string</i></dt> 
<dd>Enable remote server hostname validation.</dd> 
<dt><b>-P</b>, <b>--pin</b> <i>base64</i></dt> 
<dd>Use Out-of-Band key-pinned privacy profile (RFC 7858#section-4.2). The PIN must be a Base64 encoded SHA-256 hash of the X.509 SubjectPublicKeyInfo. Can be specified multiple times.</dd> 
<dt><b>-A</b>, <b>--ca</b> [<i>path</i>]</dt> 
<dd>Enable certificate validation. Certification authority certificates are loaded from the specified PEM file (default is system certificate storage if no argument is provided). Can be specified multiple times.</dd> 
<dt><b>-E</b>, <b>--certfile</b> <i>path</i></dt> 
<dd>Path to a client certificate file.</dd> 
<dt><b>-K</b>, <b>--keyfile</b> <i>path</i></dt> 
<dd>Path to a client key file.</dd> 
<dt><b>-s</b>, <b>--sni</b> <i>string</i></dt> 
<dd>Use specified Server Name Indication.</dd>
</dl><h3>Commands</h3> <dl> 
<dt><b>server</b> <i>name</i> [<i>port</i>]</dt> 
<dd>Specifies a receiving server of the dynamic update message. The <i>name</i> parameter can be either a host name or an IP address. If the <i>port</i> is not specified, the default port is used. The default port value can be controlled using the <b>-p</b> program option.</dd> 
<dt><b>local</b> <i>address</i> [<i>port</i>]</dt> 
<dd>Specifies outgoing <i>address</i> and <i>port</i>. If no local is specified, the address and port are set by the system automatically. The default port number is 0.</dd> 
<dt><b>zone</b> <i>name</i></dt> 
<dd>Specifies that all updates are done within a zone <i>name</i>. The zone name doesn't have a default and must be set explicitly.</dd> 
<dt><b>origin</b> <i>name</i></dt> 
<dd>Specifies fully qualified domain name suffix which is appended to non-fqd owners in update commands. The default is the terminal label (<b>.</b>).</dd> 
<dt><b>class</b> <i>name</i></dt> 
<dd>Sets <i>name</i> as the default class for all updates. If not used, the default class is IN.</dd> 
<dt><b>ttl</b> <i>value</i></dt> 
<dd>Sets <i>value</i> as the default TTL (in seconds). If not used, the default value is 3600.</dd> 
<dt><b>key</b> [<i>alg</i>:]<i>name</i> <i>key</i></dt> 
<dd>Specifies the TSIG <i>key</i> named <i>name</i> to authenticate the request. An optional <i>alg</i> algorithm can be specified. This command has the same effect as the program option <b>-y</b>.</dd> 
<dt>[<b>prereq</b>] <b>nxdomain</b> <i>name</i></dt> 
<dd>Adds a prerequisite for a non-existing record owned by <i>name</i>.</dd> 
<dt>[<b>prereq</b>] <b>yxdomain</b> <i>name</i></dt> 
<dd>Adds a prerequisite for an existing record owned by <i>name</i>.</dd> 
<dt>[<b>prereq</b>] <b>nxrrset</b> <i>name</i> [<i>class</i>] <i>type</i></dt> 
<dd>Adds a prerequisite for a non-existing record of the <i>type</i> owned by <i>name</i>. Internet <i>class</i> is expected.</dd> 
<dt>[<b>prereq</b>] <b>yxrrset</b> <i>name</i> [<i>class</i>] <i>type</i> [<i>data</i>]</dt> 
<dd>Adds a prerequisite for an existing record of the <i>type</i> owned by <i>name</i> with optional <i>data</i>. Internet <i>class</i> is expected.</dd> 
<dt>[<b>update</b>] <b>add</b> <i>name</i> [<i>ttl</i>] [<i>class</i>] <i>type</i> <i>data</i></dt> 
<dd>Adds a request to add a new resource record into the zone. Please note that if the <i>name</i> is not fully qualified domain name, the current origin name is appended to it.</dd> 
<dt>[<b>update</b>] <b>del</b>[<b>ete</b>] <i>name</i> [<i>ttl</i>] [<i>class</i>] [<i>type</i>] [<i>data</i>]</dt> 
<dd>Adds a request to remove all (or matching <i>class</i>, <i>type</i> or <i>data</i>) resource records from the zone. There is the same requirement for the <i>name</i> parameter as in <b>update add</b> command. The <i>ttl</i> item is ignored.</dd> 
<dt><b>show</b></dt> 
<dd>Displays current content of the update message.</dd> 
<dt><b>send</b></dt> 
<dd>Sends the current update message and cleans the list of updates.</dd> 
<dt><b>answer</b></dt> 
<dd>Displays the last answer from the server.</dd> 
<dt><b>debug</b></dt> 
<dd>Enable debugging. This command has the same meaning as the <b>-d</b> program option.</dd> 
<dt><b>exit</b></dt> 
<dd>End the program.</dd>
</dl><h2>NOTES</h2>
<p>Options <b>-k</b> and <b>-y</b> can not be used simultaneously.</p>
<p>Neither <i><a href="/docs/linux/man/8-tsig-keygen/">tsig-keygen</a>(8)</i> nor <i><a href="/docs/linux/man/1-dnssec-keygen/">dnssec-keygen</a>(1)</i> keyfile formats are supported. Use <b>keymgr(8)</b> to construct a string for <b>-y</b> or the file passed to <b>-k</b>.</p>
<p>Zone name/server guessing is not supported if the zone name/server is not specified.</p>
<p>An empty line doesn't send the update.</p> <h3>Interactive mode</h3>
<p>The utility provides interactive mode with basic line editing functionality, command completion, and command history.</p>
<p>Interactive mode behavior can be customized in <i>~/.editrc</i>. Refer to <b><a href="/docs/linux/man/5-editrc/">editrc</a>(5)</b> for details.</p>
<p>Command history is saved in <i>~/.knsupdate_history</i>.</p> <h2>EXIT VALUES</h2>
<p>Exit status of 0 means successful operation. Any other exit status indicates an error.</p> <h2>EXAMPLES</h2> <dl> 
<dt>1.</dt> 
<dd>Send one update of the zone example.com to the server 192.168.1.1. The update contains two new records:</dd>
</dl> 
<pre>$ knsupdate
knsupdate&gt; server 192.168.1.1
knsupdate&gt; zone example.com.
knsupdate&gt; origin example.com.
knsupdate&gt; ttl 3600
knsupdate&gt; add test1.example.com. 7200 A 192.168.2.2
knsupdate&gt; add test2 TXT &quot;hello&quot;
knsupdate&gt; show
knsupdate&gt; send
knsupdate&gt; answer
knsupdate&gt; exit
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kdig/">kdig</a>(1)</b>, <b><a href="/docs/linux/man/1-khost/">khost</a>(1)</b>, <b>keymgr(8)</b>, <b><a href="/docs/linux/man/5-editrc/">editrc</a>(5)</b>.</p> <h2>AUTHOR</h2>
<p>CZ.NIC, z.s.p.o. and contributors &lt;https://www.knot-dns.cz/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) CZ.NIC, z.s.p.o. and contributors</p>
