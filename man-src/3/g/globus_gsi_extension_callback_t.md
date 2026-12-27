---

title: "globus_gsi_extension_callback_t(3)"
name: "globus_gsi_extension_callback_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_extension_callback_t/"
description: "globus_gsi_callback – Globus GSI Callback"
---

<p>globus_gsi_callback – Globus GSI Callback</p>
<p> <br/> - Globus GSI Callback.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Activation Activation. Callback Functions Callback Functions. Callback Data Functions Callback Data Functions.</p><h3>Typedefs</h3><pre><code>typedef int(* globus_gsi_extension_callback_t) (globus_gsi_callback_data_t callback_data, X509_EXTENSION *extension)</code></pre><h2>Detailed Description</h2>
<p>Globus GSI Callback.</p>
<p>The Globus GSI Callback library. This library contains functions that extend OpenSSL path validation.</p>

<ul> <li><b>Activation</b></li> <li><b>Callback Functions</b></li> <li><b>Callback Data Functions</b></li>
</ul> <h2>Typedef Documentation</h2> <h3>typedef int(* globus_gsi_extension_callback_t) (<b>globus_gsi_callback_data_t</b> callback_data, X509_EXTENSION *extension)</h3>
<p>Typedef for a callback that may be registered for dealing with unhandled X.509 extension</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_callback from the source code.</p>
