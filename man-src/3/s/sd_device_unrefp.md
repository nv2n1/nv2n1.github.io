---
title: "sd_device_unrefp(3)"
name: "sd_device_unrefp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_device_unrefp/"
description: "sd_device_ref, sd_device_unref, sd_device_unrefp – Create or destroy references to a device object"
---

<p>sd_device_ref, sd_device_unref, sd_device_unrefp – Create or destroy references to a device object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-device.h&gt;
sd_device* sd_device_ref(sd_device *device);
sd_device* sd_device_unref(sd_device *device);
void sd_device_unrefp(sd_device **device);</code></pre><p>sd_device_ref() increases the internal reference counter of device by one.</p><p>sd_device_unref() decreases the internal reference counter of device by one. Once the reference count has dropped to zero, device is destroyed and cannot be used anymore, so further calls to sd_device_ref() or sd_device_unref() are illegal.</p><p>sd_device_unrefp() is similar to sd_device_unref() but takes a pointer to a pointer to an sd_device object. This call is useful in conjunction with GCC's and LLVM's Clean-up Variable Attribute[1]. Note that this function is defined as an inline function. Use a declaration like the following, in order to allocate a device object that is freed automatically as the code block is left:</p><pre><code>{
  __attribute__((cleanup(sd_device_unrefp))) sd_device *device = NULL;
  int r;
  ...
  r = sd_device_new_from_syspath(&amp;device, "...");
  if (r &lt; 0) {
    errno = -r;
    fprintf(stderr, "Failed to allocate device: %m\n");
  }
  ...
}</code></pre><p>sd_device_ref() and sd_device_unref() execute no operation if the argument is NULL. sd_device_unrefp() will first dereference its argument, which must not be NULL, and will execute no operation if that is NULL.</p><h2>RETURN VALUE</h2>
<p><b>sd_device_ref()</b> always returns the argument, and <b>sd_device_unref()</b> always returns <b>NULL</b>.</p> <h2>HISTORY</h2>
<p><b>sd_device_ref()</b>, <b>sd_device_unref()</b>, and <b>sd_device_unrefp()</b> were added in version 251.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Clean-up Variable Attribute</dd>
</dl>
<p>https://gcc.gnu.org/onlinedocs/gcc/Common-Variable-Attributes.html</p>
