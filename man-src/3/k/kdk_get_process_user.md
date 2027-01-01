---
title: "kdk_get_process_user(3)"
name: "kdk_get_process_user"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_get_process_user/"
description: "kdk_get_process_user – 获取某一进程的属主"
---

<p>kdk_get_process_user – 获取某一进程的属主</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyprocess.h&gt;
extern char* kdk_get_process_user(int proc_num);
Link with -lkyrtinfo.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain the name of the user account that started the specified process.</p>
<p>The argument <i>proc_num</i> is the PID of the process.</p> <h2>RETURN VALUE</h2>
<p>On success, returns the name of the user account that started the process of type char*, such as &quot;root&quot;; The returned string needs to be released by <i>free</i></p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkyprocess.h&quot;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int main()
{
    char *run_time = kdk_get_process_running_time(841);
    char *cpu_time = kdk_get_process_cpu_time(841);
    char *cmd = kdk_get_process_command(841);
    char *start_time = kdk_get_process_start_time(841);
    printf(&quot;获取某一进程的CPU利用率：%0.1f0, kdk_get_process_cpu_usage_percent(841));
    printf(&quot;获取某一进程的内存占用率：%0.1f0, kdk_get_process_mem_usage_percent(841));
    printf(&quot;获取某一进程的进程状态：%s0, kdk_get_process_status(841));
    printf(&quot;获取某一进程的进程端口号：%d0, kdk_get_process_port(841));
    printf(&quot;获取某一进程的启动时间：%s0, start_time);
    printf(&quot;获取某一进程的运行时间：%s0, run_time);
    printf(&quot;获取某一进程的CPU时间：%s0, cpu_time);
    printf(&quot;获取某一进程的Command：%s0, cmd);
    printf(&quot;获取某一进程的属主：%s0, kdk_get_process_user(841));
    free(run_time);
    free(cpu_time);
    free(cmd);
    free(start_time);
    char** pid =  kdk_procname_get_process_infomation(&quot;systemd&quot;);
    size_t index = 0;
    while (pid[index])
    {
        printf(&quot;pid %s0, pid[index]);
        index ++;
    }
    kdk_proc_freeall(pid);
    char** info = kdk_get_process_all_information();
    size_t count = 0;
    while (info[count])
    {
        printf(&quot;No. %d %s0, count + 1, info[count]);
        count ++;
    }
    kdk_proc_freeall(info);
    char *name = kdk_get_process_name(1151571);
    printf(&quot;name = %s0, name);
    free(name);
    int id =  kdk_get_process_id(&quot;systemd&quot;);
    printf(&quot;pid %d0, id);
   
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_get_process_name</b>(), <b>kdk_get_process_id</b>(), <b>kdk_get_process_cpu_usage_percent</b>(), <b>kdk_get_process_mem_usage_percent</b>(), <b>kdk_get_process_status</b>(), <b>kdk_get_process_port</b>(), <b>kdk_get_process_start_time</b>(), <b>kdk_get_process_running_time</b>(), <b>kdk_get_process_cpu_time</b>(), <b>kdk_get_process_command</b>(), <b>kdk_procname_get_process_infomation</b>(), <b>kdk_get_process_all_information</b>() and <b>kdk_proc_freeall</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_get_process_name</b>(3), <b>kdk_get_process_id</b>(3), <b>kdk_get_process_cpu_usage_percent</b>(3), <b>kdk_get_process_mem_usage_percent</b>(3), <b>kdk_get_process_status</b>(3), <b>kdk_get_process_port</b>(), <b>kdk_get_process_start_time</b>(3), <b>kdk_get_process_running_time</b>(3), <b>kdk_get_process_cpu_time</b>(3), <b>kdk_get_process_command</b>(3), <b>kdk_procname_get_process_infomation</b>(3), <b>kdk_get_process_all_information</b>(3) and <b>kdk_proc_freeall</b>(3).</p>
