---

title: "libinput(1)"
name: "libinput"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput/"
description: "libinput – tool to interface with libinput"
---

<p>libinput – tool to interface with libinput</p> <h2>SYNOPSIS</h2>
<pre><code>libinput [--help|--version] &lt;command&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>libinput is a library to handle input devices and provides device detection and input device event processing for most Wayland compositors and the X.Org xf86-input-libinput driver.</p>
<p>The <b>libinput</b> tools are a set of tools to debug, interface with and analyze data for libinput. These tools create libinput contexts separate from that of the compositor/X server and cannot change settings in a running session. See section <b>COMMANDS</b> for a list of available commands.</p>
<p>libinput's API documentation and details on features and various high-level concepts are available online at <i>https://wayland.freedesktop.org/libinput/doc/latest/</i></p>
<p>The man page for the X.Org xf86-input-libinput driver is <b><a href="/docs/linux/man/4-libinput/">libinput</a>(4).</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version and exit</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-libinput-debug-events/">libinput-debug-events</a>(1)</b></dt> 
<dd>Print all events as seen by libinput</dd> 
<dt><b>libinput-debug-gui(1)</b></dt> 
<dd>Show a GUI to visualize libinput's events</dd> 
<dt><b><a href="/docs/linux/man/1-libinput-debug-tablet/">libinput-debug-tablet</a>(1)</b></dt> 
<dd>A commandline tool to debug tablet axis values</dd> 
<dt><b><a href="/docs/linux/man/1-libinput-list-devices/">libinput-list-devices</a>(1)</b></dt> 
<dd>List all devices recognized by libinput</dd> 
<dt><b>libinput-list-kernel-devices(1)</b></dt> 
<dd>List all kernel devices available on this system</dd> 
<dt><b><a href="/docs/linux/man/1-libinput-measure/">libinput-measure</a>(1)</b></dt> 
<dd>Measure various properties of devices</dd> 
<dt><b><a href="/docs/linux/man/1-libinput-record/">libinput-record</a>(1)</b></dt> 
<dd>Record the events from a device</dd> 
<dt><b><a href="/docs/linux/man/1-libinput-replay/">libinput-replay</a>(1)</b></dt> 
<dd>Replay the events from a device</dd> 
<dt><b>libinput-analyze(1)</b></dt> 
<dd>Analyze events from a device</dd> 
<dt><b>libinput-test(1)</b></dt> 
<dd>Test libinput itself.</dd>
</dl> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-libinput/">libinput</a>(4)</p>
<p>libinput's online documentation <i>https://wayland.freedesktop.org/libinput/doc/latest/</i></p>
