---
title: "CiderWebmail::Mailbox(3)"
name: "ciderwebmail-mailbox"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ciderwebmail-mailbox/"
description: "CiderWebmail::Mailbox"
---

<p>CiderWebmail::Mailbox</p> <h2>SYNOPSIS</h2>
<pre><code>    my $messages = $mailbox-&gt;list_messages_hash({uids =&gt; \@uids});
    my @uids = $mailbox-&gt;uids({filter =&gt; 'foo', sort =&gt; 'date'});</code></pre><h2>DESCRIPTION</h2>
<p>Represents an IMAP folder</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>c</dt> 
 
<dt>mailbox</dt> 

</dl> <h3>list_messages_hash</h3>
<p>Returns a list of messages with from, subject and date. Takes a list of uids or a sort order.</p> <h3>uids({filter =&gt; 'searchme', sort =&gt; 'date'})</h3>
<p>Returns the uids of the messages in this folder. Takes an optional filter and a sort order.</p> <h2>AUTHORS</h2>
<p>Mathias Reitinger &lt;mathias.reitinger@loop0.org&gt; Stefan Seifert &lt;nine@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
