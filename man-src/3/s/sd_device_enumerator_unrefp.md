---
title: "sd_device_enumerator_unrefp(3)"
name: "sd_device_enumerator_unrefp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_device_enumerator_unrefp/"
description: "sd_device_enumerator_new, sd_device_enumerator_ref, sd_device_enumerator_unref, sd_device_enumerator_unrefp – Create, reference, and release a device enumerator object"
---

<p>sd_device_enumerator_new, sd_device_enumerator_ref, sd_device_enumerator_unref, sd_device_enumerator_unrefp – Create, reference, and release a device enumerator object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-device.h&gt;
int sd_device_enumerator_new(sd_device_enumerator **ret);
sd_device_enumerator* sd_device_enumerator_ref(sd_device_enumerator *enumerator);
sd_device_enumerator* sd_device_enumerator_unref(sd_device_enumerator *enumerator);
void sd_device_enumerator_unrefp(sd_device_enumerator **enumerator);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sd_device_enumerator</b> family of functions provides a way to iterate over devices recognized by <b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8). The enumerator allows filtering and matching devices by subsystem, properties and other attributes.</p>
<p><b>sd_device_enumerator_new()</b> creates a new device enumerator object and stores the result in the pointer referenced by <i>ret</i>. Returns 0 on success, or a negative errno-style error code on failure.</p>
<p><b>sd_device_enumerator_ref()</b> increases the reference count of the specified <i>enumerator</i> by one.</p>
<p><b>sd_device_enumerator_unref()</b> decreases the reference count of the <i>enumerator</i> by one. When the reference count reaches zero, the enumerator object is destroyed and cannot be used anymore, so further calls to <b>sd_device_enumerator_unref() </b> or <b>sd_device_enumerator_unrefp()</b> are illegal.</p>
<p><b>sd_device_enumerator_unrefp()</b> is similar to <b>sd_device_enumerator_unref()</b> but takes a pointer to a pointer to an <b>sd_device_enumerator</b> object. This call is useful in conjunction with GCC's and LLVM's <b>Clean-up Variable Attribute</b>[1]. Note that this function is defined as an inline function. Use a declaration like the following, in order to allocate a <b>sd_device_enumerator</b> object that is freed automatically as the code block is left:</p>
 <pre>{
  __attribute__((cleanup(sd_device_enumerator_unrefp))) sd_device_enumerator *enumerator = NULL;
  int r;
  ...
  r = sd_device_enumerator_new(&amp;enumerator);
  if (r &lt; 0)
    fprintf(stderr, &quot;Failed to allocate sd_device_enumerator: %s\n&quot;, strerror(-r));
  ...
}</pre> <p><b>sd_device_enumerator_ref()</b> and <b>sd_device_enumerator_unref()</b> execute no operation if the <i>enumerator</i> is <b>NULL</b>. <b>sd_device_enumerator_unrefp()</b> will first dereference its argument, which must not be <b>NULL</b>, and will execute no operation if <i>that</i> is <b>NULL</b>.</p> <h2>RETURN VALUE</h2>
<p><b>sd_device_enumerator_new()</b> returns 0 on success or a negative errno-style error code on failure.</p>
<p><b>sd_device_enumerator_ref()</b> always returns the enumerator pointer.</p>
<p><b>sd_device_enumerator_unref()</b> always returns <b>NULL</b>.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p>
<p><b>-EINVAL</b></p>
<p>The argument is invalid.</p> <h2>EXAMPLE</h2>
<p><b>Example 1. Using sd_device_enumerator_new()</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;stdio.h&gt;
#include &lt;systemd/sd-device.h&gt;
int main(void) {
    sd_device_enumerator *enumerator;
    int r;
    r = sd_device_enumerator_new(&amp;enumerator);
    if (r &lt; 0) {
        fprintf(stderr, &quot;Failed to create enumerator: %s\n&quot;, strerror(-r));
        return 1;
    }
    sd_device_enumerator_ref(enumerator);
    sd_device_enumerator_unref(enumerator);
    sd_device_enumerator_unref(enumerator);
    return 0;
}</pre> <h2>HISTORY</h2>
<p><b>sd_device_enumerator_new()</b>, <b>sd_device_enumerator_ref()</b>, <b>sd_device_enumerator_unref()</b>, and <b>sd_device_enumerator_unrefp()</b> were added in version 240.</p> <h2>SEE ALSO</h2>
<p><b>sd_device_ref</b>(3), <b>sd_device_enumerator_add_match_parent</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Clean-up Variable Attribute</dd>
</dl>
<p>https://gcc.gnu.org/onlinedocs/gcc/Common-Variable-Attributes.html</p>
