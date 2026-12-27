---

title: "ldns_rdf2buffer_str_int16_data(3)"
name: "ldns_rdf2buffer_str_int16_data"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rdf2buffer_str_int16_data/"
description: "ldns_rdf2buffer_str_a, ldns_rdf2buffer_str_aaaa, ldns_rdf2buffer_str_str, ldns_rdf2buffer_str_b64, ldns_rdf2buffer_str_hex, ldns_rdf2buffer_str_type, ldns_rdf2buffer_str_class, ldns_rdf2buffer_str_alg, ldns_rdf2buffer_str_loc, ldns_rdf2buffer_str_unknown, ldns_rdf2buffer_str_nsap, ldns_rdf2buffer_str_wks, ldns_rdf2buffer_str_nsec, ldns_rdf2buffer_str_period, ldns_rdf2buffer_str_tsigtime, ldns_rdf2buffer_str_apl, ldns_rdf2buffer_str_int16_data, ldns_rdf2buffer_str_int16, ldns_rdf2buffer_str_ipseckey – lower level to string conversion functions"
---

<p>ldns_rdf2buffer_str_a, ldns_rdf2buffer_str_aaaa, ldns_rdf2buffer_str_str, ldns_rdf2buffer_str_b64, ldns_rdf2buffer_str_hex, ldns_rdf2buffer_str_type, ldns_rdf2buffer_str_class, ldns_rdf2buffer_str_alg, ldns_rdf2buffer_str_loc, ldns_rdf2buffer_str_unknown, ldns_rdf2buffer_str_nsap, ldns_rdf2buffer_str_wks, ldns_rdf2buffer_str_nsec, ldns_rdf2buffer_str_period, ldns_rdf2buffer_str_tsigtime, ldns_rdf2buffer_str_apl, ldns_rdf2buffer_str_int16_data, ldns_rdf2buffer_str_int16, ldns_rdf2buffer_str_ipseckey - lower level to string conversion functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_rdf2buffer_str_a(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_aaaa(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_str(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_b64(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_hex(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_type(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_class(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_alg(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_loc(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_unknown(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_nsap(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_wks(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_nsec(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_period(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_tsigtime(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_apl(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_int16_data(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_int16(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rdf2buffer_str_ipseckey(ldns_buffer *output, const ldns_rdf *rdf);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rdf2buffer_str_a</i>() Converts an LDNS_RDF_TYPE_A rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_aaaa</i>() Converts an LDNS_RDF_TYPE_AAAA rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_str</i>() Converts an LDNS_RDF_TYPE_STR rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_b64</i>() Converts an LDNS_RDF_TYPE_B64 rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_hex</i>() Converts an LDNS_RDF_TYPE_HEX rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_type</i>() Converts an LDNS_RDF_TYPE_TYPE rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_class</i>() Converts an LDNS_RDF_TYPE_CLASS rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_alg</i>() Converts an LDNS_RDF_TYPE_ALG rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_loc</i>() Converts an LDNS_RDF_TYPE_LOC rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_unknown</i>() Converts an LDNS_RDF_TYPE_UNKNOWN rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_nsap</i>() Converts an LDNS_RDF_TYPE_NSAP rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_wks</i>() Converts an LDNS_RDF_TYPE_WKS rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_nsec</i>() Converts an LDNS_RDF_TYPE_NSEC rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_period</i>() Converts an LDNS_RDF_TYPE_PERIOD rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_tsigtime</i>() Converts an LDNS_RDF_TYPE_TSIGTIME rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_apl</i>() Converts an LDNS_RDF_TYPE_APL rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_int16_data</i>() Converts an LDNS_RDF_TYPE_INT16_DATA rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_int16</i>() Converts an LDNS_RDF_TYPE_INT16 rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p>
<p><i>ldns_rdf2buffer_str_ipseckey</i>() Converts an LDNS_RDF_TYPE_IPSECKEY rdata element to string format and adds it to the output buffer <br/> <b>*rdf</b>: The rdata to convert <br/> <b>*output</b>: The buffer to add the data to <br/> Returns LDNS_STATUS_OK on success, and error status on failure</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
