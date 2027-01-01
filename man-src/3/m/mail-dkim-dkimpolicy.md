---
title: "Mail::DKIM::DkimPolicy(3)"
name: "mail-dkim-dkimpolicy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-dkimpolicy/"
description: "Mail::DKIM::DkimPolicy – represents a DKIM Sender Signing Practices record"
---

<p>Mail::DKIM::DkimPolicy – represents a DKIM Sender Signing Practices record</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>DESCRIPTION</h2>
<p>The Sender Signing Practices (SSP) record can be published by any domain to help a receiver know what to do when it encounters an unsigned message claiming to originate from that domain.</p>
<p>The record is published as a DNS TXT record at _policy._domainkey.DOMAIN where DOMAIN is the domain of the message's &quot;From&quot; address.</p>
<p>This record format has been superceded by ADSP. See Mail::DKIM::AuthorDomainPolicy for information about ADSP. It is implemented here because at one time it appeared this is what would be standardized by the IETF. It will be removed from Mail::DKIM at some point in the future. The last version of the SSP specification can be found at &lt;http://tools.ietf.org/html/draft-ietf-dkim-ssp-02&gt;.</p> <h2>CONSTRUCTORS</h2> <h3><b>fetch()</b></h3>
<p>Lookup a DKIM signing practices record.</p>

<pre>  my $policy = Mail::DKIM::DkimPolicy-&gt;fetch(
            Protocol =&gt; 'dns',
            Author =&gt; 'jsmith@example.org',
          );
</pre> <h3><b>new()</b></h3>
<p>Construct a default policy object.</p>

<pre>  my $policy = Mail::DKIM::DkimPolicy-&gt;new;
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
</dl> <h3><b>flags()</b></h3>
<p>Get or set the flags (t=) tag.</p>
<p>A colon-separated list of flags. Flag values are:</p>
<dl> 
<dt>y</dt> 
<dd>The entity is testing signing practices, and the Verifier SHOULD NOT consider a message suspicious based on the record.</dd> 
<dt>s</dt> 
<dd>The signing practices apply only to the named domain, and not to subdomains.</dd>
</dl> <h3><b>is_implied_default_policy()</b></h3>
<p>Is this policy implied?</p>

<pre>  my $is_implied = $policy-&gt;is_implied_default_policy;
</pre>
<p>If you fetch the policy for a particular domain, but that domain does not have a policy published, then the &quot;default policy&quot; is in effect. Use this method to detect when that happens.</p> <h3><b>location()</b></h3>
<p>Where the policy was fetched from.</p>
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
<dd>All mail from the entity is signed. (The DKIM signature can use any domain, not necessarily matching the From: address.)</dd> 
<dt>&quot;strict&quot;</dt> 
<dd>All mail from the entity is signed with Originator signatures. (The DKIM signature uses a domain matching the From: address.)</dd>
</dl> <h3><b>signall()</b></h3>
<p>True if policy is &quot;all&quot;.</p> <h3><b>signall_strict()</b></h3>
<p>True if policy is &quot;strict&quot;.</p> <h3><b>testing()</b></h3>
<p>Checks the testing flag.</p>

<pre>  my $testing = $policy-&gt;testing;
</pre>
<p>If nonzero, the testing flag is set on the signing policy, and the verify should not consider a message suspicious based on this policy.</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>If a sender signing policy is not found for a given domain, the <b>fetch()</b> method should search the parent domains, according to section 4 of the dkim-ssp Internet Draft.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
