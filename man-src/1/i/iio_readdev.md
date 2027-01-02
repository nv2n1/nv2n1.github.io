---
title: "iio_readdev(1)"
name: "iio_readdev"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iio_readdev/"
description: "iio_readdev – read buffers from an IIO device"
---

<p>iio_readdev – read buffers from an IIO device</p> <h2>SYNOPSIS</h2>
<pre><code>iio_readdev [ options ] [-n &lt;hostname&gt;] [-t &lt;trigger&gt;] [-T &lt;timeout-ms&gt;] [-b &lt;buffer-size&gt;] [-s &lt;samples&gt;] &lt;iio_device&gt; [&lt;channel&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>iio_reg</b> is a utility for reading buffers from connected IIO devices, and sending resutls to standard out.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Tells <i>iio_readdev</i> to display some help, and then quit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Prints the version information for this particular copy of <i>iio_readdev</i> and the version of the libiio library it is using. This is useful for knowing if the version of the library and <i>iio_readdev</i> on your system are up to date. This is also useful when reporting bugs.</dd> 
<dt><b>-S, --scan [backends]</b></dt> 
<dd>Scan for available IIO contexts, optional arg of specific backend(s) 'ip', 'usb' or 'ip:usb'. Specific options for USB include Vendor ID, Product ID to limit scanning to specific devices 'usb=0456,b673'. vid,pid are hexadecimal numbers (no prefix needed), &quot;*&quot; (match any for pid only) If no argument is given, it checks all that are available.</dd> 
<dt><b>-t --trigger</b></dt> 
<dd>Use the specified trigger, if needed on the specified channel</dd> 
<dt><b>-b --buffer-size</b></dt> 
<dd>Size of the capture buffer. Default is 256.</dd> 
<dt><b>-s --samples</b></dt> 
<dd>Number of samples (not bytes) to capture, 0 = infinite. Default is 0.</dd> 
<dt><b>-T --timeout</b></dt> 
<dd>Buffer timeout in milliseconds. 0 = no timeout. Default is 0.</dd> 
<dt><b>-u, --uri</b></dt> 
<dd>The Uniform Resource Identifier <i>(uri)</i> for connecting to devices, can be one of:</dd>
</dl> <dl> 
<dt>ip:[address]</dt> 
<dd>network address, either numeric (192.168.0.1) or network hostname</dd> 
<dt>ip:</dt> 
<dd>blank, if compiled with zeroconf support, will find an IIO device on network</dd> 
<dt>usb:[device:port:instance]</dt> 
<dd>normally returned from <b>iio_readdev -S</b></dd> 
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
<dd>with no address part.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>If the specified device is not found, a non-zero exit code is returned.</p>
 <h2>USAGE</h2>
<p>You use iio_readdev in the same way you use many of the other libiio utilities. You should specify a IIO device, and the specific channel to read. Since this is a read, channels must be input. If no channel is provided, iio_readdev will read from all input channels. If no device is provided, iio_readdev will print a few examples:</p>
<p><b>iio_readdev -a</b>
<br/>
Using auto-detected IIO context at URI &quot;usb:3.10.5&quot;
<br/>
Example : iio_readdev -u usb:3.10.5 -b 256 -s 1024 cf-ad9361-lpc voltage0
<br/>
Example : iio_readdev -u usb:3.10.5 -b 256 -s 1024 cf-ad9361-lpc voltage1
<br/>
Example : iio_readdev -u usb:3.10.5 -b 256 -s 1024 cf-ad9361-lpc voltage2
<br/>
Example : iio_readdev -u usb:3.10.5 -b 256 -s 1024 cf-ad9361-lpc voltage3
<br/>
Example : iio_readdev -u usb:3.10.5 -b 256 -s 1024 cf-ad9361-lpc</p>
<p>This captures 1024 samples of I and Q data from the USB attached AD9361, and stores it (as raw binary) into the file samples.dat</p>
<p><b>iio_readdev -a -s 1024 cf-ad9361-lpc voltage0 voltage1 &gt; samples.dat</b></p>
<p>And plots the data with gnuplot.</p>
<p><b>gnuplot -e &quot;set term png; set output 'sample.png'; plot 'sample.dat' binary format='%short%short' using 1 with lines, 'sample.dat' binary format='%short%short' using 2 with lines;&quot;</b></p>
 <h2>SEE ALSO</h2>
<p><b>iio_attr</b>(1), <b>iio_info</b>(1), <b>iio_readdev</b>(1), <b>iio_reg</b>(1), <b>iio_writedev</b>(1), <b>libiio</b>(3)</p>
<p>libiio home page: <b>https://wiki.analog.com/resources/tools-software/linux-software/libiio</b></p>
<p>libiio code: <b>https://github.com/analogdevicesinc/libiio</b></p>
<p>Doxygen for libiio <b>https://analogdevicesinc.github.io/libiio/</b></p> <h2>BUGS</h2>
<p>All bugs are tracked at: <b>https://github.com/analogdevicesinc/libiio/issues</b></p>
