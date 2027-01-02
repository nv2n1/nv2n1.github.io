---
title: "Mail::Milter::Module::AccessDB(3)"
name: "mail-milter-module-accessdb"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-accessdb/"
description: "Mail::Milter::Module::AccessDB – emulator for Sendmail \"access_db\" in a milter"
---

<p>Mail::Milter::Module::AccessDB – emulator for Sendmail &quot;access_db&quot; in a milter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::AccessDB;
    my $milter = new Mail::Milter::Module::AccessDB(\%hashref);
    my $milter2 = &amp;AccessDB(\%hashref); # convenience</code></pre><h2>DESCRIPTION</h2>
<p>Sendmail's &quot;access_db&quot; is a powerful access restriction database tool, but it is limited only to data explicitly available through the SMTP session. This milter module allows rewriting to take place (such as through Mail::Milter::Wrapper::DecodeSRS) before applying the access rules.</p>
<p>Not all access_db functionality is duplicated here; some is unimplemented, while some is Sendmail-internal only. See DATABASE FORMAT, below, for a list of supported tags and result codes in this module.</p>
<p>NOTE: As of this version, this module might not be thread-safe. A future version of this module will share the hashref between threads and lock it properly.</p>
<p>ESPECIALLY NOTE: This module is highly experimental, does not support all accessdb data types yet, and is not guaranteed to work at all. Feel free to try it out and to send comments to the author, but it is not yet recommended to use this module in a production setup.</p> <h2>DATABASE FORMAT</h2>
<p>[XXX: TBD]</p> <h2>METHODS</h2>
<p>new(HASHREF)</p><p>Create this milter using a provided hash reference. This may be a tied hash, such as to an already opened Sendmail-style database.</p>
<p>Currently there is no support for automatically reopening databases, hence this one-shot constructor. (Sendmail does not support automatic reopening either, for that matter.)</p>
<p>ignore_tempfail(FLAG)</p>
<p>If FLAG is 0 (the default), a DNS lookup which fails the underlying DNS query will cause the milter to return a temporary failure result (SMFIS_TEMPFAIL).</p>
<p>If FLAG is 1, a temporary DNS failure will be treated as if the lookup resulted in an empty record set (SMFIS_CONTINUE).</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>set_message(MESSAGE)</p>
<p>Sets the message used when rejecting messages. This string may contain the substring %0, which will be replaced by the matching lookup key (not including type tag).</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 90:</dt> 
<dd>You can't have =items (as at line 102) unless the first thing after the =over is an =item</dd>
</dl>
