---
title: "Net::OpenID::Extension::SimpleRegistration(3)"
name: "net-openid-extension-simpleregistration"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openid-extension-simpleregistration/"
description: "Net::OpenID::Extension::SimpleRegistration – Support for the Simple Registration extension (SREG)"
---

<p>Net::OpenID::Extension::SimpleRegistration – Support for the Simple Registration extension (SREG)</p> <h2>VERSION</h2>
<p>version 1.20</p> <h2>SYNOPSIS</h2>
<p>In Consumer...</p><pre><code>    my $sreg_req = $claimed_identity-&gt;add_extension_request('Net::OpenID::Extension::SimpleRegistration', (
        required_fields =&gt; [qw(nickname email)],
        optional_fields =&gt; [qw(country language timezone)],
        policy_url =&gt; "http://example.com/policy.html",
    ));</code></pre><p>Then, in Server, when handling the authentication request...</p><pre><code>    # FIXME: What object do we have in ::Server that can hold this method?
    my $sreg_req = $something-&gt;get_extension_request('Net::OpenID::Extension::SimpleRegistration');
    my $required_fields = $sreg_req-&gt;required_fields;
    my $optional_fields = $sreg_req-&gt;optional_fields;
    my $policy_url = $sreg_req-&gt;policy_url;</code></pre><p>When Server sends back its response...</p><pre><code>    # FIXME: Again, what object do we have to hold this method?
    my $sreg_res = $something-&gt;add_extension_response('Net::OpenID::Extension::SimpleRegistration', (
        nickname =&gt; $nickname,
        email =&gt; $email,
    ));</code></pre><p>And finally, when back in Consumer receiving the response:</p><pre><code>    my $sreg_res = $verified_identity-&gt;get_extension_response('Net::OpenID::Extension::SimpleRegistration');
    my $nickname = $sreg_res-&gt;nickname;
    my $email = $sreg_res-&gt;email;
    my $country = $sreg_res-&gt;country;
    my $language = $sreg_res-&gt;language;
    my $timezone = $sreg_res-&gt;timezone;</code></pre>
