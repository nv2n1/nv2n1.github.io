---
title: "kylin-process-manager-cleaner(1)"
name: "kylin-process-manager-cleaner"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kylin-process-manager-cleaner/"
description: "kylin-process-manager-cleaner – Kylin 进程管理系统的清理工具"
---

<p>kylin-process-manager-cleaner – Kylin 进程管理系统的清理工具</p>
 <h2>SYNOPSIS</h2>
<pre><code>kylin-process-manager-cleaner [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>kylin-process-manager-cleaner</b> 是 Kylin 操作系统进程管理套件的一部分，主要用于清理系统中残留的进程相关数据，包括： - 已终止进程的临时文件 - 无效的进程状态记录 - 过时的资源锁定文件 - 进程崩溃后遗留的僵尸进程信息</p>
<p>该工具通常由进程管理守护进程自动调用，也可手动执行以维护系统清洁和资源释放。</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --all</b></dt> 
<dd>执行全面清理，包括所有类型的残留数据（默认行为）</dd> 
<dt><b>-t, --temp</b></dt> 
<dd>仅清理临时文件（/var/run/kylin-process-manager/ 下的过期文件）</dd> 
<dt><b>-l, --locks</b></dt> 
<dd>仅清理无效的资源锁定文件</dd> 
<dt><b>-f, --force</b></dt> 
<dd>强制清理，不提示确认（适用于脚本自动化调用）</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>静默模式，不输出清理过程信息（仅返回结果状态）</dd> 
<dt><b>-h, --help</b></dt> 
<dd>显示本帮助信息并退出</dd> 
<dt><b>-v, --version</b></dt> 
<dd>显示版本信息并退出  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>执行全面系统清理（带确认提示）：</dt> 
<dd><b>kylin-process-manager-cleaner</b></dd> 
<dt>强制清理所有残留数据且不输出信息：</dt> 
<dd><b>kylin-process-manager-cleaner -f -q</b></dd> 
<dt>仅清理临时文件：</dt> 
<dd><b>kylin-process-manager-cleaner -t</b></dd> 
<dt>查看版本信息：</dt> 
<dd><b>kylin-process-manager-cleaner -v</b>  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/var/run/kylin-process-manager/</dt> 
<dd>存储进程管理临时文件的目录</dd> 
<dt>/var/lib/kylin-process-manager/locks/</dt> 
<dd>资源锁定文件存储目录</dd> 
<dt>/var/log/kylin-process-manager/cleaner.log</dt> 
<dd>清理操作的日志文件  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kylin-process-manager</b>(1), <b>kylin-process-manager-daemon</b>(1), <b>kylin-process-resource-manager-daemon</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Kylin 操作系统开发团队</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Kylin OS. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
