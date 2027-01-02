---
title: "dehydrated-nsupdate(1)"
name: "dehydrated-nsupdate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dehydrated-nsupdate/"
description: "dehydrated-nsupdate – dehydrated hook for dns-01 verification"
---

<p>dehydrated-nsupdate - dehydrated hook for dns-01 verification</p> <h2>Synopsis</h2>
<pre><code>dehydrated-nsupdate</code></pre><h2>Description</h2>
<p><b>dehydrated</b> is a client for ACME-based Certificate Authorities, such as LetsEncrypt. It can be used to request and obtain TLS certificates from an ACME-based certificate authority.</p>
<p>The <b>dehydrated-nsupdate</b> hook implements the dns-01 verification. It is typically run together with <b>dehydrated-hook</b> as:</p>
<pre>/etc/dehydrated/hook.d/deploy_challenge.nsupdate
/etc/dehydrated/hook.d/clean_challenge.nsupdate</pre>
 <h2>Features</h2>
<p><b>dehydrated-nsupdate</b> has the following features:</p> <h3>Automatic nameserver detection (IPv4 and IPv6)</h3>
<p>dehydrated-nsupdate automatically finds and updates all authoritative nameservers for a given record by looking up the records in the DNS by itself, supporting IPv6-only, IPv4-only, and dual-stacked environments.</p> <h3>Proper CNAME support</h3>
<p>dehydrated-nsupdate follows CNAMEs delegating the TXT record update to another zone.</p> <h3>Handling nameserver subzone shortcuts</h3>
<p>dehydrated-nsupdate correctly handles authoritative nameserver answers that (wrongly) give shortcut answers for their own zones when using multiple authoritative subzones on the same nameservers.</p> <h3>TSIG support</h3>
<p>dehydrated-nsupdate uses TSIG, if provided, to authenticate itself to the nameserver. Additionally to a global TSIG to be used for all record updates, separate TSIGs can individually be specified per record, per zone, and per nameserver.</p> <h3>Proper removal of TXT records</h3>
<p>dehydrated-nsupdate removes records after succesfull verification.</p> <h3>bind9-dnsutils and knot-dnsutils support</h3>
<p>dehydrated-nsupdate works with both nsupdate (bind9) and knsupdate (knot).</p> <h3>IDN handling</h3>
<p>dehydrated-nsupdate works with IDN domains by not expanding the punycode to update the correct records.</p> <h2>Usage</h2>
<p>dehydrated-hook(1) is a prerequisite for dehydrated-nsupdate.</p> <h3>Installation</h3>
<pre>sudo echo CHALLENGETYPE=&quot;dns-01&quot; &gt; /etc/dehydrated/conf.d/zz-challengetype.sh
sudo ln -s /usr/bin/dehydrated-nsupdate /etc/dehydrated/hook.d/deploy_challenge.nsupdate
sudo ln -s /usr/bin/dehydrated-nsupdate /etc/dehydrated/hook.d/clean_challenge.nsupdate</pre>
 <h3>Removal</h3>
<pre>sudo rm -f /etc/dehydrated/conf.d/zz-challengetype.sh
sudo rm -f /etc/dehydrated/hook.d/deploy_challenge.nsupdate
sudo rm -f /etc/dehydrated/hook.d/clean_challenge.nsupdate</pre>
 <h2>Configuration</h2>
<p>Depending on the nameserver requirements, dehydrated-nsupdate can send record updates either unauthenticated or using a TSIG (recommended).</p>
<p>A TSIG file consists of one single line containing the key (nsupdate/knsupdate do not allow comments), e.g.:</p>
<pre>hmac-sha512:example:/LXPy6U8HAWA+QmvulZWm0owsQgNf8qJ5MNLTvirzvVtDb+PzLKoBmVHjnL6TUffkvRYa7Do448dSIrAuJ1G/A==</pre>

<p>Instead of using a global TSIG for all record update, specific TSIGs can be used individually per record, zone, and nameserver.</p>
<p>The lookup hierarchy is the following (first match wins):</p>
<pre>/etc/dehydrated/tsig/${record}.key
/etc/dehydrated/tsig/${zone}.key
/etc/dehydrated/tsig/${nameserver}.key
/etc/dehydrated/tsig.key
TSIG_KEYFILE variable in /etc/default/dehydrated-nsupdate/*
TSIG_KEYFILE variable in /etc/default/dehydrated-nsupdate</pre>

<p>In order to explicitly not use a TSIG for a specific record, zone, or nameserver, an empty keyfile or a keyfile with only comments can be used, e.g.:</p>
<pre>echo &quot;# disabled&quot; &gt; /etc/dehydrated/tsig/ns1.example.org.key</pre>
 <h2>Files</h2>
<p>The following files are used:</p> <dl> 
<dt><b>/etc/dehydrated/tsig.key:</b></dt> 
<dd>default location for global TSIG key to be used.</dd> 
<dt><b>/etc/dehydrated/tsig/${record}.key, /etc/dehydrated/tsig/${zone}.key, /etc/dehydrated/tsig/${nameserver}.key:</b></dt> 
<dd>default locations for specific TSIG keys to be used individually per record, zone, or nameserver.</dd> 
<dt><b>/etc/default/dehydrated-nsupdate, /etc/default/dehydrated-nsupdate.d/*:</b></dt> 
<dd>configuration file, currently only used for TSIG_KEYFILE variable pointing to the location of the global TSIG key to be used (default: /etc/dehydrated/tsig.key).</dd>
</dl><h2>See also</h2>
<pre>dehydrated(1),
dehydrated-cron(1),
dehydrated-hook(1).</pre>
 <h2>Homepage</h2>
<p>More information about dehydrated-tools-extra can be found on the homepage (&lt;https://open-infrastructure.net&gt;).</p> <h2>Contact</h2>
<p>Bug reports, feature requests, help, patches, support and everything else are welcome on &lt;https://git.open-infrastructure.net&gt;.</p>
<p>Debian specific bugs can also be reported in the Debian Bug Tracking System (&lt;https://bugs.debian.org&gt;).</p> <h2>Authors</h2>
<p>dehydrated-tools-extra was written by Daniel Baumann &lt;&lt;daniel@debian.org&gt;&gt;.</p>
