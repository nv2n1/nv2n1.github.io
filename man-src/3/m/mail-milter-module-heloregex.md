---
title: "Mail::Milter::Module::HeloRegex(3)"
name: "mail-milter-module-heloregex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-heloregex/"
description: "Mail::Milter::Module::HeloRegex – milter to accept/reject connections with certain HELO values"
---

<p>Mail::Milter::Module::HeloRegex – milter to accept/reject connections with certain HELO values</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::HeloRegex;
    my $milter = new Mail::Milter::Module::HeloRegex('^foo\.com$');
    my $milter2 = &amp;HeloRegex('^foo\.com$'); # convenience</code></pre><h2>DESCRIPTION</h2>
<p>This milter module rejects entire SMTP connections if the connecting client issues a HELO command matching user-supplied regular expressions. Note that only the initial word of the HELO string is tested; any EHLO parameters are not checked by the regexes.</p> <h2>METHODS</h2>
<p>new(REGEX[, ...])</p><p>Accepts one or more regular expressions, as strings or qr// precompiled regexes. They are tested in sequence, and the first match terminates checking.</p>
<p>set_message(MESSAGE)</p>
<p>Sets the message used when rejecting messages. This string may contain the substring %H, which will be replaced by the matching HELO parameter.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 69:</dt> 
<dd>You can't have =items (as at line 81) unless the first thing after the =over is an =item</dd>
</dl>
