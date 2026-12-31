---

title: "ldns-verify-zone(1)"
name: "ldns-verify-zone"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-verify-zone/"
description: "ldns-verify-zone – read a DNSSEC signed zone and verify it."
---

<p>ldns-verify-zone – read a DNSSEC signed zone and verify it.</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-verify-zone ZONEFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-verify-zone</b> reads a DNS zone file and verifies it.</p>
<p>RRSIG resource records are checked against the DNSKEY set at the zone apex.</p>
<p>Each name is checked for an NSEC(3), if appropriate.</p>
<p>If ZONEMD resource records are present, one of them needs to match the zone content.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show usage and exit  </dd> 
<dt><b>-a</b></dt> 
<dd>Apex only, check only the zone apex  </dd> 
<dt><b>-e</b> <i>period</i></dt> 
<dd>Signatures may not expire within this period. Default no period is used.  </dd> 
<dt><b>-i</b> <i>period</i></dt> 
<dd>Signatures must have been valid at least this long. Default signatures should just be valid now.  </dd> 
<dt><b>-k</b> <i>file</i></dt> 
<dd>A file that contains a trusted DNSKEY or DS rr. This option may be given more than once. <p>Alternatively, if <b>-k</b> is not specified, and a default trust anchor (/usr/share/dns/root.key) exists and contains a valid DNSKEY or DS record, it will be used as the trust anchor.</p> </dd> 
<dt><b>-p</b> <i>[0-100]</i></dt> 
<dd>Only check this percentage of the zone. Which names to check is determined randomly. Defaults to 100.  </dd> 
<dt><b>-s</b></dt> 
<dd>Check all signature results, instead of one. Without the option one signature that validates stops error output for the RRset. With the option, all results from signature validations are printed. For spurious RRSIGs that prints output for the spurious RRSIGs if they are wrong.  </dd> 
<dt><b>-S</b></dt> 
<dd>Chase signature(s) to a known key. The network may be accessed to validate the zone's DNSKEYs. (implies -k)  </dd> 
<dt><b>-t</b> <i>YYYYMMDDhhmmss | [+|-]offset</i></dt> 
<dd>Set the validation time either by an absolute time value or as an offset in seconds from the current time.  </dd> 
<dt><b>-v</b></dt> 
<dd>Show the version and exit  </dd> 
<dt><b>-V</b> <i>number</i></dt> 
<dd>Set the verbosity level (default 3): <p> <br/> 0: Be silent <br/> 1: Print result, and any errors <br/> 2: Same as 1 for now <br/> 3: Print result, any errors, and the names that are <br/> being checked <br/> 4: Same as 3 for now <br/> 5: Print the zone after it has been read, the result, <br/> any errors, and the names that are being checked</p>  </dd> 
<dt><b>-Z</b></dt> 
<dd>Requires a valid ZONEMD RR to be present. When given once, this option will permit verifying only the ZONEMD RR of an unsigned zone. When given more than once, the zone needs to be validly DNSSEC signed as well.  </dd> 
<dt><b>-ZZZ</b></dt> 
<dd>When three times a <b>-Z</b> option is given, the ZONEMD RR to be verified is considered &quot;detached&quot; and does not need to have valid signatures.  </dd>
</dl>
<p><i>period</i>s are given in ISO 8601 duration format:</p>
<p>P[n]Y[n]M[n]DT[n]H[n]M[n]S</p>
<p>If no file is given standard input is read.</p>
 <h2>FILES</h2>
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
<p>Copyright (C) 2008 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
