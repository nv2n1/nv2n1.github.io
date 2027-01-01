---
title: "libkyprinter(3)"
name: "libkyprinter"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkyprinter/"
description: "libkyprinter – 获取打印信息"
---

<p>kdk_printer_get_list, kdk_printer_get_available_list, kdk_printer_set_options, kdk_printer_print_download_remote_file, kdk_printer_print_local_file, kdk_printer_cancel_all_jobs, kdk_printer_get_status, kdk_printer_get_job_status, kdk_printer_get_filename, kdk_printer_freeall - 获取打印信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyprinter.h&gt;
extern char** kdk_printer_get_list();
extern char** kdk_printer_get_available_list();
extern void kdk_printer_set_options(int number_up, const char *media, const char *number_up_layout, const char *sides);
extern int kdk_printer_print_download_remote_file(const char *url, const char *filepath);
extern int kdk_printer_print_local_file(const char *printername, const char *filepath);
extern int kdk_printer_cancel_all_jobs(const char *printername);
extern int kdk_printer_get_status(const char *printername);
extern int kdk_printer_get_job_status(const char *printername, int jobid);
extern char* kdk_printer_get_filename(const char *url);
extern inline void kdk_printer_freeall(char **ptr);
Link with -lkyprinter.</code></pre><h2>Detailed Description</h2>
<p>This library contains print information.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_printer_get_list</b>(), <b>kdk_printer_get_available_list</b>(), <b>kdk_printer_set_options</b>(), <b>kdk_printer_print_download_remote_file</b>(), <b>kdk_printer_print_local_file</b>(), <b>kdk_printer_cancel_all_jobs</b>(), <b>kdk_printer_get_status</b>(), <b>kdk_printer_get_job_status</b>(), <b>kdk_printer_get_filename</b>() and <b>kdk_printer_freeall</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_printer_get_list</b>(3), <b>kdk_printer_get_available_list</b>(3), <b>kdk_printer_set_options</b>(3), <b>kdk_printer_print_download_remote_file</b>(3), <b>kdk_printer_print_local_file</b>(3), <b>kdk_printer_cancel_all_jobs</b>(3), <b>kdk_printer_get_status</b>(3), <b>kdk_printer_get_job_status</b>(3), <b>kdk_printer_get_filename</b>(3) and <b>kdk_printer_freeall</b>(3).</p>
