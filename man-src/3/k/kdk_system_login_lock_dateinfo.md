---
title: "kdk_system_login_lock_dateinfo(3)"
name: "kdk_system_login_lock_dateinfo"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_system_login_lock_dateinfo/"
description: "kdk_system_login_lock_dateinfo – 获取登录锁屏的时间,星期,长格式日期"
---

<p>kdk_system_login_lock_dateinfo – 获取登录锁屏的时间,星期,长格式日期</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkydate.h&gt;
extern kdk_logn_dateinfo *kdk_system_login_lock_dateinfo(char *user);
Link with -lkydate.</code></pre><h2>Detailed Description</h2>
<p>The main function of this interface is to obtain the time, week, and long format date of the logged in user's lock screen.</p>
<p>The argument <i>user</i> is the target username.</p> <h2>RETURN VALUE</h2>
<p>On success, returns a pointer to a <i>kdk_logn_dateinfo</i> structure is defined in <i>&lt;libkydate.h&gt;</i> as follows: <br/> typedef struct _kdk_logn_dateinfo{ <br/> char *date; // 日期 <br/> char *time; // 时间 <br/> char *week; <br/> }kdk_logn_dateinfo;</p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkydate.h&quot;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;time.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;glib.h&gt;
#include &lt;glib-object.h&gt;
int main()
{
	int ret = kdk_system_set_long_dateformat(&quot;2230年3月4日&quot;);
	ret = kdk_system_set_short_dateformat(&quot;22/5/3&quot;);
	char *ld = kdk_system_get_longformat_date();
	printf(&quot;long res = %s0, ld);
	free(ld);
	
	char *sd = kdk_system_get_shortformat_date();
	printf(&quot;short res = %s0, sd);
	free(sd);
	char *ll = kdk_system_get_longformat();
	printf(&quot;longformat = %s0, ll);
	free(ll);
	char *ss = kdk_system_get_shortformat();
	printf(&quot;shortformat = %s0, ss);
	free(ss);
	struct tm ptr;
	
	ptr.tm_year = 2322;
	ptr.tm_mon = 9;
	ptr.tm_mday = 3;
	char *lt = kdk_system_longformat_transform(&amp;ptr);
	printf(&quot;longformat_transform = %s0, lt);
	free(lt);
	ptr.tm_year = 2022;
	ptr.tm_mon = 3;
	ptr.tm_mday = 2;
	char *st = kdk_system_shortformat_transform(&amp;ptr);
	printf(&quot;shortformat_transform = %s0, st);
	free(st);
	kdk_logn_dateinfo *info = kdk_system_login_lock_dateinfo(&quot;szm&quot;);
	printf(&quot;date = %s,time = %s,week = %s0,info-&gt;date,info-&gt;time,info-&gt;week);
	kdk_free_logn_dateinfo(info);
	ptr.tm_hour = 19;
	ptr.tm_min = 3;
	ptr.tm_sec = 2;
	kdk_timeinfo *ti = kdk_system_timeformat_transform(&amp;ptr);
	printf(&quot;time = %s, timesec = %s0, ti-&gt;time, ti-&gt;timesec);
	kdk_free_timeinfo(ti);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_system_get_dateformat</b>(), <b>kdk_system_set_dateformat</b>(), <b>kdk_system_set_24_timeformat</b>(), <b>kdk_system_set_12_timeformat</b>(), <b>kdk_system_get_now_dateformat</b>(), <b>kdk_system_get_now_timeformat</b>(), <b>kdk_system_tran_dateformat</b>(), <b>kdk_system_nowtime</b>(), <b>kdk_system_nowdate</b>(), <b>kdk_system_shortweek</b>(), <b>kdk_system_longweek</b>(), <b>kdk_system_second</b>(), <b>kdk_system_logn_dateinfo</b>(), <b>kdk_system_gjx_time</b>(), <b>kdk_date_freeall</b>(), <b>kdk_free_dateinfo</b>(), <b>kdk_free_logn_dateinfo</b>(), <b>kdk_system_set_long_dateformat</b>(), <b>kdk_system_set_short_dateformat</b>(), <b>kdk_system_get_longformat_date</b>(), <b>kdk_system_get_shortformat_date</b>(), <b>kdk_system_get_longformat</b>(), <b>kdk_system_get_shortformat</b>(), <b>kdk_system_longformat_transform</b>(), <b>kdk_system_shortformat_transform</b>(), <b>kdk_system_timeformat_transform</b>() and <b>kdk_free_timeinfo</b>().</p>
 <h2>SEE ALSO</h2>
<p><b>kdk_system_get_dateformat</b>(3), <b>kdk_system_set_dateformat</b>(3), <b>kdk_system_set_24_timeformat</b>(3), <b>kdk_system_set_12_timeformat</b>(3), <b>kdk_system_get_now_dateformat</b>(3), <b>kdk_system_get_now_timeformat</b>(3), <b>kdk_system_tran_dateformat</b>(3), <b>kdk_system_nowtime</b>(3), <b>kdk_system_nowdate</b>(3), <b>kdk_system_shortweek</b>(3), <b>kdk_system_longweek</b>(3), <b>kdk_system_second</b>(3), <b>kdk_system_logn_dateinfo</b>(3), <b>kdk_system_gjx_time</b>(3), <b>kdk_date_freeall</b>(3), <b>kdk_free_dateinfo</b>(3), <b>kdk_free_logn_dateinfo</b>(3), <b>kdk_system_set_long_dateformat</b>(3), <b>kdk_system_set_short_dateformat</b>(3), <b>kdk_system_get_longformat_date</b>(3), <b>kdk_system_get_shortformat_date</b>(3), <b>kdk_system_get_longformat</b>(3), <b>kdk_system_get_shortformat</b>(3), <b>kdk_system_longformat_transform</b>(3), <b>kdk_system_shortformat_transform</b>(3), <b>kdk_system_timeformat_transform</b>(3) and <b>kdk_free_timeinfo</b>(3).</p>
