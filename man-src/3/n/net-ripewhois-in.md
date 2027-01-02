---
title: "Net::RIPEWhois::in(3)"
name: "net-ripewhois-in"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ripewhois-in/"
description: "Net::RIPWhois::in – Perl extension for accessing inetnum objects from RIPE whois database."
---

<p>Net::RIPWhois::in – Perl extension for accessing inetnum objects from RIPE whois database.</p> <h2>SYNOPSIS</h2>
<p>use Net::RIPEWhois::in</p><pre><code>$in = new Net::RIPEWhois::in;
@in = getIn($whois, $prefix, $ALLOCOPT);
$whois-&gt;closeWhois();</code></pre><h2>DESCRIPTION</h2>
<p>Get inetnum objects from RIPE whois server. Validate as allocation object.</p> <h2>METHODS</h2> <h3>debug</h3>
<p>Get or set the debug.</p>
<p>$in-&gt;<b>debug</b>(1); set the debug.</p>
<p>$in-&gt;debug(undef); turn off the $debug;</p> <h3>error</h3>
<p>($errNo, $errMsg) = $in-&gt;error; $in-&gt;(undef, undef, true); reset the error message</p>
<p>Will get the last error no and error string;</p>
<p>if $whois-&gt;debug is set @{$in-&gt;{'errMsgAll'}} and @{$in-&gt;{'errNoAll'}} will have the list of all errors and error numbers.</p> <h3>new</h3>
<p>$in = new Net::RIPEWhois::in</p>
<p>Creates a new inetnum object. ENV variables WHOISHOST and WHOISPORT</p> <h3>getIn</h3>
<p>Return a list of inetnum objects returned by whois.</p>
<p>$whois = new Net::RIPEWhois;</p>
<p>@in = $in-&gt;getIn($whois, $prefix, $ALLOCOPT);</p>
<p>Selected attributes of inetnum are stored in data structure i&lt;inetnum&gt;. Should always query with fast raw output used by the RIPE whois db.</p>
<p>$in-&gt;{inetnum}{attribute}</p>
<p>return undef on error. use $in-&gt;<b>error()</b> to get error no. and message.</p> <h3>splitWhoisAns</h3>
<p>Split the response string from whois ans and return list of inetnum on success.</p>
<p>@inList = $in-&gt;splitWhoisAns( $whoisAnsRef);</p>
<p>Returns undef on error.</p>
<p>Splitting depending on fast raw output format from whois db. Use &quot;-F&quot; to get fast raw output.</p> <h3>validAlloc</h3>
<p>Check the inetnum is an alloation or not.</p>
<p>Using netname same as regid, translated &quot;.&quot; to &quot;-&quot; .</p>
<p>mnt-by RIPE-NCC-MNT ,RIPE-NCC-HM-MNT</p>
<p>status ALLOCATED PA, ALLOCATED PI, ALLOCATED UNSPECIFIED and not in IANA Delegated list. As specified in the specification when queried &quot;-L&quot; &quot;-T&quot; in the range database should return max 3 inetnum objects. Assignment, Allocation &amp; IANA delegation to RIPE. Skip if it is an IANA delegation and aply the previous check.</p>
<p>@valid = $in-&gt;validAlloc(@inlist);</p>
<p>undef on error.</p> <h3>checkYYYYmmDD</h3>
<p>Function used to check dates are valid or not. Converts to UTC on YYYYMMDD and concert back to date format if these to matchs treated ad valid date.</p>
<p>$YYYYMMDD = checkYYYYmmDD($YYYYMMDD); Accepts YYMMDD and YYYYMMDD formats. YYMMDD is treated as 19YYMMDD</p> <h2>FILES</h2>
<p><i>/ncc/ip-reg/delegations</i> perl file with list of IANA delegations.</p> <h2>REQUIRES</h2>
<p>perl module ipv4pack</p> <h2>AUTHOR</h2>
<p>Antony &lt;antony@ripe.net&gt; software group RIPE NCC &lt;softies@ripe.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Net::RIPEWhois</b>(3), <b><a href="/docs/linux/man/1-whois/">whois</a></b>(1)</p>
