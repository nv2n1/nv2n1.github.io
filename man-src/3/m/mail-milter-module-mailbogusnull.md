---
title: "Mail::Milter::Module::MailBogusNull(3)"
name: "mail-milter-module-mailbogusnull"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-mailbogusnull/"
description: "Mail::Milter::Module::MailBogusNull – milter to reject null-sender mail to multiple recipients"
---

<p>Mail::Milter::Module::MailBogusNull – milter to reject null-sender mail to multiple recipients</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::MailBogusNull;
    my $milter = new Mail::Milter::Module::MailBogusNull;
    my $milter2 = &amp;MailBogusNull; # convenience
    $milter2-&gt;set_message('Null sender mail should go to only one recipient');</code></pre><h2>DESCRIPTION</h2>
<p>This milter module rejects any mail from a &quot;null sender&quot; (empty &quot;&lt;&gt;&quot; address) which attempts to deliver to multiple recipients. Normal delivery status notifications are intended for a single message, and thus should only ever be addressed to a single recipient.</p> <h2>METHODS</h2>
<p><b>new()</b></p><p>Creates a MailBogusNull object. There are no arguments to configure this module, as it is a fixed check.</p>
<p>set_message(MESSAGE)</p>
<p>Sets the message used when rejecting messages.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 73:</dt> 
<dd>You can't have =items (as at line 85) unless the first thing after the =over is an =item</dd>
</dl>
