---
title: "Mail::RBL(3)"
name: "mail-rbl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-rbl/"
description: "Mail::RBL – Perl extension to access RBL-style host verification services"
---

<p>Mail::RBL – Perl extension to access RBL-style host verification services</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::RBL;
  my $list = new Mail::RBL('list.org');
  # You can also specify a resolver to use with Net::DNS::Resolver
  my $list = new Mail::RBL('list.org', $res);
  if ($list-&gt;check($host)) {
      print "$host is in the list";
  }
  my ($ip_result, $optional_info_txt) = $list-&gt;check($host);
  # $optional_info_txt will be undef if the list does not provide TXT
  # RRs along with the A RRs.
  print "The list says ", ($list-&gt;check($host))[1], " in its TXT RR\n";
  my ($ip_result, $optional_info_txt) = $list-&gt;check_rhsbl($hostname);</code></pre><h2>DESCRIPTION</h2>
<p>This module eases the task of checking if a given host is in the list. The methods available are described below:</p>
<dl> 
<dt>&quot;-&gt;new(suffix, resolver)&quot;</dt> 
<dd>Creates a list handle. The &quot;suffix&quot; parameter is mandatory and specifies which suffix to append to the queries. If left unspecified, defaults to &quot;bl.spamcop.net&quot;. <p>An optional DNS resolver can be specified. An object of the <b>Net::DNS::Resolver</b>(3) class is expected.</p> </dd> 
<dt>&quot;-&gt;check($host)&quot;</dt> 
<dd>$host can be either a hostname or an IP address. In the case of an IP Address. In the case of a hostname, all the IP addresses will be looked up and checked against the list. If <b>any</b> of the addresses is in the list, the host will be considered in the list as a whole. <p>Returns either a &quot;NetAddr::IP&quot; object as returned by the RBL itself, or &quot;undef&quot; in case the RBL does not supply an answer. This is important because many lists inject some semantics on the DNS response value, which now can be recovered easily with the program that uses this module.</p> <p>In array context, any IP addresses are returned, followed by any TXT RR (or undef if none). If no match is found, an empty list is returned instead. In scalar context, only the first IP address (or undef) is returned.</p> </dd> 
<dt>&quot;-&gt;check_rhsbl($host)&quot;</dt> 
<dd>Analogous to &quot;-&gt;check()&quot;, but queries RHSBLs instead of IP-based lists. This is useful for using lists such as some of <b>http://www.rfc-ignorant.org/</b>. <p>Results and return values are the same as &quot;-&gt;check()&quot;.</p> </dd>
</dl> <h2>HISTORY</h2>
<pre>  $Log: RBL.pm,v $
  Revision 1.10  2007/04/25 04:22:04  lem
  Finished adding support for the custom resolver code - Implementation
  was incomplete
  Revision 1.9  2006/12/08 00:01:14  lem
  Get version straight from the CVS revision.
  Revision 1.8  2006/12/07 23:58:07  lem
  Allow the user to provide a Net::DNS::Resolver object to perform DNS
  resolution - This allows finer control over how the queries are
  performed. Suggested by Eric Langheinrich.
</pre>
<dl> 
<dt>1.00</dt> 
<dd>Original version.</dd> 
<dt>1.01</dt> 
<dd>Minor bug fixes. Cleaned up MS-DOS line endings. Changed test cases (more and better tests). Now requires Test::More. More useful return values. Improved docs. First crypto-signed distribution of this module.</dd>
</dl> <h2>AUTHOR</h2>
<p>Luis E. Munoz &lt;luismunoz@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>Net::DNS::Resolver</b>(3), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
