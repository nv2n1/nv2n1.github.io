---
title: "Mail::Milter::Module::ConnectMatchesHostname(3)"
name: "mail-milter-module-connectmatcheshostname"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-connectmatcheshostname/"
description: "Mail::Milter::Module::ConnectMatchesHostname – milter to accept/reject connecting hosts matching regex(es)"
---

<p>Mail::Milter::Module::ConnectMatchesHostname – milter to accept/reject connecting hosts matching regex(es)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::ConnectMatchesHostname;
    my $milter = new Mail::Milter::Module::ConnectMatchesHostname;
    my $milter2 = &amp;ConnectMatchesHostname; # convenience
    $milter2-&gt;set_message('Connecting hostname %H looks like a dynamic address');</code></pre><h2>DESCRIPTION</h2>
<p>This milter module rejects any connecting host whose hostname contains one of a group of built-in patterns that match the IP address of the connecting host. This is normally used to detect dynamic pool addresses.</p>
<p>Currently the following patterns embedded in the hostname are considered matching, where 10.11.12.13 is the IPv4 address of the connecting host. In the following cases, the string must be preceded by a non-digit character or otherwise must be at the start of the hostname.</p>

<pre>    010.011.012.013. (optionally without internal dots, or with - in place of .)
    013.012.011.010. (optionally with - in place of .)
    10.11.12.13. (optionally without internal dots, or with - in place of .)
    13.12.11.10. (optionally with - in place of .)
    0A0B0C0D (hexadecimal, ignoring case)
</pre>
<p>More specific patterns are anticipated to be added in the future. Because of this, if you use ConnectMatchesHostname, pay attention to this perldoc manual page when updating to a newer version of Mail::Milter.</p>
<p>One final note. ISPs can and do use &quot;dynamic-looking&quot; reverse DNS entries for what they consider to be legitimate server addresses. This is not ideal, and may require embedding this module in a Chain set to &quot;accept_break&quot; with regular expressions; for example:</p>

<pre>    my $milter = new Mail::Milter::Chain(
        &amp;ConnectRegex(
            '\.fooisp\.com$',
        )-&gt;accept_match(1);
        &amp;ConnectMatchesHostname,
    )-&gt;accept_break(1);
</pre> <h2>METHODS</h2>
<p><b>new()</b></p><p>Creates a ConnectMatchesHostname object.</p>
<p>set_message(MESSAGE)</p>
<p>Sets the message used when rejecting connections. This string may contain the substring %H, which will be replaced by the matching hostname, and/or the substring %A, which will be replaced by the matching IP address.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p> <h2>BUGS</h2>
<p>In Sendmail 8.11 and 8.12, a milter rejection at &quot;connect&quot; stage does not allow the reply message to be set -- it simply becomes &quot;not accepting messages&quot;. However, this module still attempts to set the reply code and message in the hope that this will be fixed.</p>
<p>The implementation of this module could be much more efficient.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 98:</dt> 
<dd>You can't have =items (as at line 110) unless the first thing after the =over is an =item</dd>
</dl>
