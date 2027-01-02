---
title: "firehol-blacklist(5)"
name: "firehol-blacklist"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-blacklist/"
description: "firehol-blacklist – set up a unidirectional or bidirectional blacklist"
---

<p>firehol-blacklist – set up a unidirectional or bidirectional blacklist</p> <h2>SYNOPSIS</h2>
<pre><code>{ blacklist | blacklist4 | blacklist6 } [ type ] [ inface device ] [ log “text” ] [ nolog ] [ connlog “text” ] [ loglimit “text” ] [ accounting accounting_name ] ip... [ except rule-params [or rule-params [or ... ]]]</code></pre><h2>DESCRIPTION</h2>
<p>The blacklist helper command creates a blacklist for the <i>ip</i> list given (which can be in quotes or not).</p>
<p>If the type full or all is supplied (or no type at all), a bidirectional <i>stateless</i> blacklist will be generated. The firewall will REJECT all traffic going to the IP addresses and DROP all traffic coming from them.</p>
<p>If the type stateful is supplied, a bidirectional <i>stateful</i> blacklist will be generated. The firewall will REJECT all traffic going to the IP addresses and DROP all traffic coming from them.</p>
<p>The differences between full and stateful are:</p>
<dl> 
<dt>1.</dt> 
<dd>stateful is resource efficient, since only the packets that initiate connections are examined. Established connections will never be re-tested against the blacklist.</dd> 
<dt>2.</dt> 
<dd>when using full and an ipset is updated to match the IP of an established connection, this established connection will immediately be blocked too.</dd>
</dl>
<p>If the type input or him, her, it, this, these is supplied, a unidirectional <i>stateful</i> blacklist will be generated. Connections can be established to such IP addresses, but the IP addresses will not be able to connect to the firewall or hosts protected by it.</p>
<p>Using log (log every packet), connlog (log connections once), or loglimit (log packets according to global throttling settings), the text will be logged when matching packets are found.</p>
<p>Using nolog will disable logging for this rule.</p>
<p>Using inface, the blacklist will be created on the interface device only (this includes forwarded traffic).</p>
<p>accounting will update the NFACCT accounting with the name given.</p>
<p>If the keyword except is found, then all the parameters following it are rules to match packets that should excluded from the blacklist (i.e. they are a whitelist for this blacklist). See firehol-params(5) for more details.</p>
<p>Blacklists must be declared before the first router or interface.</p>
<p>IP Lists for abuse, malware, attacks, proxies, anonymizers, etc can be downloaded with the contrib/update-ipsets.sh script. Information about the supported IP Lists can be found at <a href="http://iplists.firehol.org/">FireHOL IP Lists</a></p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>blacklist full 192.0.2.1 192.0.2.2
blacklist input &quot;192.0.2.3 192.0.2.4&quot;
blacklist full inface eth0 log &quot;BADGUY&quot; 192.0.1.1 192.0.1.2
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd> 
<dt>•</dt> 
<dd><a href="http://iplists.firehol.org/">FireHOL IP Lists</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
