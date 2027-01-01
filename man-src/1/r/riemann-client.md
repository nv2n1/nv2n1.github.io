---

title: "riemann-client(1)"
name: "riemann-client"
section: "1"
letter: "r"
url: "/docs/linux/man/1-riemann-client/"
description: "riemann-client – Riemann communication tool"
---

<p><b>riemann-client</b> - Riemann communication tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>riemann-client query [OPTIONS...] QUERY [HOST] [PORT]
riemann-client send [OPTIONS...] [HOST] [PORT]
riemann-client --help|-?
riemann-client --version</code></pre><h2>DESCRIPTION</h2>
<p><b>riemann-client</b> is a very simple tool to facilitate communication with a Riemann event stream processing server. It can be used both for sending events to one, and to query it too.</p>
 <h2>OPTIONS</h2>
<p>In both <b>query</b> and <b>send</b> mode, <i>HOST</i> and <i>PORT</i> default to <i>localhost</i> and <i>5555</i>, respectively.</p>
 <h3>Query mode</h3>
<p>In query mode, <b>riemann-client</b> takes one mandatory argument: the query itself. It must be a single argument, which will be sent to Riemann as-is, and the response dumped to the standard output, or, in case of an error, the error message will be written to the standard error.</p>

<p>See the Riemann documentation <i>http://riemann.io/concepts.html</i> for more information about the query syntax.</p>

<p>Apart from the mandatory argument, the <b>riemann-client</b> accepts the following options in query mode:</p>

<dl> 
<dt><b>-j</b>, <b>--json</b></dt> 
<dd>Print the result in JSON format, instead of the default, human-readable one.  </dd> 
<dt><b>-T</b>, <b>--tcp</b></dt> 
<dd>Send the event via TCP (the default).  </dd> 
<dt><b>-G</b>, <b>--tls</b></dt> 
<dd>Send the event via TLS.  </dd> 
<dt><b>-o</b>, <b>--option</b> <i>option</i>=<i>value</i></dt> 
<dd>Set one client option to the given value. <p>Available client options are:</p>  </dd>
</dl> <dl> 
<dt><b>cafile</b></dt> 
<dd>Path to the file containing trusted certificate authority certificates. Only used for TLS connections.  </dd> 
<dt><b>certfile</b></dt> 
<dd>Path to the file containing the public client certificate. Only used for TLS connections.  </dd> 
<dt><b>keyfile</b></dt> 
<dd>Path to the file containing the private client key. Only used for TLS connections.  </dd> 
<dt><b>priorities</b></dt> 
<dd>Priorities for the cipher suites to be used for the session.</dd>
</dl>  <h3>Submit mode</h3>
<p>In submit mode, <b>riemann-client</b> accepts the following options:</p>

<dl> 
<dt><b>-s</b>, <b>--state</b> <i>STATE</i></dt> 
<dd>The state the event should describe, free-form text, optional.  </dd> 
<dt><b>-S</b>, <b>--service</b> <i>SERVICE</i></dt> 
<dd>The service the event is coming from.  </dd> 
<dt><b>-h</b>, <b>--host</b> <i>HOST</i></dt> 
<dd>The host the event originates from. Not to be confused with the optional <i>HOST</i> parameter of <b>riemann-client</b> itself, which sets where to send the events to.  </dd> 
<dt><b>-D</b>, <b>--description</b> <i>DESCRIPTION</i></dt> 
<dd>The description of the event, optional.  </dd> 
<dt><b>-t</b>, <b>--tag</b> <i>TAG</i></dt> 
<dd>This option can be used multiple times to add tags to the event.  </dd> 
<dt><b>-a</b>, <b>--attribute</b> <i>NAME</i>=<i>VALUE</i></dt> 
<dd>This option can be used multiple times to add custom attributes to the event.  </dd> 
<dt><b>-i</b>, <b>--metric-sint64</b> <i>METRIC</i></dt> 
<dd>Sets the metric for the event, using integer precision.  </dd> 
<dt><b>-d</b>, <b>--metric-d</b> <i>METRIC</i></dt> 
<dd>Sets the metric of the event, using double precision.  </dd> 
<dt><b>-f</b>, <b>--metric-f</b> <i>METRIC</i></dt> 
<dd>Sets the metric of the event, using floating point precision.  </dd> 
<dt><b>-L</b>, <b>--ttl</b> <i>TTL</i></dt> 
<dd>An optional time-to-live of the event, in seconds (floating point number).  </dd> 
<dt><b>-T</b>, <b>--tcp</b></dt> 
<dd>Send the event via TCP (the default).  </dd> 
<dt><b>-U</b>, <b>--udp</b></dt> 
<dd>Send the event via UDP.  </dd> 
<dt><b>-G</b>, <b>--tls</b></dt> 
<dd>Send the event via TLS.  </dd> 
<dt><b>-o</b>, <b>--option</b> <i>option</i>=<i>value</i></dt> 
<dd>Set one client option to the given value. <p>Available client options are:</p>  </dd>
</dl> <dl> 
<dt><b>cafile</b></dt> 
<dd>Path to the file containing trusted certificate authority certificates. Only used for TLS connections.  </dd> 
<dt><b>certfile</b></dt> 
<dd>Path to the file containing the public client certificate. Only used for TLS connections.  </dd> 
<dt><b>keyfile</b></dt> 
<dd>Path to the file containing the private client key. Only used for TLS connections.  </dd> 
<dt><b>priorities</b></dt> 
<dd>Priorities for the cipher suites to be used for the session.</dd>
</dl> 
<dl> 
<dt><b>-0</b>, <b>--stdin</b></dt> 
<dd>Continuously read and send metrics and states from standard input. Uses all other fields specified on the command line. For each line on standard input, a new event will be sent to Riemann. If the input is a number, it will be used as a metric. If not, it will be used as the state. If it is a number, followed by a space and some string, then both metric and state will be set for the outgoing event.  </dd>
</dl> <h2>EXAMPLES</h2> <h3>Sending an event</h3>
<pre>$ riemann-client send --state ok \
                      --service &quot;client-test&quot; \
                      --host &quot;my-host&quot; \
                      --description &quot;A message from the Manual&quot; \
                      --tag tag-1 --tag tag-2 \
                      --attribute x-manual=best-friend \
                      --metric-sint64 1 \
                      --ttl 300.5 \
                      --tcp</pre>
 <h3>Sending metrics / state from standard input</h3>
<pre>$ echo &quot;1.5 ok&quot; |  \
  riemann-client send --service &quot;client-test: stdin&quot; \
                      --host &quot;my-host&quot; \
                      --description &quot;A message from STDIN&quot; \
                      --tag stdin \
                      --tcp \
                      --stdin</pre>
 <h3>Querying Riemann</h3>
<pre>$ riemann-client query 'host = &quot;my-host&quot;'</pre>
 <h3>Using TLS</h3>
<pre>$ riemann-client query 'host = &quot;my-host&quot;' \
                       --tls \
                       --option cafile=tests/data/cacert.pem \
                       --option certfile=tests/data/client.crt \
                       --option keyfile=tests/data/client.key \
                       --option priorities=NORMAL \
                       localhost 5554</pre>
 <h2>AUTHOR</h2>
<p>Gergely Nagy <i>algernon@madhouse-project.org</i></p>
