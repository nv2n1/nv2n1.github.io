---
title: "Perlbal::Manual::Debugging(3)"
name: "perlbal-manual-debugging"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-debugging/"
description: "Perlbal::Manual::Debugging – Debugging Perlbal"
---

<p>Perlbal::Manual::Debugging – Debugging Perlbal</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>Perlbal has two ways of debugging.</p>
<p>One of them is through a management console; the other is through debugging messages.</p> <h3>Debugging in a console</h3>
<p>You'll need to set up a management service and use it to dump all the information you require.</p>
<p>The comprehensive documentation on this process can be found at Perlbal::Manual::Management.</p> <h3>Debugging messages</h3>
<p>You can control the ammount of debugging messages Perlbal dumps by setting the environment variable &quot;PERLBAL_DEBUG&quot; to a value between 0 and 4:</p>

<pre>    PERLBAL_DEBUG = 0 # no debug
    PERLBAL_DEBUG = 4 # debug everything
</pre>
<p><i>Debug level 1</i></p>
<p>You can activate basic debug by setting &quot;PERLBAL_DEBUG&quot; to 1:</p>

<pre>    PERLBAL_DEBUG = 1
</pre>
<p>The following debugging messages are turned on:</p>
<ul> <li>When a connection to a backend is closed, Perlbal::BackendHTTP prints &quot;Backend $self is done; closing...&quot;</li> <li>When a connection to a backend is killed, Perlbal::ClientProxy prints &quot;Client ($self) closing backend ($backend)&quot;</li> <li>When an HTTP request fails to be parsed, Perlbal::HTTPHeaders prints &quot;HTTP parse failure: $reason&quot;</li> <li>When the connection is promoted to SSL, Perlbal::TCPListener prints &quot; .. socket upgraded to SSL!&quot;</li>
</ul>
<p><i>Debug level 2</i></p>
<p>By setting the debug level to 2 you'll get all the messages from level 1.</p>

<pre>    PERLBAL_DEBUG = 2
</pre>
<p>You will also get a few others:</p>
<ul> <li>When a connection to a backend is opened and ready to be written to, Perlbal::BackendHTTP prints &quot;Backend $self is writeable!&quot;</li> <li>When a response is about to be handled, Perlbal::BackendHTTP prints &quot;BackendHTTP: handle_response&quot;</li> <li>When a backend is ready to be read from, Perlbal::BackendHTTP prints &quot;Backend $self is readable!&quot;</li> <li>When there's an error with the connection to the backend, Perlbal::BackendHTTP prints &quot;BACKEND event_err&quot;</li> <li>Whenever we're determining if we should be sending keep-alive header information back to the client, Perlbal::ClientHTTPBase prints ClientHTTPBase::setup_keepalive($self)</li> <li>Whenever the client is ready for more of its file, Perlbal::ClientHTTPBase prints &quot;REPROXY SSL done&quot;</li> <li>Right after we've read a chunk of a file and when a reproxy request is about to be sent, Perlbal::ClientHTTPBase prints &quot;REPROXY Sent: $sent&quot;</li> <li>When we've written all data in the queue (and are about to stop waiting for write notifications), Perlbal::ClientHTTPBase prints &quot;All writing done to $self&quot;</li> <li>Whenever a client proxy is about to be closed, Perlbal::ClientProxy prints &quot;Perlbal::ClientProxy closed&quot;, followed by a possible &quot;again&quot; and a possible &quot;saying $reason&quot;</li> <li>When a client has disconnected, Perlbal::ClientProxy prints &quot;ClientProxy::client_disconnected&quot;</li> <li>When a backend requests a client of a high priority request and the client is available, &quot;Service&quot; in Perlbal prints &quot;Got from fast queue, in front of $backlog others&quot;</li> <li>When a backend requests a client of a normal priority request and the client is available, &quot;Service&quot; in Perlbal prints &quot;Backend requesting client, got PRIORITY = $cp-&quot;{fd}.&gt;</li> <li>When a backend requests a client of a low priority request and the client is available, &quot;Service&quot; in Perlbal prints &quot;Backend requesting client, got low priority = $cp-&quot;{fd}.&gt;</li> <li>When header are being read, Perlbal::Socket prints &quot;Perlbal::Socket::read_headers($self) is_res=$is_res&quot;</li>
</ul>
<p><i>Debug level 3</i></p>

<pre>    PERLBAL_DEBUG = 3
</pre>
<p>By setting the debug level to 3 you'll get all the messages from level 1 and 2 plus the following:</p>
<ul> <li>Right before response headers are written to the client, Perlbal::BackendHTTP prints &quot; writing response headers to client&quot;</li> <li>As we're writing to the client, Perlbal::BackendHTTP prints &quot; content_length=VALUE&quot; and &quot; remain=VALUE&quot;, where the values are &quot;undef&quot; if they are not defined</li> <li>If we're done writing to the client, Perlbal::BackendHTTP prints &quot; done. detaching.&quot;</li> <li>Whenever we're determining if we should be sending keep-alive header information back to the client, Perlbal::ClientHTTPBase prints &quot; service's persist_client = $persist_client&quot;</li> <li>While determining if we should be sending keep-alive header information back to the client, if we were sent &quot;content-length&quot; or it's a head request, as we're doing a keep alive Perlbal::ClientHTTPBase prints &quot; doing keep-alive to client&quot;</li> <li>If we're not sending keep-alive header information back ot the client, Perlbal::ClientHTTPBase prints &quot; doing connection: close&quot;</li> <li>Right after we've finished sending all of the results to the user, Perlbal::ClientProxy prints &quot;ClientProxy::backend_finished&quot;</li> <li>When we've sent a response to a user fully and we need to reset state, Perlbal::ClientProxy prints &quot;ClientProxy::http_response_sent -- resetting state&quot;</li> <li>When we're writing a response to a client, Perlbal::ClientProxy prints &quot;ClientProxy::event_write&quot;</li> <li>After writing a response to a client, if it is still connected and we're triggering trigger our backend to keep reading, Perlbal::ClientProxy prints &quot; unstalling backend&quot;</li> <li>When reading a request, Perlbal::ClientProxy prints &quot;ClientProxy::event_read&quot;</li> <li>When reading a request and just before we read the headers, Perlbal::ClientProxy prints &quot; no headers. reading.&quot;</li> <li>When reading a request, if we're not buffering to disk or we're no longer reading, as we disable reads, Perlbal::ClientProxy prints &quot; disabling reads.&quot;</li> <li>As we're reading, Perlbal::ClientProxy prints &quot; reading $read_size bytes (VALUE bytes remain)&quot;, where &quot;VALUE bytes remain&quot; can be &lt;undef&gt;</li> <li>After each read, Perlbal::ClientProxy prints &quot; read $len bytes&quot;</li> <li>After we finished reading the request, Perlbal::ClientProxy prints &quot; done_reading = $done_reading, backend = BACKEND&quot;, where &quot;BACKEND&quot; can be &quot;undef&quot;</li> <li>When we send the headers to the backend and it responds before we're done reading from the client, further reads from the client are discarded; in this situation Perlbal::ClientProxy prints &quot; already responded.&quot;. If the client continues to send data, Perlbal::ClientProxy prints &quot; already responded [2].&quot; and then gives up on reading</li> <li>After reading, and having a backend available where we can write to, just before we do, Perlbal::ClientProxy prints &quot; got a backend. sending write to it.&quot;</li> <li>After reading, if there's no backend available, Perlbal::ClientProxy prints &quot; no backend. read_ahead = $self-&quot;{read_ahead}.&gt;</li> <li>If we know we've already started spooling a file to disk and we're about to continue doing so, Perlbal::ClientProxy prints &quot; bureason = $self-&quot;{bureason}&gt;</li> <li>If a backend wasn't available and we're about to request one, Perlbal::ClientProxy prints &quot; finally requesting a backend&quot;</li> <li>When we're trying to read headers and the client has disconnected, Perlbal::Socket prints &quot; client disconnected&quot;</li> <li>If we need to remove a trailing &quot;\r\n&quot; from the headers, Perlbal::Socket prints &quot; throwing away leading \r\n&quot;</li> <li>If we've read a packet with headers and by the end of it we can't find the end of them, Perlbal::Socket prints &quot; can't find end of headers&quot;</li> <li>Once we've read some headers, Perlbal::Socket prints &quot; pre-parsed headers: [$hstr]&quot;</li> <li>After reading headers, if there's additional content that we've read, we push it back; when we do so, Perlbal::Socket prints &quot; pushing back $len bytes after header&quot;</li> <li>If we got bogus headers, and right before we close the connection due to a parsing failure, Perlbal::Socket prints &quot; bogus headers&quot;</li> <li>If we got valid headers, Perlbal::Socket prints &quot; got valid headers&quot;</li> <li>If we're reading buffered data from a client, Perlbal::Socket prints &quot;draining readbuf from $self to $dest: [$$bref]&quot;</li>
</ul>
<p><i>Debug level 4</i></p>
<p>By setting the debug level to 4 you get all the messages from levels 1 to 3.</p>
<p>Plus, &quot;write&quot; is redefined so that whenever &quot;write&quot; is called it first prints &quot;write($self, &lt;$clen&gt;&quot;$content&quot;) from ($pkg, $filename, $line)&quot;.</p>

<pre>    PERLBAL_DEBUG = 4
</pre> <h3>SEE ALSO</h3>
<p>Perlbal::Manual::Configuration, Perlbal::Manual::Management.</p>
