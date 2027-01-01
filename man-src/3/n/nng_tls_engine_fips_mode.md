---
title: "nng_tls_engine_fips_mode(3)"
name: "nng_tls_engine_fips_mode"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_engine_fips_mode/"
description: "nng_tls_engine_fips_mode – TLS FIPS 140-2 mode indicator"
---

<p>nng_tls_engine_fips_mode – TLS FIPS 140-2 mode indicator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/supplemental/tls/tls.h&gt;
bool nng_tls_engine_fips_mode(void);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_engine_fips_mode() returns true if the TLS engine is operating in FIPS 140-2 mode, and false otherwise.</p>

<p><br/>
<b>Tip</b></p><p>FIPS 140-2 references a United States standard for the use <br/> of cryptography in information processing systems.</p>
 
<p><br/>
<b>Tip</b></p><p>The default TLS engine does not support FIPS 140-2 mode, and <br/> will always return false. Alternative implementations with such support may be available from commercial suppliers.</p>
 
<p><br/>
<b>Note</b></p><p>Generally the FIPS 140-2 mode cannot be changed after program startup.</p>
 <h2>RETURN VALUES</h2>
<p>True if the TLS engine is in FIPS 140-2 mode, false otherwise.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_tls_engine(5), nng(7)</p>
