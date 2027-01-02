---
title: "Email::Outlook::Message::Attachment(3)"
name: "email-outlook-message-attachment"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-outlook-message-attachment/"
description: "Email::Outlook::Message::Attachment – Handle attachment data in .msg files"
---

<p>Email::Outlook::Message::Attachment – Handle attachment data in .msg files</p> <h2>DESCRIPTION</h2>
<p>This is an internal module of Email::Outlook::Message. It is a subclass of Email::Outlook::Message::Base.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new($pps, </b><b>$verbosity</b><b>)</b></dt> 
<dd>Create a new attachment object, using $pps as data source. Overrides the base method by setting some default values.</dd> 
<dt><b></b><b>to_email_mime()</b><b></b></dt> 
<dd>Convert the attachment to an Email::MIME object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Matijs van Zuijlen, &quot;matijs@matijs.net&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002--2020 by Matijs van Zuijlen</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
