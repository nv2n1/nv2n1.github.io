---
title: "iio_attr(1)"
name: "iio_attr"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iio_attr/"
description: "iio_attr – list IIO devices, and read/write device attributes"
---

<p>iio_attr – list IIO devices, and read/write device attributes</p> <h2>SYNOPSIS</h2>
<pre><code>iio_attr [ options ] -d [device] [attr] [value]
iio_attr [ options ] -c [device] [channel] [attr] [value]
iio_attr [ options ] -D [device] [attr] [value]
iio_attr [ options ] -C [attr]
iio_attr -S &lt;arg&gt;
iio_attr -h</code></pre><h2>DESCRIPTION</h2>
<p><b>iio_attr</b> is a utility for displaying information about local or remote IIO devices. By providing an optional value, <b>iio_attr</b> will attempt to write the new value to the attribute.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt>The iio_attr utility has a few main options, which control what the main utility of the application is.</dt> 
 
<dt><b>-d, --device-attr</b></dt> 
<dd>Read and Write IIO device attributes</dd> 
<dt><b>-c --channel-attr</b></dt> 
<dd>Read and Write IIO channel attributes</dd> 
<dt><b>-B --buffer-attr</b></dt> 
<dd>Read and Write IIO Buffer attributes</dd> 
<dt><b>-C --context-attr</b></dt> 
<dd>Read and Write IIO Context attributes</dd> 
<dt><b>-D --debug-attr</b></dt> 
<dd>Read and Write IIO Debug attributes</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Tells <i>iio_attr</i> to display some help, and then quit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Prints the version information for this particular copy of <i>iio_attr</i> and the version of the libiio library it is using. This is useful for knowing if the version of the library and <i>iio_attr</i> on your system are up to date. This is also useful when reporting bugs.</dd> 
<dt><b>-S, --scan [backends]</b></dt> 
<dd>Scan for available IIO contexts, optional arg of specific backend(s) 'ip', 'usb' or 'ip:usb'. Specific options for USB include Vendor ID, Product ID to limit scanning to specific devices 'usb=0456,b673'. vid,pid are hexadecimal numbers (no prefix needed), &quot;*&quot; (match any for pid only) If no argument is given, it checks all that are available.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --uri</b></dt> 
<dd>The Uniform Resource Identifier <i>(uri)</i> for connecting to devices, can be one of:</dd>
</dl> <dl> 
<dt>ip:[address]</dt> 
<dd>network address, either numeric (192.168.0.1) or network hostname</dd> 
<dt>ip:</dt> 
<dd>blank, if compiled with zeroconf support, will find an IIO device on network</dd> 
<dt>usb:[device:port:instance]</dt> 
<dd>normally returned from <b>iio_attr -S</b></dd> 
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
</dl> <dl> 
<dt><b>-i, --input-channel</b></dt> 
<dd>Filters channels by input channels only</dd> 
<dt><b>-o, --output-channel</b></dt> 
<dd>Filters channels by output channels only</dd> 
<dt><b>-s, --scan-channel</b></dt> 
<dd>Filters channels by scan channels only</dd> 
<dt><b>-I, --ignore-case</b></dt> 
<dd>When pattern matching devices, channels or attributes, ignore case</dd> 
<dt><b>-g, --generate-code &lt;arg&gt;</b></dt> 
<dd>Generate small C or python snippets that emulate what you are doing on the command line. Argument is a file name 'foo.c' or 'foo.py'</dd>
</dl> <h2>RETURN VALUE</h2>
<p>If the specified device is not found, a non-zero exit code is returned.</p>
 <h2>SEE ALSO</h2>
<p><b>iio_attr</b>(1), <b>iio_info</b>(1), <b>iio_readdev</b>(1), <b>iio_reg</b>(1), <b>iio_writedev</b>(1), <b>libiio</b>(3)</p>
<p>libiio home page: <b>https://wiki.analog.com/resources/tools-software/linux-software/libiio</b></p>
<p>libiio code: <b>https://github.com/analogdevicesinc/libiio</b></p>
<p>Doxygen for libiio <b>https://analogdevicesinc.github.io/libiio/</b></p> <h2>BUGS</h2>
<p>All bugs are tracked at: <b>https://github.com/analogdevicesinc/libiio/issues</b></p>
