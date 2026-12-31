---

title: "ldns-read-zone(1)"
name: "ldns-read-zone"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-read-zone/"
description: "ldns-read-zone – read a zonefile and print it"
---

<p>ldns-read-zone – read a zonefile and print it</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-read-zone ZONEFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-read-zone</b> reads a DNS zone file and prints it. The output has 1 resource record per line, and no pretty-printing makeup.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-0</b></dt> 
<dd>Print a (null) for the RRSIG inception, expiry and key data. This option can be used when comparing different signing systems that use the same DNSKEYs for signing but would have a slightly different timings/jitter.  </dd> 
<dt><b>-b</b></dt> 
<dd>Include Bubble Babble encoding of DS's.  </dd> 
<dt><b>-c</b></dt> 
<dd>Canonicalize all resource records in the zone before printing  </dd> 
<dt><b>-d</b></dt> 
<dd>Only print DNSSEC data from the zone. This option skips every record that is not of type NSEC, NSEC3 or RRSIG. DNSKEY and DS records are not printed.  </dd> 
<dt><b>-e</b> <i>RR type</i></dt> 
<dd>Do not print RRs of the given <i>rr type</i>. This option may be given multiple times. <b>-e</b> is not meant to be used together with <b>-E</b>.  </dd> 
<dt><b>-E</b> <i>RR type</i></dt> 
<dd>Print only RRs of the given <i>rr type</i>. This option may be given multiple times. <b>-E</b> is not meant to be used together with <b>-e</b>.  </dd> 
<dt><b>-h</b></dt> 
<dd>Show usage and exit  </dd> 
<dt><b>-n</b></dt> 
<dd>Do not print the SOA record  </dd> 
<dt><b>-p</b></dt> 
<dd>Pad the SOA serial number with spaces so the number and the spaces together take ten characters. This is useful for in file serial number increments.  </dd> 
<dt><b>-s</b></dt> 
<dd>Strip DNSSEC data from the zone. This option skips every record that is of type NSEC, NSEC3 or RRSIG. DNSKEY and DS records are still printed.  </dd> 
<dt><b>-S</b> <i>[[+|0]number | YYYYMMDDxx | unixtime ]</i></dt> 
<dd>Set serial number to the given <i>number</i>, or when preceded by a sign, offset the existing number with it. When giving the literal strings <i>YYYYMMDDxx</i> or <i>unixtime</i>, the serial number is tried to be reset in datecounter or in unixtime format respectively. Though is the updated serial number is smaller than the original one, the original one is simply increased by one. <p>When updating a serial number, records of type NSEC, NSEC3, RRSIG and DNSKEY will be skipped when printing the zone.</p>  </dd> 
<dt><b>-u</b> <i>RR type</i></dt> 
<dd>Mark <i>RR type</i> for printing in unknown type format. <p><b>-u</b> is not meant to be used together with <b>-U</b>.</p>  </dd> 
<dt><b>-U</b> <i>RR type</i></dt> 
<dd>Mark <i>RR type</i> for <b>not</b> printing in unknown type format. <p>The first occurrence of the <b>-U</b> option marks all RR types for printing in unknown type format except for the given <i>RR type</i>. Subsequent <b>-U</b> options will clear the mark for those <i>RR type</i>s too, so that only the given <i>RR type</i>s will be printed in the presentation format specific for those <i>RR type</i>s.</p> <p><b>-U</b> is not meant to be used together with <b>-u</b>.</p>  </dd> 
<dt><b>-v</b></dt> 
<dd>Show the version and exit  </dd> 
<dt><b>-z</b></dt> 
<dd>Sort the zone before printing (this implies -c)   </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by the ldns team as an example for ldns usage.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
