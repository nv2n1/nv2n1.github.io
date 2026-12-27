---
title: "sd_device_enumerator_add_match_property_required(3)"
name: "sd_device_enumerator_add_match_property_required"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_device_enumerator_add_match_property_required/"
description: "sd_device_enumerator_add_match_parent, sd_device_enumerator_add_match_property, sd_device_enumerator_add_match_property_required, sd_device_enumerator_add_match_subsystem, sd_device_enumerator_add_match_sysattr, sd_device_enumerator_add_match_sysname, sd_device_enumerator_add_nomatch_sysname, sd_device_enumerator_add_match_tag, sd_device_enumerator_allow_uninitialized, sd_device_enumerator_add_all_parents – Add a filter to the device enumerator"
---

<p>sd_device_enumerator_add_match_parent, sd_device_enumerator_add_match_property, sd_device_enumerator_add_match_property_required, sd_device_enumerator_add_match_subsystem, sd_device_enumerator_add_match_sysattr, sd_device_enumerator_add_match_sysname, sd_device_enumerator_add_nomatch_sysname, sd_device_enumerator_add_match_tag, sd_device_enumerator_allow_uninitialized, sd_device_enumerator_add_all_parents - Add a filter to the device enumerator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-device.h&gt;
int sd_device_enumerator_add_match_parent(sd_device_enumerator *enumerator, sd_device *parent);
int sd_device_enumerator_add_match_property(sd_device_enumerator *enumerator, const char *property, const char *value);
int sd_device_enumerator_add_match_property_required(sd_device_enumerator *enumerator, const char *property, const char *value);
int sd_device_enumerator_add_match_subsystem(sd_device_enumerator *enumerator, const char *subsystem, int match);
int sd_device_enumerator_add_match_sysattr(sd_device_enumerator *enumerator, const char *sysattr, const char *value, int match);
int sd_device_enumerator_add_match_sysname(sd_device_enumerator *enumerator, const char *sysname);
int sd_device_enumerator_add_nomatch_sysname(sd_device_enumerator *enumerator, const char *sysname);
int sd_device_enumerator_add_match_tag(sd_device_enumerator *enumerator, const char *tag);
int sd_device_enumerator_allow_uninitialized(sd_device_enumerator *enumerator);
int sd_device_enumerator_add_all_parents(sd_device_enumerator *enumerator);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sd_device_enumerator_add_match_parent()</b> function adds a filter to the <i>enumerator</i> so that only devices under the tree of the specified <i>parent</i> device are enumerated. If this is called multiple times the previously set <i>parent</i> device is cleared and only the last call takes an effect.</p>
<p>The <b>sd_device_enumerator_add_match_property()</b> function adds a filter to the <i>enumerator</i> so that only devices with the specified <i>property</i> equals to the <i>value</i> are enumerated. Both <i>property</i> and <i>value</i> can be a glob pattern. When this is called multiple times, devices that have at least one of the specified properties with matching values are enumerated. That is, filters are ORed.</p>
<p>The <b>sd_device_enumerator_add_match_property_required()</b> function adds a filter to the <i>enumerator</i> so that only devices with the specified <i>property</i> equals to the <i>value</i> are enumerated. This function is similar to <b>sd_device_enumerator_add_match_property()</b>, but when this is called multiple times, devices that have <i>all</i> specified properties with matching values are enumerated. That is, filters are ANDed.</p>
<p>The <b>sd_device_enumerator_add_match_subsystem()</b> function adds a filter to the <i>enumerator</i> so that all devices in the specified <i>subsystem</i> are enumerated when <i>match</i> is <b>true</b>. When <i>match</i> is <b>false</b>, then all devices except those in the specified <i>subsystem</i> are enumerated. When called multiple times, positive filters are ORed, and negative ones are ANDed.</p>
<p>The <b>sd_device_enumerator_add_match_sysattr()</b> function adds a filter on the sysfs attribute <i>sysattr</i> matching <i>value</i>. <i>value</i> can be a glob pattern. If <i>value</i> is <b>NULL</b>, devices that either have (if <i>match</i> is <b>true</b>) or do not have (if <i>match</i> is <b>false</b>) the specified <i>sysattr</i> are included, regardless of its value. That is, <b>NULL</b> is mostly equivalent to &quot;*&quot;. When this function is called multiple times, only devices that match all specified <i>sysattr</i> filters are enumerated. That is, these filters are ANDed.</p>
<p>The <b>sd_device_enumerator_add_match_sysname()</b> function adds a filter so that only devices whose sysname equals to <i>sysname</i> are enumerated. <i>sysname</i> can be a glob pattern. When called multiple times, filters are ORed.</p>
<p>The <b>sd_device_enumerator_add_nomatch_sysname()</b> function adds a filter so that devices whose sysname equals to <i>sysname</i> are excluded from the enumeration. This is useful for excluding specific devices from the enumeration process. When called multiple times, features are ANDed.</p>
<p>The <b>sd_device_enumerator_add_match_tag()</b> function adds a filter so that only devices tagged with <i>tag</i> are enumerated. When called multiple times, filters are ORed.</p>
<p>The <b>sd_device_enumerator_allow_uninitialized()</b> function allows devices that have not yet been initialized by udev to be included in the enumeration.</p>
<p>The <b>sd_device_enumerator_add_all_parents()</b> function enumerates all parent devices of the matching devices. This is useful for cases where you want to include all parent devices in the enumeration, such as when you are interested in the entire device tree leading up to a specific device.</p> <h2>RETURN VALUE</h2>
<p>All functions return <b>0</b> or a positive integer on success, or a negative errno-style error code on failure.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p>
<p><b>-EINVAL</b></p>
<p>One of the arguments is invalid.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Detect Removable USB Devices (Using Match and Exclude)</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;stdbool.h&gt;
#include &lt;stdio.h&gt;
#include &lt;systemd/sd-device.h&gt;
int main(void) {
    __attribute__((cleanup(sd_device_enumerator_unrefp))) sd_device_enumerator *enumerator = NULL;
    sd_device *device;
    int r;
    /* Create a new device enumerator */
    r = sd_device_enumerator_new(&amp;enumerator);
    if (r &lt; 0) {
        fprintf(stderr, &quot;Failed to create device enumerator: %s\n&quot;, strerror(-r));
        return 1;
    }
    /* Include only devices from the &quot;usb&quot; subsystem */
    r = sd_device_enumerator_add_match_subsystem(enumerator, &quot;usb&quot;, true);
    if (r &lt; 0) {
        fprintf(stderr, &quot;Failed to add subsystem match: %s\n&quot;, strerror(-r));
        return 1;
    }
    /*
     * Exclude devices where the &quot;removable&quot; sysattr is &quot;0&quot;
     * These are typically non-removable devices like built-in USB interfaces
     */
    r = sd_device_enumerator_add_match_sysattr(enumerator, &quot;removable&quot;, &quot;0&quot;, false);
    if (r &lt; 0) {
        fprintf(stderr, &quot;Failed to add sysattr match: %s\n&quot;, strerror(-r));
        return 1;
    }
    /* Begin enumerating matching devices */
    for (device = sd_device_enumerator_get_device_first(enumerator);
         device;
         device = sd_device_enumerator_get_device_next(enumerator)) {
        const char *syspath;
        /* Get syspath for the device */
        if (sd_device_get_syspath(device, &amp;syspath) &gt;= 0)
            printf(&quot;Removable USB device found: %s\n&quot;, syspath);
    }
    return 0;
}</pre> <h2>HISTORY</h2>
<p><b>sd_device_enumerator_add_match_parent()</b>, <b>sd_device_enumerator_add_match_property()</b>, <b>sd_device_enumerator_add_match_subsystem()</b>, <b>sd_device_enumerator_add_match_sysattr()</b>, <b>sd_device_enumerator_add_match_sysname()</b>, <b>sd_device_enumerator_add_match_tag()</b>, and <b>sd_device_enumerator_allow_uninitialized()</b> were added in version 240.</p>
<p><b>sd_device_enumerator_add_nomatch_sysname()</b> was added in version 251.</p>
<p><b>sd_device_enumerator_add_match_property_required()</b> was added in version 255.</p>
<p><b>sd_device_enumerator_add_all_parents()</b> was added in version 258.</p> <h2>SEE ALSO</h2>
<p><b>sd_device_ref</b>(3), <b>sd_device_enumerator_new</b>(3), <b>sd_device_enumerator_get_device_first</b>(3)</p>
