---
title: "Mail::Milter::Chain(3)"
name: "mail-milter-chain"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-chain/"
description: "Mail::Milter::Chain – Perl extension for chaining milter callbacks"
---

<p>Mail::Milter::Chain – Perl extension for chaining milter callbacks</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Chain;
    my $chain = new Mail::Milter::Chain({ connect =&gt; \&amp;foo, ... }, ...);
    $chain-&gt;register({ connect =&gt; \&amp;bar, ... });
    $chain-&gt;register({ connect =&gt; \&amp;baz, ... });
    $chain-&gt;accept_break(1);
    use Sendmail::Milter;
    ...
    Sendmail::Milter::register('foo', $chain, SMFI_CURR_ACTS);</code></pre><h2>DESCRIPTION</h2>
<p>Mail::Milter::Chain allows multiple milter callback sets to be registered in a single milter server instance, simulating multiple milters running in separate servers. This is typically much less resource intensive than running each milter in its own server process.</p>
<p>Any contained milter returning SMFIS_REJECT, SMFIS_TEMPFAIL, or SMFIS_DISCARD will terminate the entire chain and return the respective code up to the containing chain or milter server.</p>
<p>Normally, a milter returning SMFIS_ACCEPT will remove only that milter from the chain, allowing others to continue processing the message. Alternatively, SMFIS_ACCEPT can be made to terminate the entire chain as is done for error results; see &quot;accept_break()&quot; below.</p>
<p>A &quot;Mail::Milter::Chain&quot; is itself a milter callback hash reference, and can thus be passed directly to &quot;Sendmail::Milter::register()&quot; or another Mail::Milter::Chain container. IMPORTANT CAVEAT: Once this object has been registered with a parent container (a milter or another chain), DO NOT call &quot;register()&quot; on this object any longer. This will result in difficult to diagnose problems at callback time.</p> <h2>METHODS</h2>
<dl> 
<dt>new([HASHREF, ...])</dt> 
<dd>Creates a Mail::Milter::Chain object. For convenience, accepts one or more hash references corresponding to individual callback sets that will be registered with this chain.</dd> 
<dt>accept_break(FLAG)</dt> 
<dd>If FLAG is 0 (the default), SMFIS_ACCEPT will only remove the current milter from the list of callbacks, thus simulating a completely independent milter server. <p>If FLAG is 1, SMFIS_ACCEPT will terminate the entire chain and propagate SMFIS_ACCEPT up to the parent chain or milter server. This allows a milter to provide a sort of &quot;whitelist&quot; effect, where SMFIS_ACCEPT speaks for the entire chain rather than just one milter callback set.</p> <p>This method returns a reference to the object itself, allowing this method call to be chained.</p> </dd> 
<dt>register(HASHREF)</dt> 
<dd>Registers a callback set with this chain. Do not call after this chain has itself been registered with a parent container (chain or milter server).</dd>
</dl> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter, Sendmail::Milter</p>
