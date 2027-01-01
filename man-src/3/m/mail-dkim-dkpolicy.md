---
title: "Mail::DKIM::DkPolicy(3)"
name: "mail-dkim-dkpolicy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-dkpolicy/"
description: "Mail::DKIM::DkPolicy – represents a DomainKeys Sender Signing Policy record"
---

<p>Mail::DKIM::DkPolicy – represents a DomainKeys Sender Signing Policy record</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>DESCRIPTION</h2>
<p>DomainKeys sender signing policies are described in RFC4870(historical). It is a record published in the message sender's (i.e. the person who transmitted the message) DNS that describes how they sign messages.</p> <h2>CONSTRUCTORS</h2> <h3><b>fetch()</b> - fetch a sender signing policy from DNS</h3>
<pre>  my $policy = Mail::DKIM::DkPolicy-&gt;fetch(
                   Protocol =&gt; 'dns',
                   Sender =&gt; 'joe@example.org',
               );
</pre>
<p>The following named arguments are accepted:</p>
<dl> 
<dt>Protocol</dt> 
<dd>always specify &quot;dns&quot;</dd> 
<dt>Author</dt> 
<dd>the &quot;author&quot; of the message for which policy is being checked. This is the first email address in the &quot;From&quot; header. According to RFC 2822, section 3.6.2, the &quot;From&quot; header lists who is responsible for writing the message.</dd> 
<dt>Sender</dt> 
<dd>the &quot;sender&quot; of the message for which policy is being checked. This is the first email address in the &quot;Sender&quot; header, or if there is not a &quot;Sender&quot; header, the &quot;From&quot; header. According to RFC 2822, section 3.6.2, the &quot;Sender&quot; header lists who is responsible for transmitting the message.</dd>
</dl>
<p>Depending on what type of policy is being checked, both the Sender and Author fields may need to be specified.</p>
<p>If a DNS error or timeout occurs, an exception is thrown.</p>
<p>Otherwise, a policy object of some sort will be returned. If no policy is actually published, then the &quot;default policy&quot; will be returned. To check when this happens, use</p>

<pre>  my $is_default = $policy-&gt;is_implied_default_policy;
</pre> <h3><b>new()</b> - construct a default policy object</h3>
<pre>  my $policy = Mail::DKIM::DkPolicy-&gt;new;
</pre> <h3><b>parse()</b> - gets a policy object by parsing a string</h3>
<pre>  my $policy = Mail::DKIM::DkPolicy-&gt;parse(
                   String =&gt; 'o=~; t=y'
               );
</pre> <h2>METHODS</h2> <h3><b>apply()</b> - apply the policy to the results of a DKIM verifier</h3>
<pre>  my $result = $policy-&gt;apply($dkim_verifier);
</pre>
<p>The caller must provide an instance of Mail::DKIM::Verifier, one which has already been fed the message being verified.</p>
<p>Possible results are:</p>
<dl> 
<dt>accept</dt> 
<dd>The message is approved by the sender signing policy.</dd> 
<dt>reject</dt> 
<dd>The message is rejected by the sender signing policy.</dd> 
<dt>neutral</dt> 
<dd>The message is neither approved nor rejected by the sender signing policy. It can be considered suspicious.</dd>
</dl> <h3><b>flags()</b> - get or set the flags (t=) tag</h3>
<p>A vertical-bar separated list of flags.</p> <h3><b>is_implied_default_policy()</b> - is this policy implied?</h3>
<pre>  my $is_implied = $policy-&gt;is_implied_default_policy;
</pre>
<p>If you fetch the policy for a particular domain, but that domain does not have a policy published, then the &quot;default policy&quot; is in effect. Use this method to detect when that happens.</p> <h3><b>location()</b> - where the policy was fetched from</h3>
<p>DomainKeys policies only have per-domain policies, so this will be the domain where the policy was published.</p>
<p>If nothing is published for the domain, and the default policy was returned instead, the location will be &quot;undef&quot;.</p> <h3><b>note()</b> - get or set the human readable notes (n=) tag</h3>
<p>Human readable notes regarding the record. Undef if no notes specified.</p> <h3><b>policy()</b> - get or set the outbound signing policy (o=) tag</h3>
<pre>  my $sp = $policy-&gt;policy;
</pre>
<p>Outbound signing policy for the entity. Possible values are:</p>
<dl> 
<dt>&quot;~&quot;</dt> 
<dd>The default. The domain may sign some (but not all) email.</dd> 
<dt>&quot;-&quot;</dt> 
<dd>The domain signs all email.</dd>
</dl> <h3><b>signall()</b> - true if policy is /-&quot;</h3> <h3><b>testing()</b> - checks the testing flag</h3>
<pre>  my $testing = $policy-&gt;testing;
</pre>
<p>If nonzero, the testing flag is set on the signing policy, and the verify should not consider a message suspicious based on this policy.</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
