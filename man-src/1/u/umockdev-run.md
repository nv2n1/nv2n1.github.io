---
title: "umockdev-run(1)"
name: "umockdev-run"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umockdev-run/"
description: "umockdev-run – Run a program under an umockdev testbed"
---

<p>umockdev-run – Run a program under an umockdev testbed</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
<dt>umockdev-run [OPTION???]</dt> 
<dd><b>--</b> program [args..]</dd>
</dl>
<p>Run a program under an umockdev testbed.</p> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-d</b>, <b>--device</b>=<i>filename</i></dt> 
<dd>Load an umockdev-record device description into the testbed. Can be specified multiple times.</dd> 
<dt><b>-i</b>, <b>--ioctl</b>=<i>devname=ioctlfilename</i></dt> 
<dd>Load an umockdev-record ioctl dump into the testbed. Can be specified multiple times.</dd> 
<dt><b>-p</b>, <b>--pcap</b>=<i>sysfs=pcapfilename</i></dt> 
<dd>Load an pcap/pcapng USB dump into the testbed. Can be specified multiple times.</dd> 
<dt><b>-s</b>, <b>--script</b>=<i>devname=scriptfilename</i></dt> 
<dd>Load an umockdev-record script into the testbed. Can be specified multiple times.</dd> 
<dt><b>-u</b>, <b>--unix-stream</b>=<i>socket_path=scriptfilename</i></dt> 
<dd>Load an umockdev-record script for a mocked Unix stream socket. Can be specified multiple times.</dd> 
<dt><b>-e</b>, <b>--evemu-events</b>=<i>devname=eventsfilename</i></dt> 
<dd>Load an evemu .events file into the testbed. Can be specified multiple times.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit</dd>
</dl>
