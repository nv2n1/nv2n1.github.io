---
title: "pw-top(1)"
name: "pw-top"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-top/"
description: "pw-top – The PipeWire process viewer"
---

<p>pw-top – The PipeWire process viewer</p>
 <h2>SYNOPSIS</h2>
<pre><code>pw-top [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pw-top</i> program provides a dynamic real-time view of the pipewire node and device statistics.</p>

<p>A hierarchical view is shown of Driver nodes and follower nodes. The Driver nodes are actively using a timer to schedule dataflow in the followers. The followers of a driver node are shown below their driver with a + sign (or = for async nodes) in a tree-like representation.</p>

<p>The columns presented are as follows:</p>

<p><b>S</b></p>
<p>Node status.</p>
<ul> <li>E = ERROR</li> <li>C = CREATING</li> <li>S = SUSPENDED</li> <li>I = IDLE</li> <li>R = RUNNING</li> <li>t = RUNNING + transport starting</li> <li>T = RUNNING + transport running</li>
</ul> <p><b>ID</b></p>
<p>The ID of the pipewire node/device, as found in <i>pw-dump</i> and <i>pw-cli</i></p>
<p><b>QUANT</b></p>
<p>The current quantum (for drivers) and the suggested quantum for follower nodes.</p>
<p>The quantum by itself needs to be divided by the RATE column to calculate the duration of a scheduling period in fractions of a second.</p>

<p>For a QUANT of 1024 and a RATE of 48000, the duration of one period in the graph is 1024/48000 or 21.3 milliseconds.</p>

<p>Follower nodes can have a 0 QUANT field, which means that the node does not have a suggestion for the quantum and thus uses what the driver selected.</p>

<p>The driver will use the lowest quantum of any of the followers. If none of the followers select a quantum, the default quantum in the pipewire configuration file will be used.</p>

<p>The QUANT on the drivers usually translates directly into the number of audio samples processed per processing cycle of the graph.</p>

<p>See also https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/FAQ#pipewire-buffering-explained</p> <p><b>RATE</b></p>
<p>The current rate (for drivers) and the suggested rate for follower nodes.</p>
<p>This is the rate at which the <i>graph</i> processes data and needs to be combined with the QUANT value to derive the duration of a processing cycle in the graph.</p>

<p>Some nodes can have a 0 RATE, which means that they don\'t have any rate suggestion for the graph. Nodes that suggest a rate can make the graph switch rates if the graph is otherwise idle and the new rate is allowed as a possible graph rate (see the pipewire configuration file).</p>

<p>The RATE on (audio) driver nodes usually also translates directly to the samplerate used by the device. Although some devices might not be able to operate at the given samplerate, in which case resampling will need to be done. The negotiated samplerate with the device and stream can be found in the FORMAT column.</p>
 <p><b>WAIT</b></p>
<p>The waiting time of a node is the elapsed time between when the node is ready to start processing and when it actually started processing.</p>
<p>For Driver nodes, this is the time between when the node wakes up to start processing the graph and when the driver (and thus also the graph) completes a cycle. The WAIT time for driver is thus the elapsed time processing the graph.</p>

<p>For follower nodes, it is the time spent between being woken up (when all dependencies of the node are satisfied) and when processing starts. The WAIT time for follower nodes is thus mostly caused by context switching.</p>

<p>A value of --- means that the node was not signaled. A value of +++ means that the node was signaled but not awake.</p> <p><b>BUSY</b></p>
<p>The processing time is started when the node starts processing until it completes and wakes up the next nodes in the graph.</p>
<p>A value of --- means that the node was not started. A value of +++ means that the node was started but did not complete.</p> <p><b>W/Q</b></p>
<p>Ratio of WAIT / QUANT.</p>
<p>The W/Q time of the driver node is a good measure of the graph load. The running averages of the driver W/Q ratios are used as the DSP load in other (JACK) tools.</p>

<p>Values of --- and +++ are copied from the WAIT column.</p>
 <p><b>B/Q</b></p>
<p>Ratio of BUSY / QUANT</p>
<p>This is a good measure of the load of a particular driver or follower node.</p>

<p>Values of --- and +++ are copied from the BUSY column.</p> <p><b>ERR</b></p>
<p>Total of Xruns and Errors</p>
<p>Xruns for drivers are when the graph did not complete a cycle. This can be because a node in the graph also has an Xrun. It can also be caused when scheduling delays cause a deadline to be missed, causing a hardware Xrun.</p>

<p>Xruns for followers are incremented when the node started processing but did not complete before the end of the graph cycle deadline.</p> <p><b>FORMAT</b></p>
<p>The format used by the driver node or the stream. This is the hardware format negotiated with the device or stream.</p>
<p>If the stream of driver has a different rate than the graph, resampling will be done.</p>

<p>For raw audio formats, the layout is &lt;sampleformat&gt; &lt;channels&gt; &lt;samplerate&gt;.</p>

<p>For IEC958 passthrough audio formats, the layout is IEC958 &lt;codec&gt; &lt;samplerate&gt;.</p>

<p>For DSD formats, the layout is &lt;dsd-rate&gt; &lt;channels&gt;.</p>

<p>For Video formats, the layout is &lt;pixelformat&gt; &lt;width&gt;x&lt;height&gt;.</p> <p><b>NAME</b></p>
<p>Name assigned to the device/node, as found in <i>pw-dump</i> node.name</p>
<p>Names are prefixed by <i>+</i>/*=* when they are linked to a driver (entry above with no +/=)</p> <h2>COMMANDS</h2>
<p>The following keys can be used in the interactive mode:</p>

<p><b>q</b></p>
<p>Quit</p>
<p><b>c</b></p>
<p>Clear the ERR counters. This does <i>not</i> clear the counters globally, it will only reset the counters in this instance of <i>pw-top</i>.</p> <h2>OPTIONS</h2>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>-b | --batch-mode</b></p>
<p>Run in non-interactive batch mode, similar to top\'s batch mode.</p>
<p><b>-n | --iterations=NUMBER</b></p>
<p>Exit after NUMBER of batch iterations. Only used in batch mode.</p>
<p><b>-r | --remote=NAME</b></p>
<p>The name the <i>remote</i> instance to monitor. If left unspecified, a connection is made to the default PipeWire instance.</p>
<p><b>-V | --version</b></p>
<p>Show version information.</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b>pw-dump(1)</b>, <b><a href="/docs/linux/man/1-pw-cli/">pw-cli</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-profiler/">pw-profiler</a>(1)</b></p>
