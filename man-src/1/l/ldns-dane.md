---

title: "ldns-dane(1)"
name: "ldns-dane"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-dane/"
description: "ldns-dane – verify or create TLS authentication with DANE (RFC6698)"
---

<p>ldns-dane – verify or create TLS authentication with DANE (RFC6698)</p> <h2>SYNOPSIS</h2>
<p>ldns-dane [OPTIONS] verify name port</p><p>ldns-dane [OPTIONS] -t tlsafile verify</p><p>ldns-dane [OPTIONS] create name port</p><p>[ Certificate-usage [ Selector [ Matching-type ] ] ]</p><p>ldns-dane -h</p><p>ldns-dane -v</p><h2>DESCRIPTION</h2>
<p>In the first form: A TLS connection to <i>name</i>:<i>port</i> is established. The TLSA resource record(s) for <i>name</i> are used to authenticate the connection.</p>
<p>In the second form: The TLSA record(s) are read from <i>tlsafile</i> and used to authenticate the TLS service they reference.</p>
<p>In the third form: A TLS connection to <i>name</i>:<i>port</i> is established and used to create the TLSA resource record(s) that would authenticate the connection. The parameters for TLSA rr creation are:</p>
<p><i>Certificate-usage:</i></p> <dl> 
<dt>0 | PKIX-TA</dt> 
<dd>CA constraint</dd> 
<dt>1 | PKIX-EE</dt> 
<dd>Service certificate constraint</dd> 
<dt>2 | DANE-TA</dt> 
<dd>Trust anchor assertion</dd> 
<dt>3 | DANE-EE</dt> 
<dd>Domain-issued certificate (default)</dd>
</dl> <p><i>Selector:</i></p> <dl> 
<dt>0 | Cert</dt> 
<dd>Full certificate</dd> 
<dt>1 | SPKI</dt> 
<dd>SubjectPublicKeyInfo (default)</dd>
</dl> <p><i>Matching-type:</i></p> <dl> 
<dt>0 | Full</dt> 
<dd>No hash used</dd> 
<dt>1 | SHA2-256</dt> 
<dd>SHA-256 (default)</dd> 
<dt>2 | SHA2-512</dt> 
<dd>SHA-512</dd>
</dl>  <h2>OPTIONS</h2>
<dl> 
<dt>-4</dt> 
<dd>TLS connect IPv4 only</dd> 
<dt>-6</dt> 
<dd>TLS connect IPv6 only</dd> 
<dt>-a <i>address</i></dt> 
<dd>Don't try to resolve <i>name</i>, but connect to <i>address</i> instead. <p>This option may be given more than once.</p> </dd> 
<dt>-b</dt> 
<dd>print &quot;<i>name</i>. TYPE52 \# <i>size</i> <i>hexdata</i>&quot; form instead of TLSA presentation format.</dd> 
<dt>-c <i>certfile</i></dt> 
<dd>Do not TLS connect to <i>name</i>:<i>port</i>, but authenticate (or make TLSA records) for the certificate (chain) in <i>certfile</i> instead.</dd> 
<dt>-d</dt> 
<dd>Assume DNSSEC validity even when the TLSA records were acquired insecure or were bogus.</dd> 
<dt>-f <i>CAfile</i></dt> 
<dd>Use CAfile to validate.</dd> 
<dt>-h</dt> 
<dd>Print short usage help</dd> 
<dt>-i</dt> 
<dd>Interact after connecting.</dd> 
<dt>-k <i>keyfile</i></dt> 
<dd>Specify a file that contains a trusted DNSKEY or DS rr. Key(s) are used when chasing signatures (i.e. <i>-S</i> is given). <p>This option may be given more than once.</p> <p>Alternatively, if <b>-k</b> is not specified, and a default trust anchor (/usr/share/dns/root.key) exists and contains a valid DNSKEY or DS record, it will be used as the trust anchor.</p> </dd> 
<dt>-n</dt> 
<dd>Do <b>not</b> verify server name in certificate.</dd> 
<dt>-o <i>offset</i></dt> 
<dd>When creating a &quot;Trust anchor assertion&quot; TLSA resource record, select the <i>offset</i>th certificate offset from the end of the validation chain. 0 means the last certificate, 1 the one but last, 2 the second but last, etc. <p>When <i>offset</i> is -1 (the default), the last certificate is used (like with 0) that MUST be self-signed. This can help to make sure that the intended (self signed) trust anchor is actually present in the server certificate chain (which is a DANE requirement).</p> </dd> 
<dt>-p <i>CApath</i></dt> 
<dd>Use certificates in the <i>CApath</i> directory to validate.</dd> 
<dt>-s</dt> 
<dd>When creating TLSA resource records with the &quot;CA Constraint&quot; and the &quot;Service Certificate Constraint&quot; certificate usage, do not validate and assume PKIX is valid. <p>For &quot;CA Constraint&quot; this means that verification should end with a self-signed certificate.</p> </dd> 
<dt>-S</dt> 
<dd>Chase signature(s) to a known key. <p>Without this option, the local network is trusted to provide a DNSSEC resolver (i.e. AD bit is checked).</p> </dd> 
<dt>-t <i>tlsafile</i></dt> 
<dd>Read TLSA record(s) from <i>tlsafile</i>. When <i>name</i> and <i>port</i> are also given, only TLSA records that match the <i>name</i>, <i>port</i> and <i>transport</i> are used. Otherwise the owner name of the TLSA record(s) will be used to determine <i>name</i>, <i>port</i> and <i>transport</i>.</dd> 
<dt>-T</dt> 
<dd>Return exit status 2 for PKIX validated connections without (secure) TLSA records(s)</dd> 
<dt>-u</dt> 
<dd>Use UDP transport instead of TCP.</dd> 
<dt>-v</dt> 
<dd>Show version and exit.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/share/dns/root.key</dt> 
<dd>The file from which trusted keys are loaded for signature chasing, when no <b>-k</b> option is given.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-unbound-anchor/">unbound-anchor</a>(8)</p>
 <h2>AUTHOR</h2>
<p>Written by the ldns team as an example for ldns usage.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
