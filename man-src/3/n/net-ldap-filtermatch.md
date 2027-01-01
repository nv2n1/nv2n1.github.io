---
title: "Net::LDAP::FilterMatch(3)"
name: "net-ldap-filtermatch"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-filtermatch/"
description: "Net::LDAP::FilterMatch – LDAP entry matching"
---

<p>Net::LDAP::FilterMatch – LDAP entry matching</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::LDAP::Entry;
  use Net::LDAP::Filter;
  use Net::LDAP::FilterMatch;
  my $entry = new Net::LDAP::Entry;
  $entry-&gt;dn("cn=dummy entry");
  $entry-&gt;add (
   'cn' =&gt; 'dummy entry',
   'street' =&gt; [ '1 some road','nowhere' ] );
  my @filters = (qw/(cn=dummy*)
                 (ou=*)
                 (&amp;(cn=dummy*)(street=*road))
                 (&amp;(cn=dummy*)(!(street=nowhere)))/);
  for (@filters) {
    my $filter = Net::LDAP::Filter-&gt;new($_);
    print $_,' : ', $filter-&gt;match($entry) ? 'match' : 'no match' ,"\n";
  }</code></pre><h2>ABSTRACT</h2>
<p>This extension of the class Net::LDAP::Filter provides entry matching functionality on the Perl side.</p>
<p>Given an entry it will tell whether the entry matches the filter object.</p>
<p>It can be used on its own or as part of a Net::LDAP::Server based LDAP server.</p> <h2>METHOD</h2>
<dl> 
<dt>match ( ENTRY [ ,SCHEMA ] )</dt> 
<dd>Return whether ENTRY matches the filter object. If a schema object is provided, the selection of matching algorithms will be derived from schema. <p>In case of error undef is returned.</p> </dd>
</dl>
<p>For approximate matching like (cn~=Schmidt) there are several modules that can be used. By default the following modules will be tried in this order:</p>

<pre>  String::Approx
  Text::Metaphone
  Text::Soundex
</pre>
<p>If none of these modules is found it will fall back on a simple regexp algorithm.</p>
<p>If you want to specifically use one implementation only, simply do</p>

<pre>  use Net::LDAP::FilterMatch qw(Text::Soundex);
</pre> <h2>SEE ALSO</h2>
<p>Net::LDAP::Filter</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Hans Klunder &lt;hans.klunder@bigfoot.com&gt; Peter Marschall &lt;peter@adpm.de&gt;</p>
