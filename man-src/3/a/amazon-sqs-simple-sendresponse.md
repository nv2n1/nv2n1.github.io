---
title: "Amazon::SQS::Simple::SendResponse(3)"
name: "amazon-sqs-simple-sendresponse"
section: "3"
letter: "a"
url: "/docs/linux/man/3-amazon-sqs-simple-sendresponse/"
description: "Amazon::SQS::Simple::SendResponse – OO API for representing responses to messages sent to the Amazon Simple Queue Service."
---

<p>Amazon::SQS::Simple::SendResponse – OO API for representing responses to messages sent to the Amazon Simple Queue Service.</p> <h2>INTRODUCTION</h2>
<p>Don't instantiate this class directly. Objects of this class are returned by SendMessage in &quot;Amazon::SQS::Simple::Queue&quot;. See Amazon::SQS::Simple::Queue for more details.</p> <h2>METHODS</h2>
<dl> 
<dt><b></b><b>MessageId()</b><b></b></dt> 
<dd>Get the message unique identifier</dd> 
<dt><b></b><b>MD5OfMessageBody()</b><b></b></dt> 
<dd>Get the MD5 checksum of the message body you sent</dd> 
<dt><b></b><b>VerifyReceipt()</b><b></b></dt> 
<dd>Perform verification of message receipt. Compares the MD5 checksum returned by the response object with the expected checksum. Returns 1 if receipt is verified, undef otherwise.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2007-2008 Simon Whitaker &lt;swhitaker@cpan.org&gt; Copyright 2013-2017 Mike (no relation) Whitaker &lt;penfold@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
