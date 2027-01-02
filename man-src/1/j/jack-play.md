---
title: "jack-play(1)"
name: "jack-play"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack-play/"
description: "jack-play – JACK Sound File Player"
---

<p>jack-play – JACK Sound File Player</p> <h2>SYNOPSIS</h2>
<pre><code>jack-play [options] sound-file...</code></pre><h2>OPTIONS</h2>
<p><b>-b</b> : Set the disk buffer size in frames (default=4096). This value must be a power of two. If the JACK period size at any time exceeds this value the player will halt.</p>
<p><b>-c</b> : Set the sample rate conversion algorithm (default=2). Values are: SRC_SINC_BEST_QUALITY = 0, SRC_SINC_MEDIUM_QUALITY = 1, SRC_SINC_FASTEST = 2, SRC_ZERO_ORDER_HOLD = 3 and SRC_LINEAR = 4.</p>
<p><b>-i</b> : Set the initial disk seek in frames (default=0).</p>
<p><b>-m</b> : Set the minimal disk transfer size in frames (default=32). This is an optimization switch.</p>
<p><b>-n</b> : Set the client name (default=jack-play).</p>
<p><b>-q</b> : Set the frame size to request data from the ringbuffer (default=64). This is an optimization switch.</p>
<p><b>-r</b> : Set the resampling ratio multiplier (default=1.0).</p>
<p><b>-t</b> : Run in JACK transport aware mode.</p>
<p><b>-u</b> : Do not make client name unique by appending process identifier.</p> <h2>DESCRIPTION</h2>
<p>jack-play is a light-weight JACK sound file player. It creates as many output ports as there are channels in the input file. It will connect to ports mentioned in the environment variable JACK_PLAY_CONNECT_TO which must include a %d pattern to indicate port number, otherwise it implements no connection logic, use jack-plumbing(1) instead.</p>
<p>jack-play will read files in any format supported by libsndfile, and will resample to match the server sample rate using libsamplerate.</p> <h2>AUTHOR</h2>
<p>Written by Rohan Drape http://rd.slavepianos.org/</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-jackd/">jackd</a>(1), libsndfile(3) http://mega-nerd.com/libsndfile/, libsamplerate(3) http://mega-nerd.com/SRC/</p> <h2>AUTHOR</h2>
<p><b>Rohan Drape</b> &lt;rd@slavepianos.org&gt;</p>
<p>Author.</p>
