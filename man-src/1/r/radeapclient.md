---

title: "radeapclient(1)"
name: "radeapclient"
section: "1"
letter: "r"
url: "/docs/linux/man/1-radeapclient/"
description: "radeapclient – send EAP packets to a RADIUS server, calculate responses"
---

<p>radeapclient – send EAP packets to a RADIUS server, calculate responses</p> <h2>SYNOPSIS</h2>
<pre><code>radeapclient [-4] [-6] [-c count] [-d raddb_directory] [-f file] [-h] [-i source_ip] [-q] [-s] [-r retries] [-S file] [-t timeout] [-v] [-x] server {acct|auth} secret</code></pre><h2>DESCRIPTION</h2>
<p><b>radeapclient</b> is a radius client program. It can send arbitrary radius packets to a radius server, then shows the reply. Radeapclient differs from radclient in that if there is an EAP-MD5 challenge, then it will be responded to.</p>
<p><b>radeapclient</b> is otherwise identical to <b>radclient</b>.</p>
<p>The <i>EAP-Identity</i> attribute, if present is used to construct an EAP Identity message.</p>
<p>The <i>EAP-MD5-Password</i> attribute, if present is used to respond to an MD5 challenge.</p>
<p>No other EAP types are currently supported.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-4</dt> 
<dd>Use IPv4 (default)</dd> 
<dt>-6</dt> 
<dd>Use IPv6</dd> 
<dt>-c <i>count</i></dt> 
<dd>Send each packet <i>count</i> times.</dd> 
<dt>-d <i>raddb</i></dt> 
<dd>Set dictionary directory.</dd> 
<dt>-f <i>file</i></dt> 
<dd>Read packets from <i>file</i>, not stdin.</dd> 
<dt>-r <i>retries</i></dt> 
<dd>If timeout, retry sending the packet <i>retries</i> times.</dd> 
<dt>-t <i>timeout</i></dt> 
<dd>Wait <i>timeout</i> seconds before retrying (may be a floating point number).</dd> 
<dt>-h</dt> 
<dd>Print usage help information.</dd> 
<dt>-i <i>id</i></dt> 
<dd>Set request id to '<i>id</i>'. Values may be 0..255</dd> 
<dt>-S <i>file</i></dt> 
<dd>Read secret from <i>file</i>, not command line.</dd> 
<dt>-q</dt> 
<dd>Quiet, do not print anything out.</dd> 
<dt>-s</dt> 
<dd>Print out summary information of auth results.</dd> 
<dt>-v</dt> 
<dd>Show program version information.</dd> 
<dt>-x</dt> 
<dd>Enable debugging mode.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>A sample session that queries the remote server with an EAP-MD5 challenge.</p> 
<pre>( echo 'User-Name = &quot;bob&quot;';
  echo 'EAP-MD5-Password = &quot;hello&quot;';
  echo 'NAS-IP-Address = marajade.sandelman.ottawa.on.c';
  echo 'EAP-Code = Response';
  echo 'EAP-Id = 210';
  echo 'EAP-Type-Identity = &quot;bob&quot;;
  echo 'Message-Authenticator = 0x00';
  echo 'NAS-Port = 0' ) &gt;req.txt
radeapclient -x localhost auth testing123 &lt;req.txt</pre>
  <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-radclient/">radclient</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Richardson, &lt;mcr@sandelman.ottawa.on.ca&gt;</p>
