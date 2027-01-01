---
title: "Net::Domain::TLD(3)"
name: "net-domain-tld"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-domain-tld/"
description: "Net::Domain::TLD"
---

<pre>  Net::Domain::TLD - Work with TLD names
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Domain::TLD qw(tlds tld_exists);
  my @ccTLDs = tlds('cc');
  print "TLD ok\n" if tld_exists('ac','cc');</code></pre><h2>DESCRIPTION</h2>
<pre>  The purpose of this module is to provide user with current list of 
  available top level domain names including new ICANN additions and ccTLDs
  Currently TLD definitions have been acquired from the following sources:
  http://www.icann.org/tlds/
  http://www.dnso.org/constituency/gtld/gtld.html
  http://www.iana.org/cctld/cctld-whois.htm
  https://www.iana.org/domains/root/db
</pre> <h2>PUBLIC METHODS</h2>
<pre>  Each public function/method is described here.
  These are how you should interact with this module.
</pre>
<p><i>&quot;tlds&quot;</i><i></i></p>

<pre>  This routine returns the tlds requested.
  my @all_tlds = tlds; #array of tlds
  my $all_tlds = tlds; #hashref of tlds and their descriptions
  my @cc_tlds = tlds('cc'); #array of just 'cc' type tlds
  my $cc_tlds = tlds('cc'); #hashref of just 'cc' type tlds and their descriptions
  Valid types are:
    cc                 - country code domains
    ccidn              - internationalized country code top-level domain 
    gtld_open          - generic domains that anyone can register
    gtld_restricted    - generic restricted registration domains
    gtld_new           - new gTLDs
    new_open           - recently added generic domains
    new_restricted     - new restricted registration domains
    reserved           - RFC2606 restricted names, not returned by tlds
</pre>
<p><i>&quot;tld_exists&quot;</i><i></i></p>

<pre>  This routine returns true if the given domain exists and false otherwise.
  die &quot;no such domain&quot; unless tld_exists($tld); #call without tld type 
  die &quot;no such domain&quot; unless tld_exists($tld, 'new_open'); #call with tld type
</pre> <h2>COPYRIGHT</h2>
<pre>  Copyright (c) 2003-2016 Alex Pavlovic, all rights reserved.  This program
  is free software; you can redistribute it and/or modify it under the same terms
  as Perl itself.
</pre> <h2>AUTHORS</h2>
<pre>  Alexander Pavlovic &lt;alex.pavlovic@devradius.com&gt;
  Ricardo SIGNES &lt;rjbs@cpan.org&gt;
</pre>
