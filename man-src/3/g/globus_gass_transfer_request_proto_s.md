---

title: "globus_gass_transfer_request_proto_s(3)"
name: "globus_gass_transfer_request_proto_s"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gass_transfer_request_proto_s/"
description: "globus_gass_transfer_request_proto_s – Protocol module request handling structure."
---

<p>globus_gass_transfer_request_proto_s – Protocol module request handling structure.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;globus_gass_transfer_proto.h&gt;</code></pre><h3>Data Fields</h3><p>globus_gass_transfer_proto_send_t send_buffer globus_gass_transfer_proto_receive_t recv_buffer globus_gass_transfer_proto_func_t fail globus_gass_transfer_proto_func_t deny globus_gass_transfer_proto_func_t refer globus_gass_transfer_proto_func_t authorize globus_gass_transfer_proto_func_t destroy</p><h2>Detailed Description</h2>
<p>Protocol module request handling structure.</p>
<p>This structure is created by a GASS transfer protocol module to handle a particular request. It is created in response to a <b>listener's accept method</b> or a <b>protocol module's new_request method</b>.</p>

<p>Memory management of this structure is the responsibility of the protocol module. The destroy method will be called when the GASS Transfer library is finished dealing with it.</p>

<p>A protocol module may create a extension to this structure to contain protocol-specific information, as long as the first fields of the structure match this type.</p>

<p><b>See also</b></p>
<p><b>globus_gass_transfer_proto_request_ready()</b></p> <h2>Field Documentation</h2> <h3><b>globus_gass_transfer_proto_func_t</b> globus_gass_transfer_request_proto_s::authorize</h3>
<p>Authorize a request.</p> <h3><b>globus_gass_transfer_proto_func_t</b> globus_gass_transfer_request_proto_s::deny</h3>
<p>Deny a request.</p> <h3><b>globus_gass_transfer_proto_func_t</b> globus_gass_transfer_request_proto_s::destroy</h3>
<p>Destroy a request.</p> <h3><b>globus_gass_transfer_proto_func_t</b> globus_gass_transfer_request_proto_s::fail</h3>
<p>Fail a request.</p>

<p>This function is called when the application calls globus_gass_transfer_fail() on a request.</p> <h3><b>globus_gass_transfer_proto_receive_t</b> globus_gass_transfer_request_proto_s::recv_buffer</h3>
<p>Receive bytes.</p>
<p><b>See also</b></p>
<p>globus_gass_transfer_proto_recv_t</p> <h3><b>globus_gass_transfer_proto_func_t</b> globus_gass_transfer_request_proto_s::refer</h3>
<p>Refer a request.</p> <h3><b>globus_gass_transfer_proto_send_t</b> globus_gass_transfer_request_proto_s::send_buffer</h3>
<p>Send bytes.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_proto_send_t</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gass_transfer from the source code.</p>
