---
title: "Reg::Asused(3)"
name: "reg-asused"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reg-asused/"
description: "Reg::Asused – Perl module for asused."
---

<p>Reg::Asused – Perl module for asused.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Reg::Asused;
  use regread;
  use ipv4pack;
  my($asu) = new Reg::Asused;
  my($errNo, $errStr ) = $asu-&gt;getDBAlloc($alloc, $whois,  \%regAlloc);
  
  ($errNo, $errStr ) = $asu-&gt;getAssign($alloc, $assign, $whois);
  
  ($network, $ret) = $asu-&gt;approveNa($whois, $opt{'valid'},  $opt{'regid'});</code></pre><h2>DESCRIPTION</h2> <h3>approveNa</h3>
<pre> my ($network, $ret, $vlid) = $asu-&gt;approveNa($whois, $arg, $regid);
</pre>
<p>Will return ref to inetnum result in string and valid result. On error will return undef. ($errno, $errstr) = $asu-&gt;error will return error.</p> <h3>checkOverlap</h3>
<p>$oCount = $self-&gt;checkOverlap($assign, $i, \@assign, \$sOverlap);</p>
<p>Check for overlap in list of inetnum objects. The list @{$assign-&gt;{$assignList-&gt;[$i]}{'overlap'}}. have list of overlapping inetnums.</p>
<p>If two inetnums are logically sme will set warning in the list @{$assign-&gt;{$assignList-&gt;[$i]}{'warning'}} have list of overlapping inetnums.</p> <h3>error</h3>
<p>return error number and string.</p>
<p>($errorno, $errorstr ) = $asu-&gt;error;</p>
<p>reset the error $asu-&gt;(undef, undef, 1);</p> <h3>getAssign</h3>
<p>Get all assignments for each prefix in @{$alloc-&gt;{'dbAlloc'}}.</p>
<p>($errNo, $errStr ) = $asu-&gt;getAssign($alloc, $assign, $whois);</p>
<p>Return undef on success.</p> <h3>getDBAlloc</h3>
<p>Get allocations from RIPE whois database for all prefix or allocation under a registary. &quot;-L&quot; &quot;-F&quot; &quot;-c&quot; &quot;-T&quot; in .</p>
<p>check netname same are regid (translated &quot;.&quot; &quot;-&quot;), mnt-by is one of valid RIPE maintiner, status is ALLOCATED PA, PI or UNSPECIFIED.</p>
<p>my($errNo, $errStr ) = $asu-&gt;getDBAlloc($alloc, $whois, $regAlloc);</p>
<p>$alloc Ref to Net::RIPEWhois::in $whois Ref to Net::RIPEWhois</p>
<p>$regAlloc ref to hash with keys as queries to locate Allocations.</p> <h2>AUTHOR</h2>
<p>Antony &lt;antony@ripe.net&gt; software group RIPE NCC &lt;softies@ripe.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
