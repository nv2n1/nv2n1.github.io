---
title: "Mail::Milter::Module::HeaderRegex(3)"
name: "mail-milter-module-headerregex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-headerregex/"
description: "Mail::Milter::Module::HeaderRegex – milter to accept/reject messages with certain headers"
---

<p>Mail::Milter::Module::HeaderRegex – milter to accept/reject messages with certain headers</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::HeaderRegex;
    my $milter = new Mail::Milter::Module::HeaderRegex('^Foo: ');
    my $milter2 = &amp;HeaderRegex('^Foo: Bar'); # convenience</code></pre><h2>DESCRIPTION</h2>
<p>This milter module rejects messages at DATA phase if one of the message's headers matches user-supplied regular expressions.</p> <h2>METHODS</h2>
<p>new(REGEX[, ...])</p><p>Accepts one or more regular expressions, as strings or qr// precompiled regexes. They are tested in sequence, and the first match terminates checking.</p>
<p>set_message(MESSAGE)</p>
<p>Sets the message used when rejecting messages. This string may contain the substring %H, which will be replaced by the matching header name.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 67:</dt> 
<dd>You can't have =items (as at line 79) unless the first thing after the =over is an =item</dd>
</dl>
