---
title: "Amazon::SQS::Simple(3)"
name: "amazon-sqs-simple"
section: "3"
letter: "a"
url: "/docs/linux/man/3-amazon-sqs-simple/"
description: "Amazon::SQS::Simple – OO API for accessing the Amazon Simple Queue Service"
---

<p>Amazon::SQS::Simple – OO API for accessing the Amazon Simple Queue Service</p> <h2>SYNOPSIS</h2>
<pre><code>    use Amazon::SQS::Simple;
    my $access_key = 'foo'; # Your AWS Access Key ID
    my $secret_key = 'bar'; # Your AWS Secret Key
    
    # Create an SQS object
    my $sqs = new Amazon::SQS::Simple(AWSAccessKeyId =&gt; $access_key, SecretKey =&gt; $secret_key);
    # Create a new queue
    my $q = $sqs-&gt;CreateQueue('queue_name');
    # Send a message
    my $response = $q-&gt;SendMessage('Hello world!');
        
        # Send multiple messages 
        my @responses = $q-&gt;SendMessageBatch(['Hello world', 'Farewell cruel world']);
        
    # Retrieve a message
    my $msg = $q-&gt;ReceiveMessage();
    print $msg-&gt;MessageBody() # Hello world!
    # Delete the message
    $q-&gt;DeleteMessage($msg-&gt;ReceiptHandle());
        # or
        $q-&gt;DeleteMessage($msg);
        
    # Delete the queue
    $q-&gt;Delete();
    # Purge the queue
    $q-&gt;Purge();</code></pre><h2>INTRODUCTION</h2>
<p>Amazon::SQS::Simple is an OO API for the Amazon Simple Queue Service.</p> <h2>IMPORTANT</h2>
<p>This version of Amazon::SQS::Simple defaults to work against version 2009-02-01 of the SQS API.</p>
<p>Earlier API versions may or may not work.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new($access_key, $secret_key, [%opts])</dt> 
<dd>Constructs a new Amazon::SQS::Simple object <p>$access_key is your Amazon Web Services access key. $secret_key is your Amazon Web Services secret key. If you don't have either of these credentials, visit &lt;http://aws.amazon.com/&gt;.</p> <p>Options for new:</p> </dd>
</dl> <dl> 
<dt>Timeout =&gt; SECONDS</dt> 
<dd>Set the HTTP user agent's timeout (default is 180 seconds)</dd> 
<dt>Version =&gt; VERSION_STRING</dt> 
<dd>Specifies the SQS API version you wish to use. E.g.:  <pre> my $sqs = new Amazon::SQS::Simple($access_key, $secret_key, Version =&gt; '2008-01-01');
    </pre> </dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>GetQueue($queue_endpoint)</dt> 
<dd>Gets the queue with the given endpoint. Returns a &quot;Amazon::SQS::Simple::Queue&quot; object. (See Amazon::SQS::Simple::Queue for details.)</dd> 
<dt>CreateQueue($queue_name, [%opts])</dt> 
<dd>Creates a new queue with the given name. Returns a &quot;Amazon::SQS::Simple::Queue&quot; object. (See Amazon::SQS::Simple::Queue for details.) <p>Options for CreateQueue:</p> </dd>
</dl> <dl> 
<dt>DefaultVisibilityTimeout =&gt; SECONDS</dt> 
<dd>Set the default visibility timeout for this queue</dd>
</dl> 
<dl> 
<dt>ListQueues([%opts])</dt> 
<dd>Gets a list of all your current queues. Returns an array of &quot;Amazon::SQS::Simple::Queue&quot; objects. (See Amazon::SQS::Simple::Queue for details.) <p>Options for ListQueues:</p> </dd>
</dl> <dl> 
<dt>QueueNamePrefix =&gt; STRING</dt> 
<dd>Only those queues whose name begins with the specified string are returned.</dd>
</dl>  <h2>FUNCTIONS</h2>
<p>No functions are exported by default; if you want to use them, export them in your use line:</p>

<pre>    use Amazon::SQS::Simple qw( timestamp );
</pre>
<dl> 
<dt>timestamp($seconds)</dt> 
<dd>Takes a time in seconds since the epoch and returns a formatted timestamp suitable for using in a Timestamp or Expires optional method parameter.</dd>
</dl> <h2>STANDARD OPTIONS</h2>
<p>The following options can be supplied with any of the listed methods.</p>
<dl> 
<dt>AWSAccessKeyId =&gt; STRING</dt> 
<dd>The AWS Access Key Id to use with the method call. If not provided, Amazon::SQS::Simple uses the value passed to the constructor.</dd> 
<dt>SecretKey =&gt; STRING</dt> 
<dd>The Secret Key to use with the method call. If not provided, Amazon::SQS::Simple uses the value passed to the constructor.</dd> 
<dt>Timestamp =&gt; TIMESTAMP</dt> 
<dd>All methods are automatically given a timestamp of the time at which they are called, but you can override this value if you need to. The value for this key should be a timestamp as returned by the <b>Amazon::SQS::Simple::timestamp()</b> function. <p>You generally do not need to supply this option.</p> </dd> 
<dt>Expires =&gt; TIMESTAMP</dt> 
<dd>All methods are automatically given a timestamp of the time at which they are called. You can alternatively set an expiry time by providing an Expires option. The value for this key should be a timestamp as returned by the &quot;Amazon::SQS::Simple::timestamp()&quot; function. <p>You generally do not need to supply this option.</p> </dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Bill Alford wrote the code to support basic functionality of older API versions in release 0.9. James Neal provided the proxy support code in release 2.0 Roland Walker provided support for the newer signature version in release 2.0 Chris Jones provied the batch message code in release 2.0 Rusty Conover provided the V4 signature support in release 2.05</p> <h2>AUTHOR</h2>
<p>Copyright 2007-2008 Simon Whitaker &lt;swhitaker@cpan.org&gt; Copyright 2013-2017 Mike (no relation) Whitaker &lt;penfold@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
