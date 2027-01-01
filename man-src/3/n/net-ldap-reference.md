---
title: "Net::LDAP::Reference(3)"
name: "net-ldap-reference"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-reference/"
description: "Net::LDAP::Reference – search reference"
---

<p>Net::LDAP::Reference – search reference</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::LDAP;
  $ldap-&gt;search( @search_args, callback =&gt; \&amp;process);
  sub process {
    my $mesg = shift;
    my $obj = shift;
    if (!$obj) {
      # Search complete
    }
    elsif ($obj-&gt;isa('Net::LDAP::Reference')) {
      my $ref;
      foreach $ref ($obj-&gt;references) {
        # process ref
      }
    }
    else {
      # Process Net::LDAP::Entry
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Net::LDAP::Reference</b> object represents a reference (sometimes called a &quot;referral&quot;) returned by the directory from a search.</p> <h2>METHODS</h2>
<dl> 
<dt>references</dt> 
<dd>Returns a list of references from the server.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Search</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
