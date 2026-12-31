---

title: "dnswasher(1)"
name: "dnswasher"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnswasher/"
description: "dnswasher – A PowerDNS nameserver debugging tool"
---

<p>dnswasher – A PowerDNS nameserver debugging tool</p> <h2>SYNOPSIS</h2>
<pre><code>dnswasher [OPTION]... INFILE [INFILE] OUTFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>dnswasher</b> takes one or more <i>INFILE</i>s in PCAP format and writes out <i>OUTFILE</i> also in PCAP format, while obfuscating end-user IP addresses.</p>
<p>This is useful to share data with third parties while attempting to protect the privacy of your users.</p>
<p>The INFILEs must be of identical PCAP type.</p>
<p>Please check the output of <b>dnswasher</b> to make sure no customer IP addresses remain. Also realize that sufficient data could allow individuals to be re-identified based on the domain names they care about.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--decrypt<b>,</b><b> -d</b></b></dt> 
<dd>Undo IPCipher encryption of IP addresses.</dd> 
<dt><b>--help<b>,</b><b> -h</b></b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--key<b>,</b><b> -k</b></b></dt> 
<dd>Base64 encoded 128-bit key for IPCipher.</dd> 
<dt><b>--passphrase<b>,</b><b> -p</b></b></dt> 
<dd>Passphrase that will be used to derive an IPCipher key.</dd> 
<dt><b>--version<b>,</b><b> -v</b></b></dt> 
<dd>Output version.</dd>
</dl><h2>SEE ALSO</h2>
<p>pcap(3PCAP), <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
