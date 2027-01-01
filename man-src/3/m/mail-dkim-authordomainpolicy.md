---
title: "Mail::DKIM::AuthorDomainPolicy(3)"
name: "mail-dkim-authordomainpolicy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-authordomainpolicy/"
description: "Mail::DKIM::AuthorDomainPolicy – represents an Author Domain Signing Practices (ADSP) record"
---

<p>Mail::DKIM::AuthorDomainPolicy – represents an Author Domain Signing Practices (ADSP) record</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>DESCRIPTION</h2>
<p>The Author Domain Signing Policies (ADSP) record can be published by any domain to help a receiver know what to do when it encounters an unsigned message claiming to originate from that domain.</p>
<p>The record is published as a DNS TXT record at _adsp._domainkey.DOMAIN where DOMAIN is the domain of the message's &quot;From&quot; address.</p>
<p>More details about this record can be found by reading the specification itself at &lt;http://tools.ietf.org/html/rfc5617&gt;.</p> <h2>CONSTRUCTORS</h2> <h3><b>fetch()</b></h3>
<p>Lookup an ADSP record in DNS.</p>

<pre>  my $policy = Mail::DKIM::AuthorDomainPolicy-&gt;fetch(
            Protocol =&gt; 'dns',
            Author =&gt; 'jsmith@example.org',
          );
</pre>
<p>If the ADSP record is found and appears to be valid, an object containing that record's information will be constructed and returned. If the ADSP record is blank or simply does not exist, an object representing the default policy will be returned instead. (See also &quot;<b>is_implied_default_policy()</b>&quot;.) If a DNS error occurs (e.g. SERVFAIL or time-out), this method will &quot;die&quot;.</p> <h3><b>new()</b></h3>
<p>Construct a default policy object.</p>

<pre>  my $policy = Mail::DKIM::AuthorDomainPolicy-&gt;new;
</pre> <h3><b>parse()</b></h3>
<p>Construct an ADSP record from a string.</p>

<pre>  my $policy = Mail::DKIM::AuthorDomainPolicy-&gt;parse(
          String =&gt; 'dkim=all',
          Domain =&gt; 'aaa.example',
      );
</pre> <h2>METHODS</h2> <h3><b>apply()</b></h3>
<p>Apply the policy to the results of a DKIM verifier.</p>

<pre>  my $result = $policy-&gt;apply($dkim_verifier);
</pre>
<p>The caller must provide an instance of Mail::DKIM::Verifier, one which has already been fed the message being verified.</p>
<p>Possible results are:</p>
<dl> 
<dt>accept</dt> 
<dd>The message is approved by the sender signing policy.</dd> 
<dt>reject</dt> 
<dd>The message is rejected by the sender signing policy. It can be considered very suspicious.</dd> 
<dt>neutral</dt> 
<dd>The message is neither approved nor rejected by the sender signing policy. It can be considered somewhat suspicious.</dd>
</dl>
<p>Note: in the future, these values may become: <br/> none - no ADSP record is published <br/> pass - a passing signature is present <br/> fail - ADSP record is &quot;all&quot; and no passing signature is found <br/> discard - ADSP record is &quot;discardable&quot; and no passing signature is found <br/> nxdomain - the DNS domain does not exist <br/> temperror - transient error occurred <br/> permerror - non-transient error occurred</p> <h3><b>is_implied_default_policy()</b></h3>
<p>Tells whether this policy implied.</p>

<pre>  my $is_implied = $policy-&gt;is_implied_default_policy;
</pre>
<p>If you fetch the policy for a particular domain, but that domain does not have a policy published, then the &quot;default policy&quot; is in effect. Use this method to detect when that happens.</p> <h3><b>location()</b></h3>
<p>Tells where the policy was fetched from.</p>
<p>If the policy is domain-wide, this will be domain where the policy was published.</p>
<p>If the policy is user-specific, TBD.</p>
<p>If nothing is published for the domain, and the default policy was returned instead, the location will be &quot;undef&quot;.</p> <h3><b>policy()</b></h3>
<p>Get or set the outbound signing policy (dkim=) tag.</p>

<pre>  my $sp = $policy-&gt;policy;
</pre>
<p>Outbound signing policy for the entity. Possible values are:</p>
<dl> 
<dt>&quot;unknown&quot;</dt> 
<dd>The default. The entity may sign some or all email.</dd> 
<dt>&quot;all&quot;</dt> 
<dd>All mail from the domain is expected to be signed, using a valid Author signature, but the author does not suggest discarding mail without a valid signature.</dd> 
<dt>&quot;discardable&quot;</dt> 
<dd>All mail from the domain is expected to be signed, using a valid Author signature, and the author is so confident that non-signed mail claiming to be from this domain can be automatically discarded by the recipient's mail server.</dd> 
<dt>&quot;NXDOMAIN&quot;</dt> 
<dd>The domain is out of scope, i.e., the domain does not exist in the DNS.</dd>
</dl> <h3><b>signall()</b></h3>
<p>True if policy is &quot;all&quot;.</p> <h3><b>signall_discardable()</b></h3>
<p>True if policy is &quot;strict&quot;.</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Section 4.3 of the specification says to perform a query on the domain itself just to see if it exists. This class is not currently doing that, i.e. it might report NXDOMAIN because _adsp._domainkey.example.org is nonexistent, but it should not be treated the same as example.org being nonexistent.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
