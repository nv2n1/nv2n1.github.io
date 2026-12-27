---
title: "PAPI_enum_dev_type(3)"
name: "papi_enum_dev_type"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_enum_dev_type/"
description: "PAPI_enum_dev_type – returns handle of next device type"
---

<p>PAPI_enum_dev_type – returns handle of next device type</p>
  <h2>Detailed Description</h2>
<p><b>Return values</b></p>
<p><i>ENOCMP</i> component does not exist
<br/>
<i>EINVAL</i> end of device type list</p>
<p><b>Parameters</b></p>
<p><i>enum_modifier</i> device type modifier, used to filter out enumerated device types</p>
<p><b>Example:</b></p> 

<pre>enum {
    PAPI_DEV_TYPE_ENUM__FIRST,
    PAPI_DEV_TYPE_ENUM__CPU,
    PAPI_DEV_TYPE_ENUM__CUDA,
    PAPI_DEV_TYPE_ENUM__ROCM,
    PAPI_DEV_TYPE_ENUM__ALL
};
void *handle;
const char *vendor_name;
int enum_modifier = PAPI_DEV_TYPE_ENUM__CPU | PAPI_DEV_TYPE_ENUM__CUDA;
while (PAPI_OK == PAPI_enum_dev_type(enum_modifier, &amp;handle)) {
    PAPI_get_dev_type_attr(handle, PAPI_DEV_TYPE_ATTR__CHAR_NAME, &amp;vendor_name);
    ...
}
</pre>
<p> <br/> PAPI_enum_dev_type() allows the user to access all device types in the system. It takes an enumerator modifier that allows users to enumerate only devices of a predefined type and it returns an opaque handler that users can pass to other functions in order to query device type attributes.</p> <p><b>See also</b></p>
<p><b>PAPI_get_dev_type_attr</b></p><p><b>PAPI_get_dev_attr</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
