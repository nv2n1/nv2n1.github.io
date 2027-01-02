---
title: "jack-scope(1)"
name: "jack-scope"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack-scope/"
description: "jack-scope – JACK Oscilloscope"
---

<p>jack-scope – JACK Oscilloscope</p> <h2>SYNOPSIS</h2>
<pre><code>jack-scope [options]</code></pre><h2>OPTIONS</h2>
<p><b>-b</b> : Set the frame size of the data displayed by the scope (default=512).</p>
<p><b>-d</b> : Set the delay interval in milli-seconds between scope updates (default=100.0).</p>
<p><b>-f</b> : Request that a still image file of each frame be stored to the indicated directory.</p>
<p><b>-m</b> : Set the scope operating mode (default=signal). The operating modes are: signal and embed.</p>
<p><b>-n</b> : Set the number of channels, and therefore the number of JACK input ports (default=1). Multiple channels are superimposed, each channel is drawn in a distinct color. There is a compile time channel limit.</p>
<p><b>-p</b> : A pattern describing the JACK ports to connect to, ie. SuperCollider:out_%d (default=nil). If this is not set consults the environment variable JACK_SCOPE_CONNECT_TO.</p>
<p><b>-u</b> : Set the UDP port number to listen for OSC packets on (default=57140).</p>
<p><b>-w</b> : Set the scope size in pixels (default=512). The scope window is square.</p> <h2>DESCRIPTION</h2>
<p>jack-scope is an oscilloscope for JACK under X11. jack-scope draws either a time domain signal trace or a self correlation trace. Multiple input channels are superimposed, each channel is drawn in a different color. jack-scope accepts OSC packets for interactive control of drawing parameters.</p>
<p>The operating mode of jack-scope is set using <b>-m</b>. In signal mode jack-scope draws a time domain signal trace, in embed mode jack-scope draws a self correlation trace.</p>
<p>The size of the jack-scope window is set using <b>-w</b>, the scope window is square. The window is of fixed size and has centered gravity. The time interval that is displayed is determined by the frame size, set using <b>-b</b>. The image refresh rate is determined by the delay interval, set using <b>-d</b>. Note that the interval is truncated to the nearest frame boundary and that the time taken to compose the image and blit to the screen is indeterminate.</p>
<p>The number of JACK input ports that jack-scope creates and monitors is set using <b>-n</b>. Multiple channels are drawn in superimposition, each channel is drawn in a distinct color.</p>
<p>In signal mode the trace is drawn in a style set using /style. In dot mode only the sample pixel in each column is drawn. In fill mode all pixels between the sample pixel and the zero pixel of each column are drawn. In line mode all pixels between the adjacent sample pixels of each column are drawn.</p>
<p>In embed mode the trace is a self correlation signal with a sample delay set using /embed. The delayed sample is on the x-axis. The interpolation increment is set using /incr, increment values less than one result in increasingly continuous trace paths.</p>
<p>jack-scope can store the animation as a sequence of uncompressed <a href="/docs/linux/man/5-ppm/">ppm</a>(5) image files. To request this use the <b>-f</b> option with the directory files should be written to as the argument.</p>
<p>The OSC messages understood by jack-scope are given in the table below. Each command requires one argument of the indicated type. The last column gives the option that sets the same parameter.</p>
<p>Command Description Argument Option ------- ----------- -------- ------ /mode drawing-mode string -m /style style string N/A /frames frame-size integer -b /delay refresh-interval float -d /embed embedding integer N/A /incr increment float N/A</p>
<p>jack-scope implements no connection logic, use jack-plumbing(1) instead.</p> <h2>REFERENCES</h2>
<p>Monro, G. and Pressing, J. ‘‘Sound Visualization Using Embedding: The Art and Science of Auditory Autocorrelation’’ CMJ, 22/2, 1998.</p> <h2>AUTHOR</h2>
<p>Rohan Drape http://rd.slavepianos.org/</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-jackd/">jackd</a>(1), <a href="/docs/linux/man/7-x/">X</a>(7x), OSC(7) http://opensoundcontrol.org/</p> <h2>AUTHOR</h2>
<p><b>Rohan Drape</b> &lt;rd@slavepianos.org&gt;</p>
<p>Author.</p>
