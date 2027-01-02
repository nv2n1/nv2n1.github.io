---
title: "Mail::Milter::Wrapper::DeferToRCPT(3)"
name: "mail-milter-wrapper-defertorcpt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-wrapper-defertorcpt/"
description: "Mail::Milter::Wrapper::DeferToRCPT – milter wrapper to delay failure returns"
---

<p>Mail::Milter::Wrapper::DeferToRCPT – milter wrapper to delay failure returns</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Wrapper::DeferToRCPT;
    my $milter = ...;
    my $wrapper = new Mail::Milter::Wrapper::DeferToRCPT($milter);
    my $wrapper2 = &amp;DeferToRCPT($milter); # convenience</code></pre><h2>DESCRIPTION</h2>
<p>Mail::Milter::Wrapper::DeferToRCPT is a convenience milter wrapper which defers any error return during the &quot;connect&quot;, &quot;helo&quot;, and/or &quot;envfrom&quot; callbacks to the &quot;envrcpt&quot; callback.</p>
<p>Many broken client mailers exist in the real world and will do such things as instantaneously reconnect when receiving an error at the MAIL FROM: stage. This wrapper ensures that errors are never propagated back to the MTA until at least the RCPT TO: phase.</p>
<p>Errors in &quot;connect&quot; and &quot;helo&quot; will apply to the entire SMTP transaction. Errors in &quot;envfrom&quot; will only apply to that particular message.</p>
<p>This wrapper can also be used to enhance logging. Though the contained milter may wish to reject a mail in progress, it may be useful for logging purposes to capture the HELO string, sender, and recipient addresses of each attempted mail.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Wrapper</p>
