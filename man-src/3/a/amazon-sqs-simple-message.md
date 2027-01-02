---
title: "Amazon::SQS::Simple::Message(3)"
name: "amazon-sqs-simple-message"
section: "3"
letter: "a"
url: "/docs/linux/man/3-amazon-sqs-simple-message/"
description: "Amazon::SQS::Simple::Message – OO API for representing messages from the Amazon Simple Queue Service."
---

<p>Amazon::SQS::Simple::Message – OO API for representing messages from the Amazon Simple Queue Service.</p> <h2>INTRODUCTION</h2>
<p>Don't instantiate this class directly. Objects of this class are returned by various methods in &quot;Amazon::SQS::Simple::Queue&quot;. See Amazon::SQS::Simple::Queue for more details.</p> <h2>METHODS</h2>
<dl> 
<dt><b></b><b>MessageBody()</b><b></b></dt> 
<dd>Get the message body.</dd> 
<dt><b></b><b>MessageId()</b><b></b></dt> 
<dd>Get the message unique identifier</dd> 
<dt><b></b><b>MD5OfBody()</b><b></b></dt> 
<dd>Get the MD5 checksum of the message body</dd> 
<dt><b></b><b>ReceiptHandle()</b><b></b></dt> 
<dd>Get the receipt handle for the message (used as an argument to DeleteMessage)</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2007-2008 Simon Whitaker &lt;swhitaker@cpan.org&gt; Copyright 2013-2017 Mike (no relation) Whitaker &lt;penfold@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
