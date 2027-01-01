---
title: "Data::Validate::Domain(3)"
name: "data-validate-domain"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-validate-domain/"
description: "Data::Validate::Domain – Domain and host name validation"
---

<p>Data::Validate::Domain – Domain and host name validation</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Validate::Domain qw(is_domain);
  # as a function
  my $test = is_domain($suspect);
  die "$test is not a domain" unless $test;
  # or
  die "$test is not a domain" unless is_domain($suspect, \%options);
  # or as an object
  my $v = Data::Validate::Domain-&gt;new(%options);
  die "$test is not a domain" unless $v-&gt;is_domain($suspect);</code></pre><h2>DESCRIPTION</h2>
<p>This module offers a few subroutines for validating domain and host names.</p> <h2>FUNCTIONS</h2>
<p>All of the functions below are exported by default.</p>
<p>All of the functions return an untainted value on success and a false value (&quot;undef&quot; or an empty list) on failure. In scalar context, you should check that the return value is defined, because something like is_domain_label('0') will return a defined but false value.</p>
<p>The value to test is always the first (and often only) argument.</p>
<p>Note that none of these functions test whether a domain or hostname is actually resolvable or reachable.</p> <h3>Data::Validate::Domain-&gt;<b>new()</b></h3>
<p>This method constructs a validation object. It accepts the following arguments:</p>
<ul> <li>domain_allow_underscore <p>According to RFC underscores are forbidden in hostnames but not domain names. By default is_domain(), is_domain_label(), and is_hostname() will fail if the value to be checked includes underscores. Setting this to a true value will allow the use of underscores in all functions.</p> </li> <li>domain_allow_single_label <p>By default is_domain() will fail if you ask it to verify a domain that only has a single label i.e. &quot;neely.cx&quot; is good, but &quot;com&quot; would fail. If you set this option to a true value then is_domain() will allow single label domains through. This is most likely to be useful in combination with the &quot;domain_private_tld&quot; argument.</p> </li> <li>domain_disable_tld_validation <p>Disables TLD validation for is_domain(). This may be useful if you need to check domains with new gTLDs that have not yet been added to Net::Domain::TLD.</p> </li> <li>domain_private_tld <p>By default is_domain() requires all domains to have a valid public TLD (i.e. com, net, org, uk, etc). This is verified using the Net::Domain::TLD module. This behavior can be extended in two different ways. You can provide either a hash reference where additional TLDs are keys or you can supply a regular expression.</p> <p>NOTE: The TLD is normalized to the lower case form prior to the check being done. This is done only for the TLD check, and does not alter the output in any way.</p> <p>Hashref example:</p>  <pre>  domain_private_tld =&gt; {
      privatetld1 =&gt; 1,
      privatetld2 =&gt; 1,
  }
    </pre> <p>Regular expression example:</p>  <pre> domain_private_tld =&gt; qr /^(?:privatetld1|privatetld2)$/,
    </pre> </li>
</ul> <h3>is_domain($domain, \%options)</h3>
<p>This can be called as either a subroutine or a method. If called as a sub, you can pass any of the arguments accepted by the constructor as options. If called as a method, any additional options are ignored.</p>
<p>This returns the untainted domain name if the given $domain is a valid domain.</p>
<p>A dotted quad (such as 127.0.0.1) is not considered a domain and will return false. See Data::Validate::IP for IP Validation.</p>
<p>Per RFC 1035, this sub does accept a value ending in a single period (i.e. &quot;domain.com.&quot;) to be a valid domain. This is called an absolute domain name, and should be properly resolved by any DNS tool (tested with &quot;dig&quot;, &quot;ssh&quot;, and Net::DNS).</p>
<dl> 
<dt><i>From RFC 952</i></dt> 
<dd> <pre>   A &quot;name&quot; (Net, Host, Gateway, or Domain name) is a text string up
   to 24 characters drawn from the alphabet (A-Z), digits (0-9), minus
   sign (-), and period (.). Note that periods are only allowed when
   they serve to delimit components of &quot;domain style names&quot;.
   No blank or space characters are permitted as part of a
   name. No distinction is made between upper and lower case. The first
   character must be an alpha character [Relaxed in RFC 1123] . The last
   character must not be a minus sign or period.
    </pre> </dd> 
<dt><i>From RFC 1035</i></dt> 
<dd> <pre>    labels          63 octets or less
    names           255 octets or less
    [snip] limit the label to 63 octets or less.
    To simplify implementations, the total length of a domain name (i.e.,
    label octets and label length octets) is restricted to 255 octets or
    less.
    </pre> </dd> 
<dt><i>From RFC 1123</i></dt> 
<dd> <pre>    One aspect of host name syntax is hereby changed: the
    restriction on the first character is relaxed to allow either a
    letter or a digit. Host software MUST support this more liberal
    syntax.
    Host software MUST handle host names of up to 63 characters and
    SHOULD handle host names of up to 255 characters.
    </pre> </dd>
</dl> <h3>is_hostname($hostname, \%options)</h3>
<p>This can be called as either a subroutine or a method. If called as a sub, you can pass any of the arguments accepted by the constructor as options. If called as a method, any additional options are ignored.</p>
<p>This returns the untainted hostname if the given $hostname is a valid hostname.</p>
<p>Hostnames are not required to end in a valid TLD.</p> <h3>is_domain_label($label, \%options)</h3>
<p>This can be called as either a subroutine or a method. If called as a sub, you can pass any of the arguments accepted by the constructor as options. If called as a method, any additional options are ignored.</p>
<p>This returns the untainted label if the given $label is a valid label.</p>
<p>A domain label is simply a single piece of a domain or hostname. For example, the &quot;www.foo.com&quot; hostname contains the labels &quot;www&quot;, &quot;foo&quot;, and &quot;com&quot;.</p> <h2>SEE ALSO</h2>
<p><b>[RFC 1034] [RFC 1035] [RFC 2181] [RFC 1123]</b></p>
<dl> 
<dt>Data::Validate</dt> 
 
<dt>Data::Validate::IP</dt> 

</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Richard Sonnen &lt;<i>sonnen@richardsonnen.com</i>&gt; for writing the Data::Validate module.</p>
<p>Thanks to Len Reed &lt;<i>lreed@levanta.com</i>&gt; for helping develop the options mechanism for Data::Validate modules.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Data-Validate-Domain/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Data-Validate-Domain can be found at &lt;https://github.com/houseabsolute/Data-Validate-Domain&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Neil Neely &lt;neil@neely.cx&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Anirvan Chatterjee &lt;anirvan@users.noreply.github.com&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Felipe Gasper &lt;felipe@felipegasper.com&gt;</li> <li>Gregory Oschwald &lt;goschwald@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Neil Neely.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
