---
title: "MR::IProto(3)"
name: "mr-iproto"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mr-iproto/"
description: "MR::IProto – iproto network protocol client"
---

<p>MR::IProto – iproto network protocol client</p> <h2>SYNOPSIS</h2>
<p>IProto client can be created with full control of its behaviour:</p><pre><code>    my $client = MR::IProto-&gt;new(
        cluster =&gt; MR::IProto::Cluster-&gt;new(
            servers =&gt; [
                MR::IProto::Cluster::Server-&gt;new(
                    host =&gt; 'xxx.xxx.xxx.xxx',
                    port =&gt; xxxx,
                ),
                ...
            ],
        ),
    );</code></pre><p>Or without it:</p><pre><code>    my $client = MR::IProto-&gt;new(
        servers =&gt; 'xxx.xxx.xxx.xxx:xxxx,xxx.xxx.xxx.xxx:xxxx',
    );</code></pre><p>Messages can be prepared and processed using objects (requires some more CPU):</p><pre><code>    my $request = MyProject::Message::MyOperation::Request-&gt;new(
        arg1 =&gt; 1,
        arg2 =&gt; 2,
    );
    my $response = $client-&gt;send($request);
    # $response isa My::Project::Message::MyOperation::Response.
    # Of course, both message classes (request and reply) must
    # be implemented by user.</code></pre><p>Or without them:</p><pre><code>    my $response = $client-&gt;send({
        msg    =&gt; x,
        data   =&gt; [...],
        pack   =&gt; 'xxx',
        unpack =&gt; sub {
            my ($data) = @_;
            return (...);
        },
    });</code></pre><p>Messages can be sent synchronously:</p><pre><code>    my $response = $client-&gt;send($response);
    # exception is raised if error is occurred
    # besides $@ you can check $! to identify reason of error</code></pre><p>Or asynchronously:</p><pre><code>    use AnyEvent;
    my $callback = sub {
        my ($reply, $error) = @_;
        # on error $error is defined and $! can be set
        return;
    };
    $client-&gt;send($request, $callback);
    # callback is called when reply is received or error is occurred</code></pre><p>It is recommended to disconnect all connections in child after fork() to prevent possible conflicts:</p><pre><code>    my $pid = fork();
    if ($pid == 0) {
        MR::IProto-&gt;disconnect_all();
    }</code></pre><h2>DESCRIPTION</h2>
<p>This client is used to communicate with cluster of balanced servers using iproto network protocol.</p>
<p>To use it nicely you should to implement two subclasses of MR::IProto::Message for each message type, one for request message and another for reply. This classes must be named as &quot;prefix::*::suffix&quot;, where <i>prefix</i> must be passed to constructor of MR::IProto as value of &quot;prefix&quot; attribute and <i>suffix</i> is either &quot;Request&quot; or &quot;Response&quot;. This classes must be loaded before first message through client object will be sent.</p>
<p>To send messages asynchronously you should to implement event loop by self. AnyEvent is recommended.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>prefix</dt> 
<dd>Prefix of the class name in which hierarchy subclasses of MR::IProto::Message are located. Used to find reply message classes.</dd> 
<dt>cluster</dt> 
<dd>Instance of MR::IProto::Cluster. Contains all servers between which requests can be balanced. Also can be specified in <i>servers</i> parameter of constructor as a list of &quot;host:port&quot; pairs separated by comma.</dd> 
<dt>max_parallel</dt> 
<dd>Max amount of simultaneous request to all servers.</dd> 
<dt>max_request_retries</dt> 
<dd>Max amount of request retries which must be sent to different servers before error is returned.</dd> 
<dt>retry_delay</dt> 
<dd>Delay between request retries.</dd>
</dl> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>new( [ %args | \%args ] )</dt> 
<dd>Constructor. See &quot;ATTRIBUTES&quot; and &quot;BUILDARGS&quot; for more information about allowed arguments.</dd> 
<dt>send( [ $message | \%args ], $callback? )</dt> 
<dd>Send $message to server and receive reply. <p>If $callback is passed then request is done asynchronously and reply is passed to callback as first argument. Method <b>must</b> be called in void context to prevent possible errors. Only client errors can be raised in async mode. All communication errors are passed to callback as second argument. Additional information can be extracted from $! variable.</p> <p>In sync mode (when $callback argument is skipped) all errors are raised and $! is also set. Response is returned from method, so method <b>must</b> be called in scalar context.</p> <p>Request $message can be instance of MR::IProto::Message subclass. In this case reply will be also subclass of MR::IProto::Message. Or it can be passed as &quot;\%args&quot; hash reference with keys described in &quot;_send&quot;.</p> </dd> 
<dt>send_bulk( \@messages, $callback? )</dt> 
<dd>Send all of messages in &quot;\@messages&quot; and return result (sync-mode) or call callback (async-mode) after all replies was received. Result is returned as array reference, which values can be instances of MR::IProto::Response or MR::IProto::Error if request was passed as object, or hash with keys &quot;data&quot; and &quot;error&quot; if message was passed as &quot;\%args&quot;. Replies in result can be returned in order different then order of requests. <p>See &quot;_send&quot; for more information about message data. Either $message or &quot;\%args&quot; allowed as content of &quot;\@messages&quot;.</p> </dd> 
<dt>disconnect_all</dt> 
<dd>Class method used to disconnect all iproto-connections. Very useful in case of <b>fork()</b>.</dd>
</dl> <h2>PROTECTED METHODS</h2>
<dl> 
<dt>BUILDARGS( [ %args | \%args ] )</dt> 
<dd>For compatibility with previous version of client and simplicity some additional arguments to constructor is allowed:</dd>
</dl> <dl> 
<dt>servers</dt> 
<dd>&quot;host:port&quot; pairs separated by comma used to create MR::IProto::Cluster::Server objects.</dd> 
<dt>timeout, tcp_nodelay, tcp_keepalive, dump_no_ints</dt> 
<dd>Are passed directly to constructor of MR::IProto::Cluster::Server.</dd> 
<dt>balance</dt> 
<dd>Is passed directly to constructor of MR::IProto::Cluster.</dd>
</dl> <p>See &quot;BUILDARGS&quot; in Mouse::Manual::Construction for more information.</p> <dl> 
<dt>_send( [ $message | \%args ], $callback? )</dt> 
<dd>Pure asyncronious internal implementation of send. <p>$message is an instance of MR::IProto::Message. If &quot;\%args&quot; hash reference is passed instead of $message then it can contain following keys:</p> </dd>
</dl> <dl> 
<dt>msg</dt> 
<dd>Message code.</dd> 
<dt>key</dt> 
<dd>Depending on this value balancing between servers is implemented.</dd> 
<dt>data</dt> 
<dd>Message data. Already packed or unpacked. Unpacked data must be passed as array reference and additional parameter <i>pack</i> must be passed.</dd> 
<dt>pack</dt> 
<dd>First argument of pack function.</dd> 
<dt>unpack</dt> 
<dd>Code reference which is used to unpack reply.</dd> 
<dt>no_reply</dt> 
<dd>Message have no reply.</dd> 
<dt>retry</dt> 
<dd>Is retry is allowed. Values of attributes &quot;max_request_retries&quot; and &quot;retry_delay&quot; is used if retry is allowed.</dd> 
<dt>is_retry</dt> 
<dd>Callback used to determine if server asks for retry. Unpacked data is passed to it as a first argument.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>MR::IProto::Cluster, MR::IProto::Cluster::Server, MR::IProto::Message.</p>
