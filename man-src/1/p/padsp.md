---

title: "padsp(1)"
name: "padsp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-padsp/"
description: "padsp – PulseAudio OSS Wrapper"
---

<p>padsp – PulseAudio OSS Wrapper</p> <h2>SYNOPSIS</h2>
<p>padsp [options] PROGRAM [ARGUMENTS ...]</p><p>padsp -h</p><h2>DESCRIPTION</h2>
<p><i>padsp</i> starts the specified program and redirects its access to OSS compatible audio devices (<i>/dev/dsp</i> and auxiliary devices) to a PulseAudio sound server.</p>
<p><i>padsp</i> uses the $LD_PRELOAD environment variable that is interpreted by <b><a href="/docs/linux/man/8-ld-so/">ld.so</a>(8)</b> and thus does not work for SUID binaries and statically built executables.</p>
<p>Equivalent to using <i>padsp</i> is starting an application with $LD_PRELOAD set to <i>libpulsedsp.so</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h | --help</b></dt> 
<dd>Show help.</dd> 
<dt><b>-s</b> <i>SERVER</i></dt> 
<dd>Set the PulseAudio server to connect to.</dd> 
<dt><b>-n</b> <i>NAME</i></dt> 
<dd>The client application name that shall be passed to the server when connecting.</dd> 
<dt><b>-m</b> <i>NAME</i></dt> 
<dd>The stream name that shall be passed to the server when creating a stream.</dd> 
<dt><b>-M</b></dt> 
<dd>Disable <i>/dev/mixer</i> emulation.</dd> 
<dt><b>-S</b></dt> 
<dd>Disable <i>/dev/sndstat</i> emulation.</dd> 
<dt><b>-D</b></dt> 
<dd>Disable <i>/dev/dsp</i> emulation.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable debug output.</dd>
</dl> <h2>AUTHORS</h2>
<p>The PulseAudio Developers &lt;pulseaudio-discuss (at) lists (dot) freedesktop (dot) org&gt;; PulseAudio is available from <b>http://pulseaudio.org/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pulseaudio/">pulseaudio</a>(1)</b>, <b><a href="/docs/linux/man/1-pasuspender/">pasuspender</a>(1)</b>, <b><a href="/docs/linux/man/8-ld-so/">ld.so</a>(8)</b></p>
