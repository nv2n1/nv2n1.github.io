---
title: "hal_stream(3)"
name: "hal_stream"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_stream/"
description: "hal_stream – non-blocking realtime streams"
---

<p>hal_stream – non-blocking realtime streams</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hal.h&gt;
int hal_stream_create(hal_stream_t *stream, int comp_id, int key, int depth, const char *typestring);
void hal_stream_destroy(hal_stream_t *stream);
int hal_stream_attach(hal_stream_t *stream, int comp_id, int key, const char *typestring);
int hal_stream_detach(hal_stream_t *stream);
int hal_stream_element_count(hal_stream_t *stream);
hal_type_t hal_stream_element_type(hal_stream_t *stream, int idx);
int hal_stream_depth(hal_stream_t *stream);
int hal_stream_maxdepth(hal_stream_t *stream);
int hal_stream_num_underruns(hal_stream_t *stream);
int hal_stream_num_overruns(hal_stream_t *stream);
int hal_stream_read(hal_stream_t *stream, union hal_stream_data *buf, unsigned *sampleno);
bool hal_stream_readable(hal_stream_t *stream);
int hal_stream_write(hal_stream_t *stream, union hal_stream_data *buf);
bool hal_stream_writable(hal_stream_t *stream);</code></pre><p>#ifdef ULAPI void hal_stream_wait_writable(hal_stream_t *stream, sig_atomic_t *stop); void hal_stream_wait_readable(hal_stream_t *stream, sig_atomic_t *stop); #endif</p><h2>DESCRIPTION</h2>
<p>A HAL stream provides a limited ability for two components to communicate data which does not fit within the model of HAL pins. A reader and a writer must agree on a <i>key</i> (32-bit integer identifier) and a data structure specified by <i>typestring.</i> They must also agree which component (the first one loaded) will <b>hal_stream_create</b> the stream, and which component (the second one loaded) will <b>hal_stream_attach</b> to the already-created stream.</p>
<p>The non-realtime part can be <b>halstreamer</b> or <b>halsampler</b>. In the case of <b>halstreamer</b> the key is 0x48535430 plus the channel number. In the case of <b>halsampler</b> the key is 0x48534130 plus the channel number.</p>
 <h3><b>hal_stream_create</b></h3>
<p>Create the given stream, initializing the <i>stream</i> which is passed by reference. It is an undiagnosed error if a stream has already been created with the same <i>key</i>.</p>
 <h3><b>hal_stream_destroy</b></h3>
<p>Destroy the given stream. It is an undiagnosed error if the stream is still attached by another component. It is an undiagnosed error if the stream was attached with <b>hal_stream_attach</b> rather than created with <b>hal_stream_create</b>. It is an undiagnosed error if the call to <b>hal_stream_destroy</b> is omitted.</p>
 <h3><b>hal_stream_attach</b></h3>
<p>Attach the given stream, which was already created by <b>hal_stream_create</b>. If the typestring is specified, this call fails if it does not match the typestring the stream was created with. If the typestring argument is NULL, then any typestring is accepted.</p>
 <h3><b>hal_stream_detach</b></h3>
<p>Detach the given stream. It is an undiagnosed error if the stream was created with <b>hal_stream_create</b> rather than attached with <b>hal_stream_attach</b>. It is an undiagnosed error if the call to <b>hal_stream_detach</b> is omitted.</p>
 <h3><b>hal_stream_element_count</b></h3>
<p>Returns the number of pins.</p>
 <h3><b>hal_stream_element_type</b></h3>
<p>Returns the type of the given pin number.</p>
 <h3><b>hal_stream_readable</b></h3>
<p>Returns true if the stream has at least one sample to read</p> <h3><b>hal_stream_read</b></h3>
<p>If the stream has one sample to read, stores it in buf.</p> <h3><b>hal_stream_writable</b></h3>
<p>Returns true if the stream has room for at least one sample to be written.</p> <h3><b>hal_stream_depth</b></h3>
<p>Returns the number of samples waiting to be read.</p> <h3><b>hal_stream_maxdepth</b></h3>
<p>Returns the <b>depth</b> argument that the stream was created with.</p> <h3><b>hal_stream_num_overruns</b></h3>
<p>Returns a number which is incremented each time <b>hal_stream_write</b> is called without space available.</p> <h3><b>hal_stream_num_underruns</b></h3>
<p>Returns a number which is incremented each time <b>hal_stream_read</b> is called without a sample available.</p>
 <h3><b>hal_stream_wait_readable</b></h3>
<p>Waits until the stream is readable or the stop flag is set.</p>
 <h3><b>hal_stream_wait_writable</b></h3>
<p>Waits until the stream is writable or the stop flag is set.</p>
 <h3><b>hal_stream_read</b></h3>
<p>Reads a record from stream. If successful, it is stored in the given buffer. Optionally, the sample number can be retrieved. If no sample is available, <i>num_underruns</i> is incremented. It is an undetected error if more than one component or real-time function calls <b>hal_stream_read</b> concurrently.</p>
 <h3><b>hal_stream_write</b></h3>
<p>Writes a record to the stream. If successful, it copied from the given buffer. If no room is available, <i>num_overruns</i> is incremented. In either case, the internal <i>sampleno</i> value is incremented. <br/> It is an undetected error if more than one component or real-time function calls <b>hal_stream_write</b> concurrently.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>A pointer to a stream object. In the case of <b>hal_stream_create</b> and <b>hal_stream_attach</b> this is an uninitialized stream; in other cases, it must be a stream created or attached by an earlier call and not yet detached or destroyed.  </dd> 
<dt><i>hal_id</i></dt> 
<dd>An HAL component identifier returned by an earlier call to <b>hal_init</b>.  </dd> 
<dt><i>key</i></dt> 
<dd>The key for the shared memory segment.  </dd> 
<dt><i>depth</i></dt> 
<dd>The number of samples that can be unread before any samples are lost (overrun)  </dd> 
<dt><i>typestring</i></dt> 
<dd>A typestring is a case-insensitive string which consists of one or more of the following type characters:</dd>
</dl> <dl> 
<dt>B</dt> 
<dd>for bool / hal_bit_t</dd> 
<dt>S</dt> 
<dd>for int32_t / hal_s32_t</dd> 
<dt>U</dt> 
<dd>for uint32_t / hal_u32_t</dd> 
<dt>F</dt> 
<dd>for real_t / hal_float_t</dd>
</dl> <p>A typestring is limited to 16 characters.</p>
<dl> 
<dt><i>buf</i></dt> 
<dd>A buffer big enough to hold all the data in one sample.  </dd> 
<dt><i>sampleno</i></dt> 
<dd>If non-NULL, the last sample number is stored here. Gaps in this sequence indicate that an overrun occurred between the previous read and this one. May be NULL, in which case the sample number is not retrieved.  </dd> 
<dt><i>stop</i></dt> 
<dd>A pointer to a value which is monitored while waiting. If it is nonzero, the wait operation returns early. This allows a wait call to be safely terminated in the case of a signal.  </dd>
</dl> <h2>SAMPLE CODE</h2>
<p>In the source tree under <i>src/hal/components</i>, <b>sampler.c</b> and <b>streamer.c</b> are realtime components that read and write HAL streams.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p><b>hal_stream_read</b>, <b>hal_stream_readable</b>, <b>hal_stream_write</b>, <b>hal_stream_writable</b>, <b>hal_stream_element_count</b>, <b>hal_tream_pin_type</b>, <b>hal_stream_depth</b>, <b>hal_stream_maxdepth</b>, <b>hal_stream_num_underruns</b>, <b>hal_stream_number_overruns</b> may be called from realtime code.</p>
<p><b>hal_stream_wait_writable</b>, <b>hal_stream_wait_writable</b> may be called from ULAPI code.</p>
<p>Other functions may be called in any context, including realtime contexts.</p> <h2>RETURN VALUE</h2>
<p><b>hal_stream_create</b> , <b>hal_stream_attach</b> , <b>hal_stream_read</b> , <b>hal_stream_write</b> , <b>hal_stream_detach</b> and <b>hal_stream_destroy</b> return an RTAPI status code. Other functions' return values are explained above.</p>
 <h2>BUGS</h2>
<p>The memory overhead of a stream can be large. Each element in a record uses 8 bytes, and the implicit sample number also uses 8 bytes. As a result, a stream which is used to transport 8-bit values uses 94% of its memory as overhead. However, for modest stream sizes this overhead is not important. (this memory is part of its own shared memory region and does not count against the HAL shared memory region used for pins, parameters and signals)</p>
 <h2>SEE ALSO</h2>
<p><b>sampler</b>(9), <b>streamer</b>(9), <b>halsampler</b>(1), <b>halstreamer</b>(1)</p>
