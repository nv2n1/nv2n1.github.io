---
title: "Email::Outlook::Message(3)"
name: "email-outlook-message"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-outlook-message/"
description: "Email::Outlook::Message.pm – Read Outlook .msg files"
---

<p>Email::Outlook::Message.pm – Read Outlook .msg files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::Outlook::Message;
  my $msg = new Email::Outlook::Message $filename, $verbose;
  my $mime = $msg-&gt;to_email_mime;
  $mime-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>Parses .msg message files as produced by Microsoft Outlook.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new($msg, </b><b>$verbose</b><b>)</b></dt> 
<dd>Parse the file pointed at by $msg. Set $verbose to a true value to print information about skipped parts of the .msg file on STDERR.</dd> 
<dt><b>to_email_mime</b></dt> 
<dd>Output result as an Email::MIME object.</dd>
</dl> <h2>BUGS</h2>
<p>Not all data that is in the .msg file is converted. There are some parts whose meaning escapes me, although more documentation on MIME properties is available these days. Other parts do not make sense outside of Outlook and Exchange.</p>
<p>GPG signed mail is not processed correctly. Neither are attachments of type 'appledoublefile'.</p>
<p>It would be nice if we could write .MSG files too, but that will require quite a big rewrite.</p> <h2>AUTHOR</h2>
<p>Matijs van Zuijlen, &quot;matijs@matijs.net&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002--2020 by Matijs van Zuijlen</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
