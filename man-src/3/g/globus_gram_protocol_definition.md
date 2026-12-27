---

title: "globus_gram_protocol_definition(3)"
name: "globus_gram_protocol_definition"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gram_protocol_definition/"
description: "globus_gram_protocol_definition – GRAM Protocol Definition."
---

<p>globus_gram_protocol_definition – GRAM Protocol Definition.</p>

<p>The GRAM Protocol is used to handle communication between the Gatekeeper, Job Manager, and GRAM Clients. The protocol is based on a subset of the HTTP/1.1 protocol, with a small set of message types and responses sent as the body of the HTTP requests and responses. This document describes GRAM Protocol version 2.</p>
 <h3>Framing</h3>
<p>GRAM messages are framed in HTTP/1.1 messages. However, only a small subset of the HTTP specification is used or understood by the GRAM system. All GRAM requests are HTTP POST messages. Only the following HTTP headers are understood:</p>
<ul> <li>Host</li> <li>Content-Type (set to &quot;application/x-globus-gram&quot; in all cases)</li> <li>Content-Length</li> <li>Connection (set to &quot;close&quot; in all HTTP responses)</li>
</ul>
<p>Only the following status codes are supported in response's HTTP Status-Lines:</p>
<ul> <li>200 OK</li> <li>403 Forbidden</li> <li>404 Not Found</li> <li>500 Internal Server Error</li> <li>400 Bad Request</li>
</ul> <h3>Message Format</h3>
<p>All messages use the carriage return (ASCII value 13) followed by line feed (ASCII value 10) sequence to delimit lines. In all cases, a blank line separates the HTTP header from the message body. All <b>application/x-globus-gram</b> message bodies consist of attribute names followed by a colon, a space, and then the value of the attribute. When the value may contain a newline or double-quote character, a special escaping rule is used to encapsulate the complete string. This encapsulation consists of surrounding the string with double-quotes, and escaping all double-quote and backslash characters within the string with a backslash. All other characters are sent without modification. For example, the string</p>

<pre>rsl: &amp;( executable = &quot;/bin/echo&quot; )
 ( arguments = &quot;hello&quot; )
</pre>
<p> <br/> becomes</p>

<pre>rsl: &quot;&amp;( executable = \&quot;bin/echo\&quot; )
  (arguments = \&quot;hello\&quot; )&quot;
</pre>
<p>This is the only form of quoting which <b>application/x-globus-gram</b> messages support. Use of % HEX HEX escapes (such as seen in URL encodings) is not meaningful for this protocol.</p>
 <h3>Message Types</h3> <h3>Ping Request</h3>
<p>A ping request is used to verify that the gatekeeper is configured properly to handle a named service. The ping request consists of the following:</p>

<pre>    POST ping/<i>job-manager-name</i> HTTP/1.1
    Host: <i>host-name</i>
    Content-Type: application/x-globus-gram
    Content-Length: <i>message-size</i>
    protocol-version: <i>version</i></pre>
<p>The values of the message-specific strings are</p>

<dl> 
<dt><b></b><i>job-manager-name</i><b> </b></dt> 
 
 
<dd>The name of the service to have the gatekeeper check. The service name corresponds to one of the gatekeeper's configured grid-services, and is usually of the form &quot;jobmanager-&lt;em&gt;scheduler-type&lt;/em&gt;&quot;.  </dd> 
<dt><b></b><i>host-name</i><b> </b></dt> 
 
 
<dd>The name of the host on which the gatekeeper is running. This exists only for compatibility with the HTTP/1.1 protocol.  </dd> 
<dt><b></b><i>message-size</i><b> </b></dt> 
 
 
<dd>The length of the content of the message, not including the HTTP/1.1 header.  </dd> 
<dt><b></b><i>version</i><b> </b></dt> 
 
 
<dd>The version of the GRAM protocol which is being used. For the protocol defined in this document, the value must be the string &quot;2&quot;.  </dd>
</dl> <h3>Job Request</h3>
<p>A job request is used to scheduler a job remotely using GRAM. The ping request consists of the HTTP framing described above with the request-URI consisting of <i>job-manager-name</i>, where <i>job-manager name</i> is the name of the service to use to schedule the job. The format of a job request message consists of the following:</p>

<pre>    POST <i>job-manager-name</i>[@<i>user-name</i>] HTTP/1.1
    Host: <i>host-name</i>
    Content-Type: application/x-globus-gram
    Content-Length: <i>message-size</i>
    protocol-version: <i>version</i>
    job-state-mask: <i>mask</i>
    callback-url: <i>callback-contact</i>
    rsl: <i>rsl-description</i></pre>
<p>The values of the emphasized text items are as below:</p>

<dl> 
<dt><b></b><i>job-manager-name</i><b> </b></dt> 
 
 
<dd>The name of the service to submit the job request to. The service name corresponds to one of the gatekeeper's configured grid-services, and is usually of the form &quot;jobmanager-&lt;em&gt;scheduler-type&lt;/em&gt;&quot;.  </dd> 
<dt><b></b><i>user-name</i><b> </b></dt> 
 
 
<dd>Starting with GT4.0, a client may request that a certain account by used by the gatekeeper to start the job manager. This is done optionally by appending the @ symbol and the local user name that the job should be run as to the <i>job-manager-name</i>. If the @ and username are not present, then the first grid map entry will be used. If the client credential is not authorized in the grid map to use the specified account, an authorization error will occur in the gatekeeper.  </dd> 
<dt><b></b><i>host-name</i><b> </b></dt> 
 
 
<dd>The name of the host on which the gatekeeper is running. This exists only for compatibility with the HTTP/1.1 protocol.  </dd> 
<dt><b></b><i>message-size</i><b> </b></dt> 
 
 
<dd>The length of the content of the message, not including the HTTP/1.1 header.  </dd> 
<dt><b></b><i>version</i><b> </b></dt> 
 
 
<dd>The version of the GRAM protocol which is being used. For the protocol defined in this document, the value must be the string &quot;2&quot;.  </dd> 
<dt><b></b><i>mask</i><b> </b></dt> 
 
 
<dd>An integer representation of the job state mask. This value is obtained from a bitwise-OR of the job state values which the client wishes to receive job status callbacks about. These meanings of the various job state values are defined in the <b>GRAM Protocol API documentation</b>.  </dd> 
<dt><b></b><i>callback-contact</i><b> </b></dt> 
 
 
<dd>A https URL which defines a GRAM protocol listener which will receive job state updates. The from a bitwise-OR of the job state values which the client wishes to receive job status callbacks about. The job status update messages are defined <b>below</b>.  </dd> 
<dt><b></b><i>rsl-description</i><b> </b></dt> 
 
 
<dd>A quoted string containing the RSL description of the job request.  </dd>
</dl> <h3>Status Request</h3>
<p>A status request is used by a GRAM client to get the current job state of a running job. This type of message can only be sent to a job manager's job-contact (as returned in the reply to a job request message). The format of a job request message consists of the following:</p>

<pre>    POST <i>job-contact</i> HTTP/1.1
    Host: <i>host-name</i>
    Content-Type: application/x-globus-gram
    Content-Length: <i>message-size</i>
    protocol-version: <i>version</i>
    &quot;status&quot;</pre>
<p>The values of the emphasized text items are as below:</p>

<dl> 
<dt><b></b><i>job-contact</i><b> </b></dt> 
 
 
<dd>The job contact string returned in a response to a job request message, or determined by querying the MDS system.  </dd> 
<dt><b></b><i>host-name</i><b> </b></dt> 
 
 
<dd>The name of the host on which the job manager is running. This exists only for compatibility with the HTTP/1.1 protocol.  </dd> 
<dt><b></b><i>message-size</i><b> </b></dt> 
 
 
<dd>The length of the content of the message, not including the HTTP/1.1 header.  </dd> 
<dt><b></b><i>version</i><b> </b></dt> 
 
 
<dd>The version of the GRAM protocol which is being used. For the protocol defined in this document, the value must be the string &quot;2&quot;.  </dd>
</dl> <h3>Callback Register Request</h3>
<p>A callback register request is used by a GRAM client to register a new callback contact to receive GRAM job state updates. This type of message can only be sent to a job manager's job-contact (as returned in the reply to a job request message). The format of a job request message consists of the following:</p>

<pre>    POST <i>job-contact</i> HTTP/1.1
    Host: <i>host-name</i>
    Content-Type: application/x-globus-gram
    Content-Length: <i>message-size</i>
    protocol-version: <i>version</i>
    &quot;register &lt;em&gt;mask&lt;/em&gt; &lt;em&gt;callback-contact&lt;/em&gt;&quot;</pre>
<p>The values of the emphasized text items are as below:</p>

<dl> 
<dt><b></b><i>job-contact</i><b> </b></dt> 
 
 
<dd>The job contact string returned in a response to a job request message, or determined by querying the MDS system.  </dd> 
<dt><b></b><i>host-name</i><b> </b></dt> 
 
 
<dd>The name of the host on which the job manager is running. This exists only for compatibility with the HTTP/1.1 protocol.  </dd> 
<dt><b></b><i>message-size</i><b> </b></dt> 
 
 
<dd>The length of the content of the message, not including the HTTP/1.1 header.  </dd> 
<dt><b></b><i>version</i><b> </b></dt> 
 
 
<dd>The version of the GRAM protocol which is being used. For the protocol defined in this document, the value must be the string &quot;2&quot;.  </dd> 
<dt><b></b><i>mask</i><b> </b></dt> 
 
 
<dd>An integer representation of the job state mask. This value is obtained from a bitwise-OR of the job state values which the client wishes to receive job status callbacks about. These meanings of the various job state values are defined in the <b>GRAM Protocol API documentation</b>.  </dd> 
<dt><b></b><i>callback-contact</i><b> </b></dt> 
 
 
<dd>A https URL which defines a GRAM protocol listener which will receive job state updates. The from a bitwise-OR of the job state values which the client wishes to receive job status callbacks about. The job status update messages are defined <b>below</b>.  </dd>
</dl> <h3>Callback Unregister Request</h3>
<p>A callback unregister request is used by a GRAM client to request that the job manager no longer send job state updates to the specified callback contact. This type of message can only be sent to a job manager's job-contact (as returned in the reply to a job request message). The format of a job request message consists of the following:</p>

<pre>    POST <i>job-contact</i> HTTP/1.1
    Host: <i>host-name</i>
    Content-Type: application/x-globus-gram
    Content-Length: <i>message-size</i>
    protocol-version: <i>version</i>
    &quot;unregister &lt;em&gt;callback-contact&lt;/em&gt;&quot;</pre>
<p>The values of the emphasized text items are as below:</p>

<dl> 
<dt><b></b><i>job-contact</i><b> </b></dt> 
 
 
<dd>The job contact string returned in a response to a job request message, or determined by querying the MDS system.  </dd> 
<dt><b></b><i>host-name</i><b> </b></dt> 
 
 
<dd>The name of the host on which the job manager is running. This exists only for compatibility with the HTTP/1.1 protocol.  </dd> 
<dt><b></b><i>message-size</i><b> </b></dt> 
 
 
<dd>The length of the content of the message, not including the HTTP/1.1 header.  </dd> 
<dt><b></b><i>version</i><b> </b></dt> 
 
 
<dd>The version of the GRAM protocol which is being used. For the protocol defined in this document, the value must be the string &quot;2&quot;.  </dd> 
<dt><b></b><i>callback-contact</i><b> </b></dt> 
 
 
<dd>A https URL which defines a GRAM protocol listener which should no longer receive job state updates. The from a bitwise-OR of the job state values which the client wishes to receive job status callbacks about. The job status update messages are defined <b>below</b>.  </dd>
</dl> <h3>Job Cancel Request</h3>
<p>A job cancel request is used by a GRAM client to request that the job manager terminate a job. This type of message can only be sent to a job manager's job-contact (as returned in the reply to a job request message). The format of a job request message consists of the following:</p>

<pre>    POST <i>job-contact</i> HTTP/1.1
    Host: <i>host-name</i>
    Content-Type: application/x-globus-gram
    Content-Length: <i>message-size</i>
    protocol-version: <i>version</i>
    &quot;cancel&quot;</pre>
<p>The values of the emphasized text items are as below:</p>

<dl> 
<dt><b></b><i>job-contact</i><b> </b></dt> 
 
 
<dd>The job contact string returned in a response to a job request message, or determined by querying the MDS system.  </dd> 
<dt><b></b><i>host-name</i><b> </b></dt> 
 
 
<dd>The name of the host on which the job manager is running. This exists only for compatibility with the HTTP/1.1 protocol.  </dd> 
<dt><b></b><i>message-size</i><b> </b></dt> 
 
 
<dd>The length of the content of the message, not including the HTTP/1.1 header.  </dd> 
<dt><b></b><i>version</i><b> </b></dt> 
 
 
<dd>The version of the GRAM protocol which is being used. For the protocol defined in this document, the value must be the string &quot;2&quot;.  </dd>
</dl> <h3>Job Signal Request</h3>
<p>A job signal request is used by a GRAM client to request that the job manager process a signal for a job. The arguments to the various signals are discussed in the <b>globus_gram_protocol_job_signal_t</b> documentation.</p>

<pre>    POST <i>job-contact</i> HTTP/1.1
    Host: <i>host-name</i>
    Content-Type: application/x-globus-gram
    Content-Length: <i>message-size</i>
    protocol-version: <i>version</i>
    &quot;&lt;em&gt;signal&lt;/em&gt;&quot;</pre>
<p>The values of the emphasized text items are as below:</p>

<dl> 
<dt><b></b><i>job-contact</i><b> </b></dt> 
 
 
<dd>The job contact string returned in a response to a job request message, or determined by querying the MDS system.  </dd> 
<dt><b></b><i>host-name</i><b> </b></dt> 
 
 
<dd>The name of the host on which the job manager is running. This exists only for compatibility with the HTTP/1.1 protocol.  </dd> 
<dt><b></b><i>message-size</i><b> </b></dt> 
 
 
<dd>The length of the content of the message, not including the HTTP/1.1 header.  </dd> 
<dt><b></b><i>version</i><b> </b></dt> 
 
 
<dd>The version of the GRAM protocol which is being used. For the protocol defined in this document, the value must be the string &quot;2&quot;.  </dd> 
<dt><b></b><i>signal</i><b> </b></dt> 
 
 
<dd>A quoted string containing the signal number and it's parameters.  </dd>
</dl> <h3>Job State Updates</h3>
<p>A job status update message is sent by the job manager to all registered callback contacts when the job's status changes. The format of the job status update messages is as follows:</p>

<pre>    POST <i>callback-contact</i> HTTP/1.1
    Host: <i>host-name</i>
    Content-Type: application/x-globus-gram
    Content-Length: <i>message-size</i>
    protocol-version: <i>version</i>
    job-manager-url: <i>job-contact</i>
    status: <i>status-code</i>
    failure-code: <i>failure-code</i></pre>
<p>The values of the emphasized text items are as below:</p>

<dl> 
<dt><b></b><i>callback-contact</i><b> </b></dt> 
 
 
<dd>The callback contact string registered with the job manager either by being passed as the <i>callback-contact</i> in a job request message or in a callback register message.  </dd> 
<dt><b></b><i>host-name</i><b> </b></dt> 
 
 
<dd>The host part of the callback-contact URL. This exists only for compatibility with the HTTP/1.1 protocol.  </dd> 
<dt><b></b><i>message-size</i><b> </b></dt> 
 
 
<dd>The length of the content of the message, not including the HTTP/1.1 header.  </dd> 
<dt><b></b><i>version</i><b> </b></dt> 
 
 
<dd>The version of the GRAM protocol which is being used. For the protocol defined in this document, the value must be the string &quot;2&quot;.  </dd> 
<dt><b></b><i>job-contact</i><b> </b></dt> 
 
 
<dd>The job contact of the job which has changed states.  </dd>
</dl> <h3>Proxy Delegation</h3>
<p>A proxy delegation message is sent by the client to the job manager to initiate a delegation handshake to generate a new proxy credential for the job manager. This credential is used by the job manager or the job when making further secured connections. The format of the delegation message is as follows:</p>

<pre>    POST <i>callback-contact</i> HTTP/1.1
    Host: <i>host-name</i>
    Content-Type: application/x-globus-gram
    Content-Length: <i>message-size</i>
    protocol-version: <i>version</i>
    &quot;renew&quot;</pre>
<p>If a successful (200) reply is sent in response to this message, then the client will proceed with a GSI delegation handshake. The tokens in this handshake will be framed with a 4 byte big-endian token length header. The framed tokens will then be wrapped using the GLOBUS_IO_SECURE_CHANNEL_MODE_SSL_WRAP wrapping mode. The job manager will frame response tokens in the same manner. After the job manager receives its final delegation token, it will respond with another response message that indicates whether the delegation was processed or not. This response message is a standard GRAM response message.</p>
 <h3>Note on Security Attributes</h3>
<p>The following security attributes are needed to communicate with the Gatekeeper:</p>
<ul> <li>Authentication must be done using GSSAPI mutual authentication</li> <li>Messages must be wrapped with support for the delegation message. When using Globus I/O, this is accomplished by using the the GLOBUS_IO_SECURE_CHANNEL_MODE_GSI_WRAP wrapping mode.</li>
</ul> <h3>Changes</h3>
<p>2004-08-11 Added information about gridmap choosing</p>
