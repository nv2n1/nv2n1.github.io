---
title: "PAPI_get_dev_type_attr(3)"
name: "papi_get_dev_type_attr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_dev_type_attr/"
description: "PAPI_get_dev_type_attr – returns device type attributes"
---

<p>PAPI_get_dev_type_attr – returns device type attributes</p>
  <h2>Detailed Description</h2>
<p><b>Return values</b></p>
<p><i>ENOSUPP</i> invalid attribute</p>
<p><b>Parameters</b></p>
<p><i>handle</i> opaque handle for device, obtained through <b>PAPI_enum_dev_type</b>
<br/>
<i>attr</i> device type attribute to query
<br/>
<i>val</i> value of the requested device type attribute</p>
<p><b>Example:</b></p> 

<pre>typedef enum {
    PAPI_DEV_TYPE_ATTR__INT_PAPI_ID,    // PAPI defined device type id
    PAPI_DEV_TYPE_ATTR__INT_VENDOR_ID,  // Vendor defined id
    PAPI_DEV_TYPE_ATTR__CHAR_NAME,      // Vendor name
    PAPI_DEV_TYPE_ATTR__INT_COUNT,      // Devices of that type and vendor
    PAPI_DEV_TYPE_ATTR__CHAR_STATUS,    // Status string for the device type
} PAPI_dev_type_attr_e;
typedef enum {
    PAPI_DEV_TYPE_ID__CPU,   // Device id for CPUs
    PAPI_DEV_TYPE_ID__CUDA,  // Device id for Nvidia GPUs
    PAPI_DEV_TYPE_ID__ROCM,  // Device id for AMD GPUs
} PAPI_dev_type_id_e;
void *handle;
int id;
int enum_modifier = PAPI_DEV_TYPE_ENUM__ALL;
while (PAPI_OK == PAPI_enum_dev_type(enum_modifier, &amp;handle)) {
    PAPI_get_dev_type_attr(handle, PAPI_DEV_TYPE_ATTR__INT_PAPI_ID, &amp;id);
    switch (id) {
        case PAPI_DEV_TYPE_ID__CPU:
            // query cpu attributes
            break;
        case PAPI_DEV_TYPE_ID__CUDA:
            // query nvidia gpu attributes
            break;
        case PAPI_DEV_TYPE_ID__ROCM:
            // query amd gpu attributes
            break;
        default: ...
    }
}
</pre>
<p> <br/> PAPI_get_dev_type_attr() allows the user to query all device type attributes. It takes a device type handle, returned by <b>PAPI_enum_dev_type</b>, and an attribute to be queried for the device type and returns the attribute value.</p> <p><b>See also</b></p>
<p><b>PAPI_enum_dev_type</b></p><p><b>PAPI_get_dev_attr</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
