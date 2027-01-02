---
title: "kylin-process-resource-manager-daemon(1)"
name: "kylin-process-resource-manager-daemon"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kylin-process-resource-manager-daemon/"
description: "kylin-process-manager-daemon – Kylin 资源管理守护进程"
---

<p>kylin-process-manager-daemon – Kylin 资源管理守护进程</p>
 <h2>SYNOPSIS</h2>
<pre><code>kylin-process-manager-daemon [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>kylin-process-manager-daemon 是 Kylin 操作系统的资源管理核心守护进程，负责监控和管理系统进程的资源使用情况，包括 CPU、内存、I/O 等资源的分配与限制。</p>
<p>该守护进程通常在系统启动时自动运行，通过与其他进程管理工具（如 cpulimit_fork、kylin-process-manager-cleaner 等）协同工作，实现对系统资源的动态调控，确保系统稳定高效运行。</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>显示帮助信息并退出  </dd> 
<dt><b>-v, --version</b></dt> 
<dd>显示版本信息并退出  </dd> 
<dt><b>-d, --debug</b></dt> 
<dd>启用调试模式，输出详细运行日志  </dd> 
<dt><b>-c, --config FILE</b></dt> 
<dd>指定配置文件路径（默认：/etc/kylin/process-manager.conf）  </dd> 
<dt><b>-l, --log FILE</b></dt> 
<dd>指定日志文件路径（默认：/var/log/kylin-process-manager/daemon.log）  </dd> 
<dt><b>-p, --pid-file FILE</b></dt> 
<dd>指定 PID 文件路径（默认：/var/run/kylin-process-manager/daemon.pid）  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>启动守护进程并加载默认配置：</dt> 
<dd>kylin-process-manager-daemon  </dd> 
<dt>启用调试模式并指定自定义日志文件：</dt> 
<dd>kylin-process-manager-daemon -d -l /tmp/daemon-debug.log  </dd> 
<dt>查看版本信息：</dt> 
<dd>kylin-process-manager-daemon -v  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/kylin/process-manager.conf</dt> 
<dd>默认配置文件  </dd> 
<dt>/var/log/kylin-process-manager/daemon.log</dt> 
<dd>默认日志文件  </dd> 
<dt>/var/run/kylin-process-manager/daemon.pid</dt> 
<dd>PID 文件  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kylin-process-manager</b>(1), <b>kylin-process-manager-cleaner</b>(1), <b>kylin-process-manager-thawer</b>(1), <b>cpulimit_fork</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Kylin 操作系统开发团队</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Kylin OS. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
