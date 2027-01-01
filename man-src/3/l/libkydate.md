---
title: "libkydate(3)"
name: "libkydate"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkydate/"
description: "libkydate – 日期和时间格式信息"
---

<p>kdk_system_get_dateformat, kdk_system_set_dateformat, kdk_system_set_24_timeformat, kdk_system_set_12_timeformat, kdk_system_get_now_dateformat,kdk_system_get_now_timeformat, kdk_system_tran_dateformat,kdk_system_nowtime,kdk_system_nowdate,kdk_system_shortweek, kdk_system_longweek,kdk_system_second,kdk_system_logn_dateinfo,kdk_system_gjx_time, kdk_date_freeall,kdk_free_dateinfo,kdk_free_logn_dateinfo,kdk_system_set_long_dateformat, kdk_system_set_short_dateformat,kdk_system_get_longformat_date,kdk_system_get_shortformat_date, kdk_system_get_longformat,kdk_system_get_shortformat,kdk_system_longformat_transform, kdk_system_shortformat_transform,kdk_system_login_lock_dateinfo,kdk_system_timeformat_transform, kdk_free_timeinfo - 日期和时间格式信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkydate.h&gt;
extern char** kdk_system_get_dateformat();
extern int kdk_system_set_dateformat(char *date);
extern int kdk_system_set_24_timeformat();
extern int kdk_system_set_12_timeformat();
extern char* kdk_system_get_now_dateformat();
extern char* kdk_system_get_now_timeformat();
extern kdk_dateinfo *kdk_system_tran_dateformat(struct tm *ptr);
extern char* kdk_system_nowtime();
extern char* kdk_system_nowdate();
extern char* kdk_system_shortweek();
extern char* kdk_system_longweek();
extern char* kdk_system_second();
extern kdk_logn_dateinfo *kdk_system_logn_dateinfo(char *user);
extern char* kdk_system_gjx_time(char *date);
extern inline void kdk_date_freeall(char **ptr);
extern void kdk_free_dateinfo(kdk_dateinfo *date);
extern void kdk_free_logn_dateinfo(kdk_logn_dateinfo *date);
extern int kdk_system_set_long_dateformat(char *format);
extern int kdk_system_set_short_dateformat(char *format);
extern char* kdk_system_get_longformat_date();
extern char* kdk_system_get_shortformat_date();
extern char* kdk_system_get_longformat();
extern char* kdk_system_get_shortformat();
extern char* kdk_system_longformat_transform(struct tm *ptr);
extern char* kdk_system_shortformat_transform(struct tm *ptr);
extern kdk_logn_dateinfo *kdk_system_login_lock_dateinfo(char *user);
extern kdk_timeinfo *kdk_system_timeformat_transform(struct tm *ptr);
extern void kdk_free_timeinfo(kdk_timeinfo *time);
Link with -lkydate.</code></pre><h2>DATA STRUCTURES</h2>
<p>Structure <b>kdk_dateinfo</b> contains information related to a date:</p>
<p><b>typedef struct _kdk_dateinfo{ {</b> <br/> char *date; // 日期 <br/> char *time; // 时间 <br/> char *timesec; //带秒钟数时间 <br/> }kdk_dateinfo;<b></b></p>
<p>There are other members not documented here, which are only meant for libkydate internal use.</p>
<p>Structure <b>kdk_logn_dateinfo</b> contains information related to a login date:</p>
<p><b>typedef struct _kdk_logn_dateinfo {</b> <br/> char *date; // 日期 <br/> char *time; // 时间 <br/> char *week; <br/> }kdk_logn_dateinfo;<b></b></p>
<p>There are other members not documented here, which are only meant for libkydate internal use.</p>
<p>Structure <b>kdk_timeinfo</b> contains information related to a time:</p>
<p><b>typedef struct _kdk_timeinfo {</b> <br/> char *time; // 时间 <br/> char *timesec; //带秒钟数时间 <br/> }kdk_timeinfo;<b></b></p>
<p>There are other members not documented here, which are only meant for libkynetinfo internal use.</p> <h2>Detailed Description</h2>
<p>This library obtains or sets date and time formats.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_system_get_dateformat</b>(), <b>kdk_system_set_dateformat</b>(), <b>kdk_system_set_24_timeformat</b>(), <b>kdk_system_set_12_timeformat</b>(), <b>kdk_system_get_now_dateformat</b>(), <b>kdk_system_get_now_timeformat</b>(), <b>kdk_system_tran_dateformat</b>(), <b>kdk_system_nowtime</b>(), <b>kdk_system_nowdate</b>(), <b>kdk_system_shortweek</b>(), <b>kdk_system_longweek</b>(), <b>kdk_system_second</b>(), <b>kdk_system_logn_dateinfo</b>(), <b>kdk_system_gjx_time</b>(), <b>kdk_date_freeall</b>(), <b>kdk_free_dateinfo</b>(), <b>kdk_free_logn_dateinfo</b>(), <b>kdk_system_set_long_dateformat</b>(), <b>kdk_system_set_short_dateformat</b>(), <b>kdk_system_get_longformat_date</b>(), <b>kdk_system_get_shortformat_date</b>(), <b>kdk_system_get_longformat</b>(), <b>kdk_system_get_shortformat</b>(), <b>kdk_system_longformat_transform</b>(), <b>kdk_system_shortformat_transform</b>(), <b>kdk_system_login_lock_dateinfo</b>(), <b>kdk_system_timeformat_transform</b>() and <b>kdk_free_timeinfo</b>().</p>
 <h2>SEE ALSO</h2>
<p><b>kdk_system_get_dateformat</b>(3), <b>kdk_system_set_dateformat</b>(3), <b>kdk_system_set_24_timeformat</b>(3), <b>kdk_system_set_12_timeformat</b>(3), <b>kdk_system_get_now_dateformat</b>(3), <b>kdk_system_get_now_timeformat</b>(3), <b>kdk_system_tran_dateformat</b>(3), <b>kdk_system_nowtime</b>(3), <b>kdk_system_nowdate</b>(3), <b>kdk_system_shortweek</b>(3), <b>kdk_system_longweek</b>(3), <b>kdk_system_second</b>(3), <b>kdk_system_logn_dateinfo</b>(3), <b>kdk_system_gjx_time</b>(3), <b>kdk_date_freeall</b>(3), <b>kdk_free_dateinfo</b>(3), <b>kdk_free_logn_dateinfo</b>(3), <b>kdk_system_set_long_dateformat</b>(3), <b>kdk_system_set_short_dateformat</b>(3), <b>kdk_system_get_longformat_date</b>(3), <b>kdk_system_get_shortformat_date</b>(3), <b>kdk_system_get_longformat</b>(3), <b>kdk_system_get_shortformat</b>(3), <b>kdk_system_longformat_transform</b>(3), <b>kdk_system_shortformat_transform</b>(3), <b>kdk_system_login_lock_dateinfo</b>(3), <b>kdk_system_timeformat_transform</b>(3) and <b>kdk_free_timeinfo</b>(3).</p>
