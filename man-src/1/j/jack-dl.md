---
title: "jack-dl(1)"
name: "jack-dl"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack-dl/"
description: "jack-dl – JACK shared library dsp loader"
---

<p>jack-dl – JACK shared library dsp loader</p> <h2>SYNOPSIS</h2>
<pre><code>jack-dl [options]</code></pre><h2>OPTIONS</h2>
<p><b>-b</b> : Set the number of buffers (default=8). <b>-c</b> : Set the number of input and output channels (default=8). <b>-k</b> : Set the number of control buses (default=64). <b>-p</b> : Set the udp port number (default=57190).</p> <h2>DESCRIPTION</h2>
<p>jack-dl loads dsp algorithms from shared libraries and allows user interaction with the executing graph. Commands are sent as OSC packets over a UDP connection.</p>
<p>The dsp graph code must provide three functions:</p>
 <pre>size_t (*dsp_memreq)();
void (*dsp_init)(void *);
void (*dsp_step)(void *,int);</pre> <p>jack-dl accepts the OSC commands:</p>
<p>Command Arguments Description ------- --------- ----------- /b_alloc id::int frames::int channels::int buffer allocate /c_set index::int value::float control set /g_load object-file::file-path graph load</p>
<p>jack-dl consults the JACK_DL_CONNECT_TO and JACK_DL_CONNECT_FROM environment variables.</p>
<p>jack-dl implements only a subset of the OSC protocol. In particular it does not implement the patten matching rules and does not implement a scheduler for incoming messages.</p>
<p>jack-dl drops all unrecognized incoming packets.</p> <h2>AUTHOR</h2>
<p>Rohan Drape http://rd.slavepianos.org/</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-jackd/">jackd</a>(1), OSC(7) http://opensoundcontrol.org/</p> <h2>AUTHOR</h2>
<p><b>Rohan Drape</b> &lt;rd@slavepianos.org&gt;</p>
<p>Author.</p>
