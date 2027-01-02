---
title: "Email::Sender::Transport::Test(3)"
name: "email-sender-transport-test"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-transport-test/"
description: "Email::Sender::Transport::Test – deliver mail in memory for testing"
---

<p>Email::Sender::Transport::Test – deliver mail in memory for testing</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>DESCRIPTION</h2>
<p>This transport is meant for testing email deliveries in memory. It will store a record of any delivery made so that they can be inspected afterward.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>deliveries</h3>
<p>By default, the Test transport will not allow partial success and will always succeed. It can be made to fail predictably, however, if it is extended and its &quot;recipient_failure&quot; or &quot;delivery_failure&quot; methods are overridden. These methods are called as follows:</p>

<pre>  $self-&gt;delivery_failure($email, $envelope);
  $self-&gt;recipient_failure($to);
</pre>
<p>If they return true, the sending will fail. If the transport was created with a true &quot;allow_partial_success&quot; attribute, recipient failures can cause partial success to be returned.</p>
<p>For more flexible failure modes, you can override more aggressively or can use Email::Sender::Transport::Failable.</p>
<p>This attribute stores an arrayref of all the deliveries made via the transport. The &quot;clear_deliveries&quot; method returns a list of them.</p>
<p>Each delivery is a hashref, in the following format:</p>

<pre>  {
    email     =&gt; $email,
    envelope  =&gt; $envelope,
    successes =&gt; \@ok_rcpts,
    failures  =&gt; \@failures,
  }
</pre>
<p>Both successful and failed deliveries are stored.</p>
<p>A number of methods related to this attribute are provided:</p>
<ul> <li>delivery_count</li> <li>clear_deliveries</li> <li>shift_deliveries</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
