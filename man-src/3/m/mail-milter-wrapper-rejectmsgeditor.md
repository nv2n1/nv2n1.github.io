---
title: "Mail::Milter::Wrapper::RejectMsgEditor(3)"
name: "mail-milter-wrapper-rejectmsgeditor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-wrapper-rejectmsgeditor/"
description: "Mail::Milter::Wrapper::RejectMsgEditor – milter wrapper to edit rejection messages"
---

<p>Mail::Milter::Wrapper::RejectMsgEditor – milter wrapper to edit rejection messages</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Wrapper::RejectMsgEditor;
    my $milter = ...;
    my $wrapper = new Mail::Milter::Wrapper::RejectMsgEditor($milter, \&amp;sub);
    my $wrapper2 = &amp;RejectMsgEditor($milter, \&amp;sub); # convenience</code></pre><h2>DESCRIPTION</h2>
<p>Mail::Milter::Wrapper::RejectMsgEditor is a convenience milter wrapper which allows editing of the messages returned for all SMFIS_REJECT rejections. The subroutine provided should edit $_ and need not return any value.</p>
<p>If the contained milter did not call &quot;$ctx-&quot;<b>setreply()</b>&gt; before returning a rejection code, then a default message will be used.</p>
<p>For example:</p>

<pre>    my $wrapped_milter = &amp;RejectMsgEditor($milter, sub {
        s,$, - Please e-mail postmaster\@foo.com for assistance.,
    });
</pre> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Wrapper</p>
