---
title: "Email::Valid(3)"
name: "email-valid"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-valid/"
description: "Email::Valid – Check validity of Internet email addresses"
---

<p>Email::Valid – Check validity of Internet email addresses</p> <h2>VERSION</h2>
<p>version 1.204</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::Valid;
  my $address = Email::Valid-&gt;address('maurice@hevanet.com');
  print ($address ? 'yes' : 'no');</code></pre><h2>DESCRIPTION</h2>
<p>This module determines whether an email address is well-formed, and optionally, whether a mail host exists for the domain.</p>
<p>Please note that there is no way to determine whether an address is deliverable without attempting delivery (for details, see perlfaq 9 &lt;http://perldoc.perl.org/perlfaq9.html#How-do-I-check-a-valid-mail-address&gt;).</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>PREREQUISITES</h2>
<p>This module requires perl 5.004 or later and the Mail::Address module. Either the Net::DNS module or the nslookup utility is required for DNS checks. The Net::Domain::TLD module is required to check the validity of top level domains.</p> <h2>METHODS</h2>
<p>Every method which accepts an &quot;&lt;ADDRESS&gt;&quot; parameter may be passed either a string or an instance of the Mail::Address class. All errors raise an exception.</p>
<dl> 
<dt>new ( [PARAMS] )</dt> 
<dd>This method is used to construct an Email::Valid object. It accepts an optional list of named parameters to control the behavior of the object at instantiation. <p>The following named parameters are allowed. See the individual methods below for details.</p>  <pre> -mxcheck
 -tldcheck
 -fudge
 -fqdn
 -allow_ip
 -local_rules
    </pre> </dd> 
<dt>mx ( &lt;ADDRESS&gt;|&lt;DOMAIN&gt; )</dt> 
<dd>This method accepts an email address or domain name and determines whether a DNS record (A or MX) exists for it. <p>The method returns true if a record is found and undef if not.</p> <p>Either the Net::DNS module or the nslookup utility is required for DNS checks. Using Net::DNS is the preferred method since error handling is improved. If Net::DNS is available, you can modify the behavior of the resolver (e.g. change the default tcp_timeout value) by manipulating the global Net::DNS::Resolver instance stored in $Email::Valid::Resolver.</p> </dd> 
<dt>rfc822 ( &lt;ADDRESS&gt; )</dt> 
<dd>This method determines whether an address conforms to the RFC822 specification (except for nested comments). It returns true if it conforms and undef if not.</dd> 
<dt>fudge ( &lt;TRUE&gt;|&lt;FALSE&gt; )</dt> 
<dd>Specifies whether calls to <b>address()</b> should attempt to correct common addressing errors. Currently, this results in the removal of spaces in AOL addresses, and the conversion of commas to periods in Compuserve addresses. The default is false.</dd> 
<dt>allow_ip ( &lt;TRUE&gt;|&lt;FALSE&gt; )</dt> 
<dd>Specifies whether a &quot;domain literal&quot; is acceptable as the domain part. That means addresses like: &quot;rjbs@[1.2.3.4]&quot; <p>The checking for the domain literal is stricter than the RFC and looser than checking for a valid IP address, <i>but this is subject to change</i>.</p> <p>The default is true.</p> </dd> 
<dt>fqdn ( &lt;TRUE&gt;|&lt;FALSE&gt; )</dt> 
<dd>Specifies whether addresses passed to <b>address()</b> must contain a fully qualified domain name (FQDN). The default is true. <p><b>Please note!</b> FQDN checks only occur for non-domain-literals. In other words, if you have set &quot;allow_ip&quot; and the address ends in a bracketed IP address, the FQDN check will not occur.</p> </dd> 
<dt>tld ( &lt;ADDRESS&gt; )</dt> 
<dd>This method determines whether the domain part of an address is in a recognized top-level domain. <p><b>Please note!</b> TLD checks only occur for non-domain-literals. In other words, if you have set &quot;allow_ip&quot; and the address ends in a bracketed IP address, the TLD check will not occur.</p> </dd> 
<dt>local_rules ( &lt;TRUE&gt;|&lt;FALSE&gt; )</dt> 
<dd>Specifies whether addresses passed to <b>address()</b> should be tested for domain specific restrictions. Currently, this is limited to certain AOL restrictions that I'm aware of. The default is false.</dd> 
<dt>mxcheck ( &lt;TRUE&gt;|&lt;FALSE&gt; )</dt> 
<dd>Specifies whether addresses passed to <b>address()</b> should be checked for a valid DNS entry. The default is false.</dd> 
<dt>tldcheck ( &lt;TRUE&gt;|&lt;FALSE&gt; )</dt> 
<dd>Specifies whether addresses passed to <b>address()</b> should be checked for a valid top level domains. The default is false.</dd> 
<dt>address ( &lt;ADDRESS&gt; )</dt> 
<dd>This is the primary method which determines whether an email address is valid. Its behavior is modified by the values of <b>mxcheck()</b>, <b>tldcheck()</b>, <b>local_rules()</b>, <b>fqdn()</b>, and <b>fudge()</b>. If the address passes all checks, the (possibly modified) address is returned as a string. Otherwise, undef is returned. In a list context, the method also returns an instance of the Mail::Address class representing the email address.</dd> 
<dt>details ()</dt> 
<dd>If the last call to <b>address()</b> returned undef, you can call this method to determine why it failed. Possible values are:  <pre> rfc822
 localpart
 local_rules
 fqdn
 mxcheck
 tldcheck
    </pre> <p>If the class is not instantiated, you can get the same information from the global $Email::Valid::Details.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Let's see if the address 'maurice@hevanet.com' conforms to the RFC822 specification:</p>

<pre>  print (Email::Valid-&gt;address('maurice@hevanet.com') ? 'yes' : 'no');
</pre>
<p>Additionally, let's make sure there's a mail host for it:</p>

<pre>  print (Email::Valid-&gt;address( -address =&gt; 'maurice@hevanet.com',
                                -mxcheck =&gt; 1 ) ? 'yes' : 'no');
</pre>
<p>Let's see an example of how the address may be modified:</p>

<pre>  $addr = Email::Valid-&gt;address('Alfred Neuman &lt;Neuman @ foo.bar&gt;');
  print &quot;$addr\n&quot;; # prints Neuman@foo.bar
</pre>
<p>Now let's add the check for top level domains:</p>

<pre>  $addr = Email::Valid-&gt;address( -address =&gt; 'Neuman@foo.bar',
                                 -tldcheck =&gt; 1 );
  print &quot;$addr\n&quot;; # doesn't print anything
</pre>
<p>Need to determine why an address failed?</p>

<pre>  unless(Email::Valid-&gt;address('maurice@hevanet')) {
    print &quot;address failed $Email::Valid::Details check.\n&quot;;
  }
</pre>
<p>If an error is encountered, an exception is raised. This is really only possible when performing DNS queries. Trap any exceptions by wrapping the call in an eval block:</p>

<pre>  eval {
    $addr = Email::Valid-&gt;address( -address =&gt; 'maurice@hevanet.com',
                                   -mxcheck =&gt; 1 );
  };
  warn &quot;an error was encountered: $@&quot; if $@;
</pre> <h2>CREDITS</h2>
<p>Significant portions of this module are based on the ckaddr program written by Tom Christiansen and the RFC822 address pattern developed by Jeffrey Friedl. Neither were involved in the construction of this module; all errors are mine.</p>
<p>Thanks very much to the following people for their suggestions and bug fixes:</p>

<pre>  Otis Gospodnetic &lt;otis@DOMINIS.com&gt;
  Kim Ryan &lt;kimaryan@ozemail.com.au&gt;
  Pete Ehlke &lt;pde@listserv.music.sony.com&gt;
  Lupe Christoph
  David Birnbaum
  Achim
  Elizabeth Mattijsen (liz@dijkmat.nl)
</pre> <h2>SEE ALSO</h2>
<p>Mail::Address, Net::DNS, Net::Domain::TLD, perlfaq9 &lt;https://metacpan.org/pod/distribution/perlfaq/lib/perlfaq9.pod&gt;</p>
<p>RFC822 &lt;https://www.ietf.org/rfc/rfc0822.txt&gt; - standard for the format of ARPA internet text messages. Superseded by RFC2822 &lt;https://www.ietf.org/rfc/rfc2822.txt&gt;.</p> <h2>AUTHOR</h2>
<p>Maurice Aubrey &lt;maurice@hevanet.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alexandr Ciornii &lt;alexchorny@gmail.com&gt;</li> <li>Arne Johannessen &lt;ajnn@cpan.org&gt;</li> <li>Dan Book &lt;grinnz@gmail.com&gt;</li> <li>Gene Hightower &lt;gene@digilicious.com&gt;</li> <li>James E Keenan &lt;jkeenan@cpan.org&gt;</li> <li>Karel Miko &lt;karel.miko@gmail.com&gt;</li> <li>McA &lt;McA@github.com&gt;</li> <li>Michael Schout &lt;mschout@gkg.net&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li> <li>Neil Bowers &lt;neil@bowers.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Steve Bertrand &lt;steveb@cpan.org&gt;</li> <li>Svetlana &lt;svetlana.wiczer@gmail.com&gt;</li> <li>Troy Morehouse &lt;troymore@nbnet.nb.ca&gt;</li> <li>Yanick Champoux &lt;yanick@babyl.dyndns.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1998 by Maurice Aubrey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
