---
title: "pappl-mainloop(3)"
name: "pappl-mainloop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pappl-mainloop/"
description: "pappl-mainloop – pappl main loop functions"
---

<p>pappl-mainloop – pappl main loop functions</p> <h2>LIBRARY</h2>
<p>Printer Application Framework (libpappl, &quot;pkg-config --cflags --libs pappl&quot;)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pappl/pappl.h&gt;
int
papplMainloop(int argc, char *argv[], const char *version, const char *footer_html, int num_drivers, pappl_driver_t *drivers, pappl_driver_cb_t driver_cb, pappl_ml_autoadd_cb_t autoadd_cb, const char *subcmd_name, pappl_ml_subcmd_cb_t subcmd_cb, pappl_ml_system_cb_t system_cb, pappl_ml_usage_cb_t usage_cb, void *data);</code></pre><h2>DESCRIPTION</h2>
<p>The</p>
<p>mainloop function starts the printer application and supports standard command-line arguments and behaviors.</p> <h2>FUNCTIONS</h2> <h3>papplMainloop</h3>
<p>Run a standard main loop for printer applications.</p>

<pre>int  papplMainloop (
    int argc,
    char *argv[],
    const char *version,
    const char *footer_html,
    int num_drivers,
    pappl_pr_driver_t *drivers,
    pappl_pr_autoadd_cb_t autoadd_cb,
    pappl_pr_driver_cb_t driver_cb,
    const char *subcmd_name,
    pappl_ml_subcmd_cb_t subcmd_cb,
    pappl_ml_system_cb_t system_cb,
    pappl_ml_usage_cb_t usage_cb,
    void *data
);</pre>
<p>This function runs a standard main loop for a printer application. The &quot;argc&quot; and &quot;argv&quot; arguments are those provided to the <b>main</b> function.</p>
<p>The &quot;version&quot; argument specifies a numeric version number for the printer application that conforms to semantic versioning guidelines with up to four numbers, for example &quot;1.2.3.4&quot;.</p>
<p>The &quot;footer_html&quot; argument specifies HTML text to use in the footer of the web interface. If <b>NULL</b>, the footer is omitted.</p>
<p>The &quot;num_drivers&quot;, &quot;drivers&quot;, and &quot;driver_cb&quot; arguments specify a list of drivers and the driver callback for printers. Specify <b>0</b> and <b>NULL</b> if the drivers are configured in the system callback. The &quot;autoadd_cb&quot; argument specifies a callback for automatically adding new printers with the &quot;autoadd&quot; sub-command and for auto-detecting the driver when adding manually.</p>
<p>The &quot;usage_cb&quot; argument specifies a callback that displays a usage/help summary. If <b>NULL</b>, a generic summary is shown as needed.</p>
<p>The &quot;subcmd_name&quot; and &quot;subcmd_cb&quot; arguments specify the name and a callback for a custom sub-command. If <b>NULL</b>, no custom sub-commands will be supported.</p>
<p>The &quot;system_cb&quot; argument specifies a function that will create a new <b>pappl_system_t</b> object. If <b>NULL</b>, a default system object is created.</p>
<p>The &quot;data&quot; argument provides application-specific data for each of the callbacks.</p> <h3>papplMainloopShutdown</h3>
<p>Request a shutdown of a running system.</p>

<pre>void papplMainloopShutdown (void);</pre>
<p>This function requests that the system started by <i>papplMainloop</i> be shutdown.</p> <h2>TYPES</h2> <h3>pappl_ml_subcmd_cb_t</h3>
<p>Sub-command callback</p>

<pre>typedef int (*pappl_ml_subcmd_cb_t)(const char *base_name, int num_options, cups_option_t *options, int num_files, char **files, void *data);</pre> <h3>pappl_ml_system_cb_t</h3>
<p>System callback</p>

<pre>typedef pappl_system_t * (*pappl_ml_system_cb_t)(int num_options, cups_option_t *options, void *data);</pre> <h3>pappl_ml_usage_cb_t</h3>
<p>Program usage callback</p>

<pre>typedef void (*pappl_ml_usage_cb_t)(void *data);</pre> <h2>SEE ALSO</h2>
<p><b>pappl</b>(1), <b>pappl-client</b>(3), <b>pappl-device</b>(3), <b>pappl-job</b>(3), <b>pappl-log</b>(3), <b>pappl-mainline</b>(3), <b>pappl-makeresheader</b>(1), <b>pappl-printer</b>(3), <b>pappl-resource</b>(3), <b>pappl-system</b>(3), https://www.msweet.org/pappl</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 by Michael R Sweet.</p>
<p><b>PAPPL</b> is licensed under the Apache License Version 2.0 with an (optional) exception to allow linking against GPL2/LGPL2 software (like older versions of CUPS), so it can be used <i>freely</i> in any project you'd like. See the files &quot;LICENSE&quot; and &quot;NOTICE&quot; in the source distribution for more information.</p>
