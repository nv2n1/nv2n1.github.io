---
title: "Mail::DKIM::Policy(3)"
name: "mail-dkim-policy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-policy/"
description: "Mail::DKIM::Policy – abstract base class for originator \"signing\" policies"
---

<p>Mail::DKIM::Policy – abstract base class for originator &quot;signing&quot; policies</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>SYNOPSIS</h2>
<pre><code>  # get all policies that apply to a verified message
  foreach my $policy ($dkim-&gt;policies)
  {
      # the name of this policy
      my $name = $policy-&gt;name;
      # the location in DNS where this policy was found
      my $location = $policy-&gt;location;
      # apply this policy to the message being verified
      my $result = $policy-&gt;apply($dkim);
  }</code></pre><h2>DESCRIPTION</h2>
<p>Between the various versions of the DomainKeys/DKIM standards, several different forms of sender &quot;signing&quot; policies have been defined. In order for the Mail::DKIM library to support these different policies, it uses several different subclasses. All subclasses support this general interface, so that a program using Mail::DKIM can support any and all policies found for a message.</p> <h2>METHODS</h2>
<p>These methods are supported by all classes implementing the Mail::DKIM::Policy interface.</p> <h3><b>apply()</b></h3>
<p>Apply the policy to the results of a DKIM verifier.</p>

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
</dl> <h3><b>as_string()</b></h3>
<p>The policy as a string.</p>
<p>Note that the string returned by this method will not necessarily have the tags ordered the same as the text record found in DNS.</p> <h3><b>is_implied_default_policy()</b></h3>
<p>Is this policy implied?</p>

<pre>  my $is_implied = $policy-&gt;is_implied_default_policy;
</pre>
<p>If you fetch the policy for a particular domain, but that domain does not have a policy published, then the &quot;default policy&quot; is in effect. Use this method to detect when that happens.</p> <h3><b>location()</b></h3>
<p>Where the policy was fetched from.</p>
<p>This is generally a domain name, the domain name where the policy was published.</p>
<p>If nothing is published for the domain, and the default policy was returned instead, the location will be &quot;undef&quot;.</p> <h3><b>name()</b></h3>
<p>Identify what type of policy this is.</p>
<p>This currently returns strings like &quot;sender&quot;, &quot;author&quot;, and &quot;ADSP&quot;. It is subject to change in the next version of Mail::DKIM.</p> <h2>SEE ALSO</h2>
<p>Mail::DKIM::DkPolicy - for RFC4870(historical) DomainKeys sender signing policies</p>
<p>Mail::DKIM::DkimPolicy - for early draft DKIM sender signing policies</p>
<p>Mail::DKIM::AuthorDomainPolicy - for Author Domain Signing Practices (ADSP)</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
