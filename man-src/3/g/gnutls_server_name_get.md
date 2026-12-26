---

title: "gnutls_server_name_get(3)"
name: "gnutls_server_name_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_server_name_get/"
description: "gnutls_server_name_get – API function"
---

<p>gnutls_server_name_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_server_name_get(gnutls_session_t session, void * data, size_t * data_length, unsigned int * type, unsigned int indx);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>void * data</dt> 
<dd>will hold the data</dd> 
<dt>size_t * data_length</dt> 
<dd>will hold the data length. Must hold the maximum size of data.</dd> 
<dt>unsigned int * type</dt> 
<dd>will hold the server name indicator type</dd> 
<dt>unsigned int indx</dt> 
<dd>is the index of the server_name</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will allow you to get the name indication (if any), a client has sent. The name indication may be any of the enumeration gnutls_server_name_type_t.</p>
<p>If <i>type</i> is GNUTLS_NAME_DNS, then this function is to be used by servers that support virtual hosting, and the data will be a null terminated IDNA ACE string (prior to GnuTLS 3.4.0 it was a UTF-8 string).</p>
<p>If <i>data</i> has not enough size to hold the server name GNUTLS_E_SHORT_MEMORY_BUFFER is returned, and <i>data_length</i> will hold the required size.</p>
<p> <br/> <i>indx</i> is used to retrieve more than one server names (if sent by the client). The first server name has an index of 0, the second 1 and so on. If no name with the given index exists GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE is returned.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, on UTF-8 decoding error <b>GNUTLS_E_IDNA_ERROR</b> is returned, otherwise a negative error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
