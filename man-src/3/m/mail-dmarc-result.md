---
title: "Mail::DMARC::Result(3)"
name: "mail-dmarc-result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc-result/"
description: "Mail::DMARC::Result – an aggregate report result object"
---

<p>Mail::DMARC::Result – an aggregate report result object</p> <h2>VERSION</h2>
<p>version 1.20260306</p> <h2>OVERVIEW</h2>
<p>A Result object is the product of instantiating a DMARC::PurePerl object, populating the variables, and running $dmarc-&gt;validate. The results object looks like this:</p>

<pre>    result       =&gt; 'pass',   # pass, fail
    disposition  =&gt; 'none',   # reject, quarantine, none
    reason       =&gt; [         # there can be many reasons...
            {
                type     =&gt; '',   # forwarded, sampled_out, trusted_forwarder,
                comment  =&gt; '',   #   mailing_list, local_policy, other
            },
        ],
    dkim         =&gt; 'pass',   # pass, fail
    dkim_align   =&gt; 'strict', # strict, relaxed
    spf          =&gt; 'pass',   # pass, fail
    spf_align    =&gt; 'strict', # strict, relaxed
    published    =&gt; L&lt;Mail::DMARC::Policy&gt;,
</pre>
<p>Reasons are optional and may not be present.</p>
<p>The dkim_align and spf_align fields will only be present if the corresponding test value equals pass. They are additional info not specified by the DMARC spec.</p> <h2>METHODS</h2> <h3>published</h3>
<p>Published is a Mail::DMARC::Policy tagged with a domain. The domain attribute is the DNS domain name where the DMARC record was found. This may not be the same as the header_from domain (ex: bounces.amazon.com -vs- amazon.com).</p> <h3>result</h3>
<p>Whether the message passed the DMARC test. Possible values are: pass, fail.</p>
<p>In order to pass, at least one authentication alignment must pass. The 2013 draft defines two authentication methods: DKIM and SPF. The list is expected to grow.</p> <h3>disposition</h3>
<p>When the DMARC result is not <i>pass</i>, disposition is the results of applying DMARC policy to a message. Generally this is the same as the header_from domains published DMARC policy. When it is not, the reason SHOULD be specified.</p> <h3>dkim</h3>
<p>Whether the message passed or failed DKIM alignment. In order to pass the DMARC DKIM alignment test, a DKIM signature that matches the RFC5322.From domain must be present. An unsigned messsage, a message with an invalid signature, or signatures that don't match the RFC5322.From field are all considered failures.</p> <h3>dkim_align</h3>
<p>If the message passed the DKIM alignment test, this indicates whether the alignment was strict or relaxed.</p> <h3>spf</h3>
<p>Whether the message passed or failed SPF alignment. To pass SPF alignment, the RFC5321.MailFrom domain must match the RFC5322.From field.</p> <h3>spf_align</h3>
<p>If the message passed the SPF alignment test, this indicates whether the alignment was strict or relaxed.</p> <h3>reason</h3>
<p>If the applied policy differs from the sites published policy, the result policy should contain a reason and optionally a comment.</p>
<p>A DMARC result reason has two attributes, type, and comment.</p>

<pre>    reason =&gt; {
        type =&gt;  '',
        comment =&gt; '',
    },
</pre>
<p><i>type</i></p>
<p>The following reason types are defined and valid:</p>

<pre>    forwarded
    sampled_out
    trusted_forwarder
    mailing_list
    local_policy
    other
</pre>
<p><i>comment</i></p>
<p>Comment is a free form text field.</p> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
