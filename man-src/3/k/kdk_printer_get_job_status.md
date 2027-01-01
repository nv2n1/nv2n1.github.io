---
title: "kdk_printer_get_job_status(3)"
name: "kdk_printer_get_job_status"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_printer_get_job_status/"
description: "kdk_printer_get_job_status – 获取当前打印任务状态（发送打印任务之后下需要等待一会再获取状态,状态不是实时更新）"
---

<p>kdk_printer_get_job_status – 获取当前打印任务状态（发送打印任务之后下需要等待一会再获取状态,状态不是实时更新）</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyprinter.h&gt;
extern int kdk_printer_get_job_status(const char *printername, int jobid);
Link with -lkyprinter.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain the current print task status (after sending the print task, you need to wait for a while to get the status, the status is not updated in real time).</p>
<p>The argument <i>printername</i> is printer name, <i>kdk_printer_get_list</i> returned value. The argument <i>jobid</i> is the id of the print job.</p> <h2>RETURN VALUE</h2>
<p>On success, returns status code of type int.</p>
<p>On error, return <b>0.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkyprinter.h&quot;
#include &lt;stdio.h&gt;
int main()
{
    int index = 0;
    //获取打印机列表
    char **printers = kdk_printer_get_available_list();
    while (printers[index])
    {
        printf(&quot;%zd: %s0, index + 1, printers[index]);
        //取消当前打印机所有打印任务
        kdk_printer_cancel_all_jobs(printers[index]);
        //获取url对应的文件名
        char *url = &quot;http://www.cztouch.com/upfiles/soft/testpdf.pdf&quot;;
        int res = -1;
        char *filename = kdk_printer_get_filename(url); //从完整路径名中解析出文件名称，例如：/home/test/abc.txt,解析完成后为abc.txt
        printf(&quot;filename = %s0, filename);
        //设置打印参数
        kdk_printer_set_options(2, &quot;A4&quot;, &quot;lrtb&quot;, &quot;two-sided-long-edge&quot;);
        //下载
        res = kdk_printer_print_download_remote_file(url, filename);
        printf(&quot;[%s] res = %d0, __FUNCTION__, res);
        printf(&quot;[%s] filepath = %s0, __FUNCTION__, filename);
        //打印
        int job_id = kdk_printer_print_local_file(printers[index], filename);
        if (job_id == 0)
        {   
            //打印失败
            printf(&quot;[%s] create print job fail0, __FUNCTION__);
        }
        else
        {
            //打印成功，等待一会获取任务状态
            sleep(10);
            int status = kdk_printer_get_job_status(printers[index], job_id);
        }
        index++;
        free(filename);
    }
    kdk_printer_freeall(printers);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_printer_get_list</b>(), <b>kdk_printer_get_available_list</b>(), <b>kdk_printer_set_options</b>(), <b>kdk_printer_print_download_remote_file</b>(), <b>kdk_printer_print_local_file</b>(), <b>kdk_printer_cancel_all_jobs</b>(), <b>kdk_printer_get_status</b>(), <b>kdk_printer_get_filename</b>() and <b>kdk_printer_freeall</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_printer_get_list</b>(3), <b>kdk_printer_get_available_list</b>(3), <b>kdk_printer_set_options</b>(3), <b>kdk_printer_print_download_remote_file</b>(3), <b>kdk_printer_print_local_file</b>(3), <b>kdk_printer_cancel_all_jobs</b>(3), <b>kdk_printer_get_status</b>(3), <b>kdk_printer_get_filename</b>(3) and <b>kdk_printer_freeall</b>(3).</p>
