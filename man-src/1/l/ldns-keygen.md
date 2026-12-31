---

title: "ldns-keygen(1)"
name: "ldns-keygen"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-keygen/"
description: "ldns-keygen – generate a DNSSEC key pair"
---

<p>ldns-keygen – generate a DNSSEC key pair</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-keygen [ OPTION ] DOMAIN</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-keygen</b> is used to generate a private/public keypair. When run, it will create 3 files; a .key file with the public DNSKEY, a .private file with the private keydata and a .ds with the DS record of the DNSKEY record.</p>
<p><b>ldns-keygen</b> can also be used to create symmetric keys (for TSIG) by selecting the appropriate algorithm: <i>hmac-md5.sig-alg.reg.int</i>, <i>hmac-sha1</i>, <i>hmac-sha224</i>, <i>hmac-sha256</i>, <i>hmac-sha384</i> or <i>hmac-sha512</i>. In that case no DS record will be created and no .ds file.</p>
<p><b>ldns-keygen</b> prints the basename for the key files: K&lt;name&gt;+&lt;alg&gt;+&lt;id&gt;</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a </b><i>&lt;algorithm&gt;</i></dt> 
<dd>Create a key with this algorithm. Specifying 'list' here gives a list of supported algorithms. Several alias names are also accepted (from older versions and other software), the list gives names from the RFC. Also the plain algo number is accepted.  </dd> 
<dt><b>-b </b><i>&lt;bits&gt;</i></dt> 
<dd>Use this many bits for the key length.  </dd> 
<dt><b>-k</b></dt> 
<dd>When given, generate a key signing key. This just sets the flag field to 257 instead of 256 in the DNSKEY RR in the .key file.  </dd> 
<dt><b>-r </b><i>device</i></dt> 
<dd>Make ldns-keygen use this file to seed the random generator with. This will default to /dev/random.  </dd> 
<dt><b>-s</b></dt> 
<dd>ldns-keygen will create symbolic links named <b>.private</b> to the new generated private key, <b>.key</b> to the public DNSKEY and <b>.ds</b> to the file containing DS record data.  </dd> 
<dt><b>-f</b></dt> 
<dd>force symlinks to be overwritten if they exist.  </dd> 
<dt><b>-v</b></dt> 
<dd>Show the version and exit  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by the ldns team as an example for ldns usage.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2008 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
