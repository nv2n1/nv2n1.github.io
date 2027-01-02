---
title: "sdr-zmq-daemon(1)"
name: "sdr-zmq-daemon"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdr-zmq-daemon/"
description: "sdr-zmq-daemon – ZeroMQ daemon for Software Defined Radios (SDRs)"
---

<p><b>sdr-zmq-daemon </b>- ZeroMQ daemon for Software Defined Radios (SDRs) <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>sdr-zmq-daemon</code></pre><h2>DESCRIPTION</h2>
<p>Simply start with no options. It will connect to your software defined radio, and start providing IQ data over ZeroMQ on address tcp://127.0.0.1:10444 and provide a configuration interface on tcp://127.0.0.1:10445. It is intended to be used together with grdab (Using the 'grdab <b>-z</b>' option).</p>
<p>All SDRs supported by gr-osmosdr can be used with <b>sdr-zmq-daemon</b>. It has been verified to work with RTL-SDR, HackRF and USRP B200.</p>
<p>It is not a 'true daemon' yet, so you will have to use 'screen' or similar to get it to hide in the background.</p> <h2>OPTIONS</h2>
<p>No options available</p> <h2>SEE ALSO</h2>
<p><b>grdab</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ruben Undheim &lt;rubund@debian.org&gt; for the Debian project (and may be used by others). <br/>
</p>
