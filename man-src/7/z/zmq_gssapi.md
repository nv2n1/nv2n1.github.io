---
title: "zmq_gssapi(7)"
name: "zmq_gssapi"
section: "7"
letter: "z"
url: "/docs/linux/man/7-zmq_gssapi/"
description: "zmq_gssapi – secure authentication and confidentiality"
---

<p>zmq_gssapi – secure authentication and confidentiality</p> <h2>SYNOPSIS</h2>
<p>The GSSAPI mechanism defines a mechanism for secure authentication and confidentiality for communications between a client and a server using the Generic Security Service Application Program Interface (GSSAPI). The GSSAPI mechanism can be used on both public and private networks. GSSAPI itself is defined in IETF RFC-2743: http://tools.ietf.org/html/rfc2743. The ZeroMQ GSSAPI mechanism is defined by this document: http://rfc.zeromq.org/spec:38.</p><h2>CLIENT AND SERVER ROLES</h2>
<p>A socket using GSSAPI can be either client or server, but not both.</p>
<p>To become a GSSAPI server, the application sets the ZMQ_GSSAPI_SERVER option on the socket.</p>
<p>To become a GSSAPI client, the application sets the ZMQ_GSSAPI_SERVICE_PRINCIPAL option to the name of the principal on the server to which it intends to connect.</p>
<p>On client or server, the application may additionally set the ZMQ_GSSAPI_PRINCIPAL option to provide the socket with the name of the principal for whom GSSAPI credentials should be acquired. If this option is not set, default credentials are used.</p> <h2>OPTIONAL ENCRYPTION</h2>
<p>By default, the GSSAPI mechanism will encrypt all communications between client and server. If encryption is not desired (e.g. on private networks), the client and server applications can disable it by setting the ZMQ_GSSAPI_PLAINTEXT option. Both the client and server must set this option to the same value.</p> <h2>PRINCIPAL NAMES</h2>
<p>Principal names specified with the ZMQ_GSSAPI_SERVICE_PRINCIPAL or ZMQ_GSSAPI_PRINCIPAL options are interpreted as &quot;host based&quot; name types by default. The ZMQ_GSSAPI_PRINCIPAL_NAMETYPE and ZMQ_GSSAPI_SERVICE_PRINCIPAL_NAMETYPE options may be used to change the name type to one of:</p>
<p><b>ZMQ_GSSAPI_NT_HOSTBASED</b></p>
<p>The name should be of the form &quot;service&quot; or &quot;service@hostname&quot;, which will parse into a principal of &quot;service/hostname&quot; in the local realm. This is the default name type.</p>
<p><b>ZMQ_GSSAPI_NT_USER_NAME</b></p>
<p>The name should be a local username, which will parse into a single-component principal in the local realm.</p>
<p><b>ZMQ_GSSAPI_NT_KRB5_PRINCIPAL</b></p>
<p>The name is a principal name string. This name type only works with the krb5 GSSAPI mechanism.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3) <b><a href="/docs/linux/man/7-zmq_null/">zmq_null</a></b>(7) <b><a href="/docs/linux/man/7-zmq_curve/">zmq_curve</a></b>(7) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
