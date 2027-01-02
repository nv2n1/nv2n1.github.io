---
title: "iiod(8)"
name: "iiod"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iiod/"
description: "iiod – Linux Industrial I/O Subsystem daemon"
---

<p>iiod – Linux Industrial I/O Subsystem daemon</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>iiod [OPTIONS ...]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help and quit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display the version of this program.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Use alternative (incompatible) debug interface.</dd> 
<dt><b>-D</b>, <b>--demux</b></dt> 
<dd>Demux channels directly on the server.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Run iiod in the controlling terminal.</dd> 
<dt><b>-a</b>, <b>--aio</b></dt> 
<dd>Use asynchronous I/O.</dd> 
<dt><b>-F</b>, <b>--ffs</b></dt> 
<dd>Use the given FunctionFS mountpoint to serve over USB</dd> 
<dt><b>-n</b>, <b>--nb-pipes</b></dt> 
<dd>Specify the number of USB pipes (ep couples) to use</dd>
</dl> <h2>SEE ALSO</h2>
<p>iio_adi_xflow_check(1) <a href="/docs/linux/man/1-iio_attr/">iio_attr</a>(1) <a href="/docs/linux/man/1-iio_genxml/">iio_genxml</a>(1) <a href="/docs/linux/man/1-iio_info/">iio_info</a>(1) <a href="/docs/linux/man/1-iio_readdev/">iio_readdev</a>(1) <a href="/docs/linux/man/1-iio_reg/">iio_reg</a>(1)</p>
<p>https://wiki.analog.com/software/linux/docs/iio/iio</p>
<p>https://wiki.analog.com/resources/tools-software/linux-software/libiio</p>
