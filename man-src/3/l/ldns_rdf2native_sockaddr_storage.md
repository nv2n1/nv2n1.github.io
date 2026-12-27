---

title: "ldns_rdf2native_sockaddr_storage(3)"
name: "ldns_rdf2native_sockaddr_storage"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rdf2native_sockaddr_storage/"
description: "ldns_native2rdf_int8, ldns_native2rdf_int16, ldns_native2rdf_int32, ldns_native2rdf_int16_data, ldns_rdf2native_int8, ldns_rdf2native_int16, ldns_rdf2native_int32, ldns_rdf2native_sockaddr_storage, ldns_rdf2native_time_t – rdf numeric conversion functions"
---

<p>ldns_native2rdf_int8, ldns_native2rdf_int16, ldns_native2rdf_int32, ldns_native2rdf_int16_data, ldns_rdf2native_int8, ldns_rdf2native_int16, ldns_rdf2native_int32, ldns_rdf2native_sockaddr_storage, ldns_rdf2native_time_t - rdf numeric conversion functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rdf* ldns_native2rdf_int8(ldns_rdf_type type, uint8_t value);
ldns_rdf* ldns_native2rdf_int16(ldns_rdf_type type, uint16_t value);
ldns_rdf* ldns_native2rdf_int32(ldns_rdf_type type, uint32_t value);
ldns_rdf* ldns_native2rdf_int16_data(size_t size, uint8_t *data);
uint8_t ldns_rdf2native_int8(const ldns_rdf *rd);
uint16_t ldns_rdf2native_int16(const ldns_rdf *rd);
uint32_t ldns_rdf2native_int32(const ldns_rdf *rd);
ldns_rdf2native_sockaddr_storage();
time_t ldns_rdf2native_time_t(const ldns_rdf *rd);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_native2rdf_int8</i>() returns the rdf containing the native uint8_t repr. <br/> <b>type</b>: the ldns_rdf type to use <br/> <b>value</b>: the uint8_t to use <br/> Returns ldns_rdf* with the converted value</p>
<p><i>ldns_native2rdf_int16</i>() returns the rdf containing the native uint16_t representation. <br/> <b>type</b>: the ldns_rdf type to use <br/> <b>value</b>: the uint16_t to use <br/> Returns ldns_rdf* with the converted value</p>
<p><i>ldns_native2rdf_int32</i>() returns an rdf that contains the given int32 value.</p>
<p>Because multiple rdf types can contain an int32, the type must be specified <br/> <b>type</b>: the ldns_rdf type to use <br/> <b>value</b>: the uint32_t to use <br/> Returns ldns_rdf* with the converted value</p>
<p><i>ldns_native2rdf_int16_data</i>() returns an int16_data rdf that contains the data in the given array, preceded by an int16 specifying the length.</p>
<p>The memory is copied, and an LDNS_RDF_TYPE_INT16DATA is returned <br/> <b>size</b>: the size of the data <br/> <b>*data</b>: pointer to the actual data</p>
<p>Returns ldns_rd* the rdf with the data</p>
<p><i>ldns_rdf2native_int8</i>() returns the native uint8_t representation from the rdf. <br/> <b>rd</b>: the ldns_rdf to operate on <br/> Returns uint8_t the value extracted</p>
<p><i>ldns_rdf2native_int16</i>() returns the native uint16_t representation from the rdf. <br/> <b>rd</b>: the ldns_rdf to operate on <br/> Returns uint16_t the value extracted</p>
<p><i>ldns_rdf2native_int32</i>() returns the native uint32_t representation from the rdf. <br/> <b>rd</b>: the ldns_rdf to operate on <br/> Returns uint32_t the value extracted</p>
<p><i>ldns_rdf2native_sockaddr_storage</i>()</p>
<p><i>ldns_rdf2native_time_t</i>() returns the native time_t representation from the rdf. <br/> <b>rd</b>: the ldns_rdf to operate on <br/> Returns time_t the value extracted (32 bits currently)</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rdf</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
