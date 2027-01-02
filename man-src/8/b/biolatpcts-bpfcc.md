---
title: "biolatpcts-bpfcc(8)"
name: "biolatpcts-bpfcc"
section: "8"
letter: "b"
url: "/docs/linux/man/8-biolatpcts-bpfcc/"
description: "biolatpcts – Monitor IO latency distribution of a block device."
---

<p>biolatpcts – Monitor IO latency distribution of a block device.</p> <h2>SYNOPSIS</h2>
<pre><code>biolatpcts [-h] [-i INTERVAL] [-w which] [-p PCT,...] [-j] [-v] DEV</code></pre><h2>DESCRIPTION</h2>
<p>biolatpcts traces block device I/O (disk I/O) of the specified device, and calculates and prints the completion latency distribution percentiles per IO type periodically. Example:</p>
<p> <br/> # biolatpcts /dev/nvme0n1 <br/> nvme0n1 p1 p5 p10 p16 p25 p50 p75 p84 p90 p95 p99 p100 <br/> read 95us 175us 305us 515us 895us 985us 995us 1.5ms 2.5ms 3.5ms 4.5ms 10ms <br/> write 5us 5us 5us 15us 25us 135us 765us 855us 885us 895us 965us 1.5ms <br/> discard 5us 5us 5us 5us 135us 145us 165us 205us 385us 875us 1.5ms 2.5ms <br/> flush 5us 5us 5us 5us 5us 5us 5us 5us 5us 1.5ms 4.5ms 5.5ms <br/> [...]</p>
<p>biolatpcts prints a number of pre-set latency percentiles in tabular form every three seconds. The interval can be changed with the -i option.</p>
<p>The latency is measured between issue to the device and completion. The starting point can be changed with the -w option.</p>
<p>Any number of percentiles can be specified using the -p option. The input percentile string is used verbatim in the output to ease machine consumption.</p>
<p>-j option enables json output. The result for each interval is printed on a single line.</p>
<p>This tool works by tracing blk_account_io_done() with kprobe and bucketing the completion latencies into percpu arrays. It may need updating to match the changes to the function.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF, CONFIG_KPROBES and bcc.</p> <h2>OPTIONS</h2>
<p>-h Print usage message.</p>
<dl> 
<dt>-i INTERVAL, --interval INTERVAL</dt> 
<dd>Report interval. (default: 3)</dd> 
<dt>-w {from-rq-alloc,after-rq-alloc,on-device}, --which {from-rq-alloc,after-rq-alloc,on-device}</dt> 
<dd>Which latency to measure. (default: on-device)</dd> 
<dt>-p PCT,..., --pcts PCT,...</dt> 
<dd>Percentiles to calculate. (default: 1,5,10,16,25,50,75,84,90,95,99,100)</dd> 
<dt>-j, --json</dt> 
<dd>Output in json.</dd> 
<dt>-v, --verbose</dt> 
<dd>Enable debug output.</dd> 
<dt>DEV</dt> 
<dd>Target block device. /dev/DEVNAME, DEVNAME or MAJ:MIN.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Print sda's I/O latency percentiles every second</dt> 
<dd># <b>biolatpcts -i 1 sda</b></dd> 
<dt>Print nvme0n1's all-9 I/O latency percentiles in json every second</dt> 
<dd># <b>biolatpcts -p 99,99.9,99.99,99.999 -j -i 1 /dev/nvme0n1</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces kernel functions and maintains in-kernel per-cpu latency buckets, which are asynchronously copied to user-space. This method is very efficient, and the overhead for most storage I/O rates should be negligible. If you have an extremely high IOPS storage device, test and quantify the overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Tejun Heo</p> <h2>SEE ALSO</h2>
<p>biolatency(8), biosnoop(8)</p>
