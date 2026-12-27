---

title: "globus_gsi_proxy(3)"
name: "globus_gsi_proxy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_proxy/"
description: "globus_gsi_proxy – Globus GSI Proxy API"
---

<p>globus_gsi_proxy – Globus GSI Proxy API</p>
<p> <br/> - Globus GSI Proxy API.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Activation Activation. Handle Management Create/Destroy/Modify a GSI Proxy Handle. Handle Attributes Handle Attributes. Proxy Operations Initiate a proxy operation. Proxy Constants Proxy Constants.</p><h2>Detailed Description</h2>
<p>Globus GSI Proxy API.</p>
<p>The globus_gsi_proxy library is motivated by the desire to provide a abstraction layer for the proxy creation and delegation process. For background on this process please refer to the proxy certificate profile draft.</p>

<p>Any program that uses Globus GSI Proxy functions must include &quot;<b>globus_gsi_proxy.h</b>&quot;<b>.</b></p>

<p>We envision the API being used in the following manner:</p>

<p>Delegator Delegatee set desired cert info extension in the handle by using the handle set functions. <b>globus_gsi_proxy_create_req()</b> <b>globus_gsi_proxy_inquire_req()</b> modify cert info extension by using <b>handle set/get/clear functions.</b> <b>globus_gsi_proxy_sign_req()</b> <b>globus_gsi_proxy_assemble_cred()</b></p>

<p>The API documentation is divided into the following sections</p>
<ul> <li><b>Activation</b></li> <li><b>Handle Management</b></li> <li><b>Handle Attributes</b></li> <li><b>Proxy Operations</b></li> <li><b>Proxy Constants</b></li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_proxy_core from the source code.</p>
