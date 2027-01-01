---
title: "KySdkResource(3)"
name: "kysdkresource"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdkresource/"
description: "KySdkResource – 获取当前系统资源占用信息类"
---

<p>KySdkResource – 获取当前系统资源占用信息类</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkdbus.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>KySdkResource</b> 类用于获取系统资源占用信息，包括：</p> <ul> <li>物理内存总大小、使用率和使用量</li> <li>实际可用和空闲的物理内存大小</li> <li>所有应用申请的虚拟内存总量</li> <li>Swap 分区总大小、使用率和空闲大小</li> <li>CPU 瞬时使用率</li> <li>操作系统开机时长</li>
</ul> <p>该类继承自 <b>QObject</b>.</p> <h2>PUBLIC SLOTS</h2>
<p><b>double getMemTotalKiB () const</b></p> <p>获取系统中物理内存总大小。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>物理内存大小，KiB 为单位</dd>
</dl> <p><b>double getMemUsagePercent () const</b></p> <p>获取物理内存使用率。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>物理内存使用率</dd>
</dl> <p><b>double getMemUsageKiB () const</b></p> <p>获取物理内存使用大小，注意 Buffer/Cache 被计算为已使用内存。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>物理内存使用大小，KiB 为单位</dd>
</dl> <p><b>double getMemAvailableKiB () const</b></p> <p>获取实际可用的物理内存大小，该数值约等于 Free + Buffer + Cache。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>可用物理内存大小，KiB 为单位</dd>
</dl> <p><b>double getMemFreeKiB () const</b></p> <p>获取实际空闲的物理内存大小，注意 Buffer/Cache 被计算为已使用内存。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>空闲的物理内存大小，KiB 为单位</dd>
</dl> <p><b>double getMemVirtAllocKiB () const</b></p> <p>获取所有应用申请的虚拟内存总量。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>虚拟内存总申请量，KiB 为单位</dd>
</dl> <p><b>double getMemSwapTotalKiB () const</b></p> <p>获取系统中 Swap 分区总大小。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>Swap 分区大小，KiB 为单位</dd>
</dl> <p><b>double getMemSwapUsagePercent () const</b></p> <p>获取 Swap 分区使用率。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>Swap 分区使用率</dd>
</dl> <p><b>double getMemSwapUsageKiB () const</b></p> <p>获取 Swap 分区使用量。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>Swap 分区使用量，KiB 为单位</dd>
</dl> <p><b>double getMemSwapFreeKiB () const</b></p> <p>获取 Swap 分区空闲大小。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>Swap 分区空闲大小，KiB 为单位</dd>
</dl> <p><b>double getCpuCurrentUsage () const</b></p> <p>获取 CPU 瞬时使用率。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>CPU 瞬时使用率，该值 &lt; 1.00</dd>
</dl> <p><b>QString getUpTime () const</b></p> <p>获取操作系统开机时长。</p>
<p><b>返回值:</b></p> <dl> 
<dt><b>QString</b></dt> 
<dd>开机时长</dd>
</dl> <h2>MEMORY USAGE EXPLANATION</h2>
<p>Linux 系统内存使用说明：</p> <dl> 
<dt><b>MemTotal</b></dt> 
<dd>系统总内存大小</dd> 
<dt><b>MemFree</b></dt> 
<dd>完全空闲的内存</dd> 
<dt><b>MemAvailable</b></dt> 
<dd>实际可用的内存（MemFree + Buffers + Cached）</dd> 
<dt><b>Buffers/Cache</b></dt> 
<dd>内核缓冲区使用的内存</dd> 
<dt><b>Swap</b></dt> 
<dd>当物理内存不足时使用的磁盘空间</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<pre>#include &lt;kysdkdbus.h&gt;
#include &lt;QCoreApplication&gt;
#include &lt;QDebug&gt;
int main(int argc, char *argv[])
{
    QCoreApplication app(argc, argv);
    
    KySdkResource resource;
    
    // 获取内存信息
    double memTotal = resource.getMemTotalKiB();
    double memUsage = resource.getMemUsagePercent();
    double memAvailable = resource.getMemAvailableKiB();
    
    // 获取 CPU 使用率
    double cpuUsage = resource.getCpuCurrentUsage();
    
    // 获取系统运行时间
    QString uptime = resource.getUpTime();
    
    qDebug() &lt;&lt; &quot;内存总量:&quot; &lt;&lt; memTotal &lt;&lt; &quot;KiB&quot;;
    qDebug() &lt;&lt; &quot;内存使用率:&quot; &lt;&lt; (memUsage * 100) &lt;&lt; &quot;%&quot;;
    qDebug() &lt;&lt; &quot;可用内存:&quot; &lt;&lt; memAvailable &lt;&lt; &quot;KiB&quot;;
    qDebug() &lt;&lt; &quot;CPU 使用率:&quot; &lt;&lt; (cpuUsage * 100) &lt;&lt; &quot;%&quot;;
    qDebug() &lt;&lt; &quot;系统运行时间:&quot; &lt;&lt; uptime;
    
    return 0;
}</pre> <h2>NOTES</h2>
<ul> <li>所有内存大小单位均为 KiB (1024 bytes)</li> <li>CPU 使用率返回值为 0.0 到 1.0 之间的小数</li> <li>内存使用率计算时 Buffer/Cache 被计入已使用内存</li> <li>MemAvailable 是实际可用的内存估算值</li>
</ul> <h2>SEE ALSO</h2>
<p><b>QObject</b>(3qt5), <b>D-Bus</b>(1), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/1-free/">free</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Generated automatically by Doxygen for kysdkdbus.h from the source code.</p>
