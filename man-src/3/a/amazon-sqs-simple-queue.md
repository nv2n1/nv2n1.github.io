---
title: "Amazon::SQS::Simple::Queue(3)"
name: "amazon-sqs-simple-queue"
section: "3"
letter: "a"
url: "/docs/linux/man/3-amazon-sqs-simple-queue/"
description: "Amazon::SQS::Simple::Queue – OO API for representing queues from the Amazon Simple Queue Service."
---

<p>Amazon::SQS::Simple::Queue – OO API for representing queues from the Amazon Simple Queue Service.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Amazon::SQS::Simple;
    my $access_key = 'foo'; # Your AWS Access Key ID
    my $secret_key = 'bar'; # Your AWS Secret Key
    my $sqs = new Amazon::SQS::Simple($access_key, $secret_key);
    my $q = $sqs-&gt;CreateQueue('queue_name');
    # Single messages
    
    my $response = $q-&gt;SendMessage('Hello world!');
    my $msg = $q-&gt;ReceiveMessage;
    print $msg-&gt;MessageBody; # Hello world!    
    $q-&gt;DeleteMessage($msg);
    # or, for backward compatibility
    $q-&gt;DeleteMessage($msg-&gt;ReceiptHandle);
    
    # Batch messaging of up to 10 messages per operation
    
    my @responses = $q-&gt;SendMessageBatch( [ 'Hello world!', 'Hello again!' ] );    
    # or with defined message IDs
    $q-&gt;SendMessageBatch( { msg1 =&gt; 'Hello world!', msg2 =&gt; 'Hello again!' } );
    my @messages = $q-&gt;ReceiveMessageBatch; 
    $q-&gt;DeleteMessageBatch( \@messages );</code></pre><h2>INTRODUCTION</h2>
<p>Don't instantiate this class directly. Objects of this class are returned by various methods in &quot;Amazon::SQS::Simple&quot;. See Amazon::SQS::Simple for more details.</p> <h2>METHODS</h2>
<dl> 
<dt><b></b><b>Endpoint()</b><b></b></dt> 
<dd>Get the endpoint for the queue.</dd> 
<dt><b>Delete([%opts])</b></dt> 
<dd>Deletes the queue. Any messages contained in the queue will be lost.</dd> 
<dt><b>Purge</b></dt> 
<dd>Purges the queue.</dd> 
<dt><b>SendMessage($message, [%opts])</b></dt> 
<dd>Sends the message. The message can be up to 8KB in size and should be plain text.</dd> 
<dt><b>SendMessageBatch($messages, [%opts])</b></dt> 
<dd>Sends a batch of up to 10 messages, passed as an array-ref. Message IDs (of the style 'msg_1', 'msg_2', etc) are auto-generated for each message. Alternatively, if you need to specify the format of the message ID then you can pass a hash-ref {$id1 =&gt; $message1, etc}</dd> 
<dt><b>ReceiveMessage([%opts])</b></dt> 
<dd>Get the next message from the queue. <p>Returns one or more &quot;Amazon::SQS::Simple::Message&quot; objects (depending on whether called in list or scalar context), or undef if no messages are retrieved.</p> <p>NOTE: This behaviour has changed slightly since v1.06. It now always returns the first message in scalar context, irrespective of how many there are.</p> <p>See Amazon::SQS::Simple::Message for more details.</p> <p>Options for ReceiveMessage:</p> </dd>
</dl> <ul> <li>MaxNumberOfMessages =&gt; INTEGER <p>Maximum number of messages to return (integer from 1 to 20). SQS never returns more messages than this value but might return fewer. Not necessarily all the messages in the queue are returned. Defaults to 1.</p> </li> <li>WaitTimeSeconds =&gt; INTEGER <p>Long poll support (integer from 0 to 20). The duration (in seconds) that the <i>ReceiveMessage</i> action call will wait until a message is in the queue to include in the response, as opposed to returning an empty response if a message is not yet available.</p> <p>If you do not specify <i>WaitTimeSeconds</i> in the request, the queue attribute <i>ReceiveMessageWaitTimeSeconds</i> is used to determine how long to wait.</p> </li> <li>VisibilityTimeout =&gt; INTEGER <p>The duration in seconds (integer from 0 to 43200) that the received messages are hidden from subsequent retrieve requests after being retrieved by a <i>ReceiveMessage</i> request.</p> <p>If you do not specify <i>VisibilityTimeout</i> in the request, the queue attribute <i>VisibilityTimeout</i> is used to determine how long to wait.</p> </li>
</ul> 
<dl> 
<dt><b>ReceiveMessageBatch([%opts])</b></dt> 
<dd>As ReceiveMessage(MaxNumberOfMessages =&gt; 10)</dd> 
<dt><b>DeleteMessage($message, [%opts])</b></dt> 
<dd>Pass this method either a message object or receipt handle to delete that message from the queue. For backward compatibility, can pass the message ReceiptHandle rather than the message.</dd> 
<dt><b>DeleteMessageBatch($messages, [%opts])</b></dt> 
<dd>Pass this method an array-ref containing up to 10 message objects to delete all of those messages from the queue</dd> 
<dt><b>ChangeMessageVisibility($receipt_handle, </b><b>$timeout</b><b>, [%opts])</b></dt> 
<dd>NOT SUPPORTED IN APIs EARLIER THAN 2009-01-01 <p>Changes the visibility of the message with the specified receipt handle to $timeout seconds. $timeout must be in the range 0..43200.</p> </dd> 
<dt><b>AddPermission($label, </b><b>$account_actions</b><b>, [%opts])</b></dt> 
<dd>NOT SUPPORTED IN APIs EARLIER THAN 2009-01-01 <p>Sets a permissions policy with the specified label. $account_actions is a reference to a hash mapping 12-digit AWS account numbers to the action(s) you want to permit for those account IDs. The hash value for each key can be a string (e.g. &quot;ReceiveMessage&quot;) or a reference to an array of strings (e.g. [&quot;ReceiveMessage&quot;, &quot;DeleteMessage&quot;])</p> </dd> 
<dt><b>RemovePermission($label, [%opts])</b></dt> 
<dd>NOT SUPPORTED IN APIs EARLIER THAN 2009-01-01 <p>Removes the permissions policy with the specified label.</p> </dd> 
<dt><b>GetAttributes([%opts])</b></dt> 
<dd>Get the attributes for the queue. Returns a reference to a hash mapping attribute names to their values. Currently the following attribute names are returned:</dd>
</dl> <ul> <li>VisibilityTimeout</li> <li>ApproximateNumberOfMessages</li>
</ul> 
<dl> 
<dt><b>SetAttribute($attribute_name, </b><b>$attribute_value</b><b>, [%opts])</b></dt> 
<dd>Sets the value for a queue attribute. Currently the only valid attribute name is &quot;VisibilityTimeout&quot;.</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Chris Jones provied the batch message code in release 2.0</p> <h2>AUTHOR</h2>
<p>Copyright 2007-2008 Simon Whitaker &lt;swhitaker@cpan.org&gt; Copyright 2013-2017 Mike (no relation) Whitaker &lt;penfold@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
