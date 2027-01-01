---
title: "umad_mad_status_str(3)"
name: "umad_mad_status_str"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_mad_status_str/"
description: "umad_*_str – class of functions to return string representations of enums"
---

<p>umad_*_str – class of functions to return string representations of enums</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad_str.h&gt;
const char * umad_class_str(uint8_t mgmt_class)
const char * umad_method_str(uint8_t mgmt_class, uint8_t method)
const char * umad_attribute_str(uint8_t mgmt_class, be16_t attr_id)
const char * umad_common_mad_status_str(be16_t status)
const char * umad_sa_mad_status_str(be16_t status)</code></pre><h2>DESCRIPTION</h2>
<p><b>const char * umad_class_str(uint8_t mgmt_class)</b> Return string value of management class enum</p>
<p><b>const char * umad_method_str(uint8_t mgmt_class, uint8_t method)</b> Return string value of the method for the mgmt_class specified</p>
<p><b>const char * umad_attribute_str(uint8_t mgmt_class, be16_t attr_id)</b> Return string value of attribute specified in attr_id based on mgmt_class specified.</p>
<p><b>const char * umad_common_mad_status_str(be16_t status)</b> Return string value for common MAD status values</p>
<p><b>const char * umad_sa_mad_status_str(be16_t status)</b> Return string value for SA MAD status values</p>

<p><b>NOTE:</b> Not all classes are supported.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a string representations of the fields specified.</p>
 <h2>AUTHOR</h2>
<dl> 
<dt>Ira Weiny &lt;weiny2@llnl.gov&gt;</dt> 

</dl>
