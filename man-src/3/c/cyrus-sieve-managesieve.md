---
title: "Cyrus::SIEVE::managesieve(3)"
name: "cyrus-sieve-managesieve"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cyrus-sieve-managesieve/"
description: "Cyrus::SIEVE::managesieve – Perl client for the SIEVE protocol"
---

<p>Cyrus::SIEVE::managesieve – Perl client for the SIEVE protocol</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cyrus::SIEVE::managesieve;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Perl module which provides a client for the SIEVE protocol. It supports SASL authentication and communication encryption, using the Cyrus SASL infrastructure.</p>
<p>It provides the following functions.</p>
<dl> 
<dt>sieve_get_handle($servername, &amp;username_cb, &amp;authname_cb, &amp;password_cb, &amp;realm_cb)</dt> 
<dd>Creates and returns a new Sieve object which can be used for communicating with the SIEVE server. The server is connected to and a login sequence is performed, using some combination of the given callbacks to fetch from the calling program any data needed for authentication. <p>The <i>servername</i> may take any of the forms</p> </dd>
</dl> <dl> 
<dt><i>hostname</i></dt> 
 
<dt><i>hostname</i>:<i>port</i></dt> 
 
<dt><i>ipv4address</i></dt> 
 
<dt><i>ipv4address</i>:<i>port</i></dt> 
 
<dt>[<i>ipv6address</i>]</dt> 
 
<dt>[<i>ipv6address</i>]:<i>port</i></dt> 

</dl> <p>If not explicitly specified in the <i>servername</i>, the port defaults to the port named &quot;sieve&quot; in the client machine's service database (for example the &quot;/etc/services&quot; files), or 4190.</p>
<p>All the callbacks are called with the following arguments</p>
<p>$string = callback($which, $prompt);</p>
<p>where <i>which</i> is one of the strings &quot;username&quot;, &quot;authname&quot;, &quot;getpass&quot;, or &quot;realm&quot; respectively, and <i>prompt</i> is a human-readable English language prompt string for the user's benefit. Each callback should return a string containing the required information.</p>
<p>The function will return <i>undef</i> on error, use <i>sieve_get_global_error</i> to get a description of the error.</p> <dl> 
<dt>sieve_get_error($sieveobj)</dt> 
<dd>Returns a human-readable English language string describing the last error encountered on the object <i>$sieveobj</i><i></i>.</dd> 
<dt><b>sieve_get_global_error()</b></dt> 
<dd>Returns a human-readable English language string describing the last error encountered while creating a Sieve object.</dd> 
<dt>sieve_logout($sieveobj)</dt> 
<dd>Log out from the SIEVE server. The <i>$sieveobj</i><i></i> will become unusable.</dd> 
<dt>sieve_put_file($sieveobj, $filename)</dt> 
<dd>Installs a SIEVE script contained in a local file named by <i>$filename</i><i></i> to the server. The name of the script on the server will be the basename of <i></i><i>$filename</i><i></i>. Returns zero on success and non-zero on failure.</dd> 
<dt>sieve_put_file_withdest($sieveobj, $filename, $destname)</dt> 
<dd>Like <i>sieve_put_file</i> but also specifies the name of the file on the server. Any directory part of <i>$destname</i><i></i> is ignored.</dd> 
<dt>sieve_put($sieveobj obj, $name, $data)</dt> 
<dd>Installs a SIEVE script contained in the scalar $data to the server, with the script name <i>$name</i><i></i>. Returns zero on success and non-zero on failure.</dd> 
<dt>sieve_delete($sieveobj obj, $name)</dt> 
<dd>Removes a SIEVE script from the server. Returns zero on success and non-zero on failure.</dd> 
<dt>sieve_list($sieveobj obj, &amp;callback)</dt> 
<dd>Lists existing SIEVE scripts on the server. The <i>&amp;callback</i> returns no value and is called once for each script on the server, with arguments <p>callback($name, $is_active)</p> <p><i>sieve_list</i> returns zero on success and non-zero on failure.</p> </dd> 
<dt>sieve_activate($sieveobj, $name)</dt> 
<dd>Makes the script named <i>$name</i><i></i> the active script on the server. Only one script is active at a time; activating a script de-activates any others. Returns zero on success and non-zero on failure.</dd> 
<dt>sieve_get($sieveobj, $name, $output)</dt> 
<dd>Retrieves the SIEVE script named &lt;$name&gt; from the server, and stores it in the scalar <i>$output</i><i></i>. Returns zero on success and non-zero on failure.</dd>
</dl> <h2>AUTHOR</h2>
<p>T. Martin, tmartin@andrew.cmu.edu</p> <h2>SEE ALSO</h2>
<p>RFC5804, A Protocol for Remotely Managing Sieve Scripts.</p>
