---
title: "ts_libversion(3)"
name: "ts_libversion"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_libversion/"
description: "ts_libversion – get version information on the currently running tslib"
---

<p>ts_libversion – get version information on the currently running tslib</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
struct ts_lib_version_data *ts_libversion();</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_libversion</b>() This function returns a pointer to a static copy of the version info struct:</p>

<pre>struct ts_lib_version_data {
        const char      *package_version;
        int             version_num;
        unsigned int    features;
};</pre>
<p><b>package_version</b> is just the string containing the tarball release number, e.g. &quot;1.10&quot;.</p>
<p><b>version_num</b> is a 24 bit number created like this: &lt;8 bits major number&gt; | &lt;8 bits minor number&gt; | &lt;8 bits patch number&gt; of the library libts. Version 0.7.1 is therefore returned as 0x000701.</p>
<p><b>features</b> can have one or more bits set. The currently defined bits are:</p>
<p><b>TSLIB_VERSION_MT</b> tslib filters support multitouch ts_read_mt() and there is at least one raw access module supporting it (currently evdev input) <b>TSLIB_VERSION_OPEN_RESTRICTED</b> ts_open_restricted and ts_close_restricted function pointers are available to implement <b>TSLIB_VERSION_EVENTPATH</b> ts_get_eventpath() is available since tslib can auto-detect a device <b>TSLIB_VERSION_VERSION</b> simple tslib_version() and ts_print_ascii_logo() are available</p> <h2>RETURN VALUE</h2>
<p>This function returns a pointer to a static copy of the version info struct.</p>
 <h2>SEE ALSO</h2>
<p><b>ts_setup</b>(3), <b>ts_read</b>(3), <b>ts.conf</b>(5)</p>
