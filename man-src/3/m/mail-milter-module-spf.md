---
title: "Mail::Milter::Module::SPF(3)"
name: "mail-milter-module-spf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-spf/"
description: "Mail::Milter::Module::SPF – milter to use Sender Policy Framework for accept/reject"
---

<p>Mail::Milter::Module::SPF – milter to use Sender Policy Framework for accept/reject</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::SPF;
    my $milter = new Mail::Milter::Module::SPF;
    my $milter2 = &amp;SPF; # convenience</code></pre><h2>WARNING</h2>
<p>This module is known to have major problems. It should NOT be used in a production environment at this time.</p> <h2>DESCRIPTION</h2>
<p>This milter module rejects any mail from a sender (in the MAIL FROM part of the SMTP transaction, not in the From: header) if that sender's domain publishes a Sender Policy Framework (SPF) record denying access to the connection host.</p>
<p>The pass/fail result from SPF is configurable as to whether mail will be accepted or rejected immediately. By default, this module will reject a sender whose SPF lookup returns &quot;fail&quot;, and allow others to pass, setting a Received-SPF: header with the SPF lookup result. See the methods below for knobs tunable for different situations.</p>
<p>This module requires the Mail::SPF::Query module (version 1.996 or later) to be installed in order to fetch the SPF record.</p>
<p>Be sure to read BUGS at the bottom of this documentation for a list of currently unsupported features.</p> <h2>METHODS</h2>
<p><b>new()</b></p><p>Creates a SPF object. There are no arguments to configure this module from the constructor; see the methods below for changeable options.</p>
<p>add_header(HEADERNAME)</p>
<p>Tell this module to append a header on messages which are not rejected, indicating the SPF result value and a comment explaining the result. By default, this is enabled with the standard header name &quot;Received-SPF&quot;.</p>
<p>Note that this header is not appended if whitelist_pass(1) is in effect, and a sender is whitelisted by a SPF &quot;pass&quot; result. This is because whitelisting skips all other mail processing, so this module cannot add headers at the end of processing.</p>
<p>If HEADERNAME is undef, the header is disabled and will not be appended to any message.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>ignore_softfail(FLAG)</p>
<p>If FLAG is 0, a SPF record resulting in &quot;softfail&quot; will be rejected as if the result were &quot;fail&quot;.</p>
<p>If FLAG is 1 (the default), a &quot;softfail&quot; is ignored, treated as if it returned &quot;neutral&quot;.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>ignore_tempfail(FLAG)</p>
<p>If FLAG is 0 (the default), a DNS lookup which fails the underlying DNS query (a SPF &quot;error&quot; result) will cause the milter to return a temporary failure result (SMFIS_TEMPFAIL).</p>
<p>If FLAG is 1, a temporary DNS failure will be treated as if the lookup resulted in an empty record set (and thus a SPF &quot;none&quot; result).</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>local_rules(RULETEXT)</p>
<p>Add one or more SPF rules to try before a &quot;-all&quot; or &quot;?all&quot; record is encountered, in an attempt to validate the mail. This is useful for enumerating secondary MX servers or non-SRS-compliant forwarding systems which send mail to this host.</p>
<p>The rules must be contained in a single string, separated by spaces.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>set_message(MESSAGE)</p>
<p>Sets the message used when rejecting messages. This string may contain the substring %M, which will be replaced by the matching e-mail address, and/or %E, which will be replaced by the SPF explanatory URL and text.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>whitelist_pass(FLAG)</p>
<p>If FLAG is 0 (the default), a SPF &quot;pass&quot; result will be treated like any other non-failure result, allowing the message to pass through without other special handling.</p>
<p>If FLAG is 1, a SPF &quot;pass&quot; result will cause this module to return SMFIS_ACCEPT, a value that is used by the <b>accept_break</b>(1) behavior of Mail::Milter::Chain, to ignore the results of other modules in the chain. Note that because SPF does not accept or reject until the MAIL FROM: stage, it may be necessary to embed a DeferToRCPT wrapper into the whitelisting chain. For example,</p>

<pre>    use Mail::Milter::Chain;
    use Mail::Milter::Module::SPF;
    use Mail::Milter::Wrapper::DeferToRCPT;
    my $spf_whitelisted_chain = new Mail::Milter::Chain(
        &amp;SPF-&gt;whitelist_pass(1),
        &amp;DeferToRCPT(new Mail::Milter::Chain(
            $milter1, ...
        ))
    )-&gt;accept_break(1);
</pre>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p> <h2>BUGS</h2>
<p>Currently this module only handles IPv4 connecting hosts. IPv6 hosts pass through without any SPF handling.</p>
<p>This module does not currently support the &quot;result2()&quot; form of the SPF query for special secondary-MX handling. Currently &quot;local_rules()&quot; must be used to set up SPF exceptions for those secondary MX hosts.</p>
<p>The &quot;best_guess()&quot; and &quot;trusted_forwarder()&quot; special lookups are not yet supported.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object, Mail::SPF::Query</p>
<p>the Sender Policy Framework Web site, http://spf.pobox.com/</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 89:</dt> 
<dd>You can't have =items (as at line 101) unless the first thing after the =over is an =item</dd>
</dl>
