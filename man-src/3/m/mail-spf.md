---
title: "Mail::SPF(3)"
name: "mail-spf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf/"
description: "Mail::SPF – An object-oriented implementation of Sender Policy Framework"
---

<p>Mail::SPF – An object-oriented implementation of Sender Policy Framework</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::SPF;
    my $spf_server  = Mail::SPF::Server-&gt;new();
    my $request     = Mail::SPF::Request-&gt;new(
        versions        =&gt; [1, 2],              # optional
        scope           =&gt; 'mfrom',             # or 'helo', 'pra'
        identity        =&gt; 'fred@example.com',
        ip_address      =&gt; '192.168.0.1',
        helo_identity   =&gt; 'mta.example.com'    # optional,
                                                #   for %{h} macro expansion
    );
    my $result      = $spf_server-&gt;process($request);
    print("$result\n");
    my $result_code     = $result-&gt;code;        # 'pass', 'fail', etc.
    my $local_exp       = $result-&gt;local_explanation;
    my $authority_exp   = $result-&gt;authority_explanation
        if $result-&gt;is_code('fail');
    my $spf_header      = $result-&gt;received_spf_header;</code></pre><h2>DESCRIPTION</h2>
<p><b>Mail::SPF</b> is an object-oriented implementation of Sender Policy Framework (SPF). See &lt;https://tools.ietf.org/html/rfc7208&gt; for more information about SPF.</p>
<p>This class collection aims to fully conform to the SPF specification (RFC 4408) so as to serve both as a production quality SPF implementation and as a reference for other developers of SPF implementations.</p> <h2>SEE ALSO</h2>
<p>Mail::SPF::Server, Mail::SPF::Request, Mail::SPF::Result</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>REFERENCES</h2>
<dl> 
<dt>The SPF project</dt> 
<dd>&lt;http://www.open-spf.org/&gt;</dd> 
<dt>The SPFv1 specification (RFC 7208)</dt> 
<dd>&lt;http://www.open-spf.org/Specifications&gt;, &lt;https://tools.ietf.org/html/rfc7208&gt;</dd>
</dl> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
