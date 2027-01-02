---
title: "hal_port(3)"
name: "hal_port"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_port/"
description: "hal_port – a HAL pin type that acts as an asynchronous one way byte stream"
---

<p>hal_port – a HAL pin type that acts as an asynchronous one way byte stream</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hal.h&gt;
bool hal_port_read(hal_port_t port, char* dest, unsigned count);
bool hal_port_peek(hal_port_t port, char* dest, unsigned count);
bool hal_port_peek_commit(hal_port_t port, unsigned count);
unsigned hal_port_readable(hal_port_t port);
void hal_port_clear(hal_port_t port);
bool hal_port_write(hal_port_t port, const char* src, unsigned count);
unsigned hal_port_writable(hal_port_t port);
unsigned hal_port_buffer_size(hal_port_t port);</code></pre><p>#ifdef ULAPI void hal_port_wait_readable(hal_port_t **port, unsigned count, sig_atomic_t *stop); void hal_port_wait_writable(hal_port_t **port, unsigned count, sig_atomic_t *stop); #endif</p><h2>DESCRIPTION</h2>
<p>A HAL port pin is a HAL pin that acts as a one way byte oriented data stream in real-time. An output port on any component may be connected to an input port on any other component via a signal. Data written on the output pin becomes accessible to the input pin. A HAL port signal may link only a single writer and a single reader.</p>
<p>A port also buffers data. Users should determine the proper buffer size based upon their intended application.</p>

 <h3><b>hal_port_read</b></h3>
<p>Reads count bytes from the port into destination buffer dest. hal_port_read will read <i>count</i> bytes if and only if <i>count</i> bytes are available for reading and otherwise it will leave the port unaffected. Returns true if count bytes were read and false otherwise. This function should only be called by the component that owns the IN PORT pin.</p>

 <h3><b>hal_port_peek</b></h3>
<p>Behaves the same as hal_port_read, however it does not consume bytes from the HAL port. Repeated calls to hal_port_peek will return the same data. Returns true if count bytes were read and false otherwise. This function should only be called by the component that owns the IN PORT pin.</p>

 <h3><b>hal_port_peek_commit</b></h3>
<p>Advances the read position in the port buffer by count bytes. A hal_port_peek followed by a hal_port_peek_commit would function equivalently to hal_port_read given the same count value. Returns true if count readable bytes were skipped and are no longer accessible and false if no bytes wer skipped. This function should only be called by the component that owns the IN PORT pin.</p>

 <h3><b>hal_port_readable</b></h3>
<p>Returns the number of bytes available for reading from port. It is safe to call this function from any component.</p>
 <h3><b>hal_port_clear</b></h3>
<p>Emptys a given port of all data. hal_port_clear should only be called by the component that owns the IN PORT pin.</p>
 <h3><b>hal_port_write</b></h3>
<p>Writes count bytes from src into the port. Returns true if count bytes were written and false otherwise. This function should only be called by the component that owns the OUT PORT pin.</p>
 <h3><b>hal_port_writable</b></h3>
<p>Returns the number of bytes that can be written into the port. It is safe to call this function from any component.</p>
 <h3><b>hal_port_buffer_size</b></h3>
<p>Returns the maximum number of bytes that a port can buffer. It is safe to call this function from any component.</p>
 <h3><b>hal_port_wait_readable</b></h3>
<p>Waits until the port has count bytes or more available for reading or the stop flag is set.</p>
 <h3><b>hal_port_wait_writable</b></h3>
<p>Waits until the port has count bytes or more available for writing or the stop flag is set.</p>

 <h2>ARGUMENTS</h2>
<dl> 
<dt><b>hal_port_t</b></dt> 
<dd>A handle to a port object. Created by hal_pin_new  </dd> 
<dt><b>dest</b></dt> 
<dd>An array of bytes that hal_port_read and hal_port_peek will copy data into. This must be allocated by the caller and be at least count bytes long.  </dd> 
<dt><b>count</b></dt> 
<dd>The number of bytes that hal_port_read, hal_port_peek, and hal_port_write will copy in to dest or out from src  </dd> 
<dt><b>src</b></dt> 
<dd>An array of bytes that hal_port_write will copy data from into the port buffer. This must be of size count bytes or larger.  </dd> 
<dt><b>stop</b></dt> 
<dd>A pointer to a value which is monitored while waiting. If it is nonzero, the wait operation returns early. This allows a wait call to be safely terminated in the case of a signal.  </dd>
</dl> <h2>SAMPLE CODE</h2>
<p>In the source tree under <br/> src/hal/components/raster.comp is a realtime component intended for laser control. <br/> src/tests/raster is a test program that also programs the raster component from python.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p><b>hal_port_read</b>, <b>hal_port_peek</b>, <b>hal_port_peek_commit</b>, <b>hal_port_readable</b>, <b>hal_port_clear</b>, <b>hal_port_write</b>, <b>hal_port_writable</b>, <b>hal_port_buffer_size</b> may be called from realtime code.</p>
<p><b>hal_port_wait_writable</b>, <b>hal_port_wait_readable</b> may be called from ULAPI code.</p>

 <h2>SEE ALSO</h2>
<p><b>raster</b>(9),</p>
