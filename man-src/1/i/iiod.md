---
title: "iiod(1)"
name: "iiod"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iiod/"
description: "iiod – IIO Daemon"
---

<p>iiod – IIO Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>iiod [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>iiod</b> is a server built on top of Libiio which can share a Libiio context across the network, USB, or a UART link.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display the version of this program.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Use alternative (incompatible) debug interface.</dd> 
<dt><b>-D, --demux</b></dt> 
<dd>Demux channels directly on the server.</dd> 
<dt><b>-i, --interactive</b></dt> 
<dd>Run iiod in the controlling terminal.</dd> 
<dt><b>-a, --aio</b></dt> 
<dd>Use asynchronous I/O.</dd> 
<dt><b>-F, --ffs &lt;arg&gt;</b></dt> 
<dd>Use the given FunctionFS mountpoint to serve over USB.</dd> 
<dt><b>-n, --nb-pipes &lt;arg&gt;</b></dt> 
<dd>Specify the number of USB pipes (ep couples) to use.</dd> 
<dt><b>-s, --serial &lt;arg&gt;</b></dt> 
<dd>Run iiod on the specified UART.</dd> 
<dt><b>-p, --port &lt;arg&gt;</b></dt> 
<dd>Port to listen on (default = 30431). Using --port 0 will pick an ephemeral port (dynamic / unused in the range between 32768–60999).</dd> 
<dt><b>-u, --uri</b></dt> 
<dd>The Uniform Resource Identifier <i>(uri)</i> for connecting to devices, can be one of:</dd>
</dl> <dl> 
<dt>ip:[address]</dt> 
<dd>network address, either numeric (192.168.0.1) or network hostname</dd> 
<dt>ip:</dt> 
<dd>blank, if compiled with zeroconf support, will find an IIO device on network</dd> 
<dt>usb:[device:port:instance]</dt> 
<dd>normally returned from <b>iio_info -S</b></dd> 
<dt>serial:[port],[baud],[settings]</dt> 
<dd>which are controlled, and need to match the iiod (or tinyiiod) on the other end of the serial port.</dd>
</dl> <dl> 
<dt>[port]</dt> 
<dd>is something like '/dev/ttyUSB0' on Linux, and 'COM4' on Windows.</dd> 
<dt>[baud]</dt> 
<dd>is is normally one of 110, 300, 600, 1200, 2400, 4800, 9600, 14400, 19200, 38400, 57600, 115200 [default], 128000 or 256000, but can vary system to system.</dd> 
<dt>[settings]</dt> 
<dd>would normally be configured as '8n1' this is controlled by:</dd>
</dl> <dl> 
<dt>data_bits:</dt> 
<dd>(5, 6, 7, 8 [default], or 9)</dd> 
<dt>parity_bits:</dt> 
<dd>('n' none [default], 'o' odd, 'e' even, 'm' mark, or 's' space)</dd> 
<dt>stop_bits:</dt> 
<dd>(1 [default, or 2)</dd> 
<dt>flow_control:</dt> 
<dd>('0' none [default], 'x' Xon Xoff, 'r' RTSCTS, or 'd' DTRDSR)</dd>
</dl> <dl> 
<dt>local:</dt> 
<dd>with no address part. This is the default.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>If the specified device is not found, a non-zero exit code is returned.</p>
