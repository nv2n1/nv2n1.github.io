---
title: "Mail::Milter::Module::VirusBounceSpew(3)"
name: "mail-milter-module-virusbouncespew"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-virusbouncespew/"
description: "Mail::Milter::Module::VirusBounceSpew – milter to reject antivirus messages typically sent to forged \"senders\""
---

<p>Mail::Milter::Module::VirusBounceSpew – milter to reject antivirus messages typically sent to forged &quot;senders&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::VirusBounceSpew;
    my $milter = new Mail::Milter::Module::VirusBounceSpew;
    my $milter2 = &amp;VirusBounceSpew; # convenience</code></pre><h2>DESCRIPTION</h2>
<p>This module rejects messages at the DATA phase by searching for known signs of misconfigured antivirus software. An increasing problem on the Internet as of this writing is a tendency for viruses and trojans to send mail with a forged envelope from address. This is triggering antivirus warning messages back to these forged senders.</p> <h2>METHODS</h2>
<p><b>new()</b></p><p>Creates a VirusBounceSpew milter object. The match rules are internally hardcoded and may be examined by reading the module source.</p>
<p>set_message(MESSAGE)</p>
<p>Sets the message used when rejecting messages.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p> <h2>BUGS</h2>
<p>The rules could be much simpler, but at risk of catching legit mail. A future release will simplify the regex tests.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 70:</dt> 
<dd>You can't have =items (as at line 82) unless the first thing after the =over is an =item</dd>
</dl>
