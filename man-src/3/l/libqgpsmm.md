---
title: "libqgpsmm(3)"
name: "libqgpsmm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libqgpsmm/"
description: "libgpsmm, libQgpsm – C++ and QT class wrappers for the GPS daemon"
---

<p>libgpsmm, libQgpsm – C++ and QT class wrappers for the GPS daemon</p> <h2>SYNOPSIS</h2>
<p>C++:</p><pre><code>#include &lt;libgpsmm&gt;
struct gps_data_t * open(char * host char * port)
struct gps_data_t * open(void)
struct gps_data_t * send(char * request)
struct gps_data_t * read(void)
struct gps_data_t * waiting(int)
struct gps_data_t * stream unsigned(int flags)</code></pre><h2>DESCRIPTION</h2>
<p><i>libgpsmm</i> and <i>libQgpsmm</i> are mere wrappers over <i>libgps</i>. The important difference between the libraries is that <i>libgpsmm</i> is targeted at C++ applications and contained in <i>libgps</i>, while <i>libQgpsmm</i> is platform independent by using <i>QTcpSocket</i> to connect to <i>gpsd</i> and shipped as an additional library due to the necessary linking to QT. Method names are the same as the analogue C functions. For a detailed description of the functions please read <a href="/docs/linux/man/3-libgps/">libgps</a>(3). open() must be called after class constructor and before any other method (open()` is not inside the constructor since it may fail, however constructors have no return value). The analogue of the C function gps_close() is in the destructor.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/3-libgps/">libgps</a></b>(3)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Alfredo Pironti</p>
