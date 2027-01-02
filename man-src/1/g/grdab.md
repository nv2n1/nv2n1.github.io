---
title: "grdab(1)"
name: "grdab"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grdab/"
description: "grdab – DAB / DAB+ receiver for software defined radio"
---

<p><b>grdab </b>- DAB / DAB+ receiver for software defined radio <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>grdab [global_options] &lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>All SDRs supported by gr-osmosdr and which can tune to the DAB frequencies can be used with <b>grdab</b>. It has been verified to work with RTL-SDR, HackRF and USRP B200. <b>grdab</b> can receive both DAB and DAB+ audio.</p>
<dl> 
<dt><b>Calibration:</b></dt> 

</dl>
<p>When connecting a new radio, run:</p>

<pre>    grdab adjust
</pre><p>This will bring up a GUI where you will see the frequency spectrum and the constellation diagram.</p><dl> 
<dt>1.</dt> 
<dd>Drag the channel selector to a valid DAB/DAB+ frequency in your area.</dd> 
<dt>2.</dt> 
<dd>Adjust the gain sliders such that frequency spectrum looks good. It should be an almost square looking wide signal.</dd> 
<dt>3.</dt> 
<dd>Adjust the ppm slider until the constellation diagram consists of 4 quite confined dots.</dd> 
<dt>4.</dt> 
<dd>Then click 'save configuration'</dd> 
<dt>5.</dt> 
<dd>Your SDR is now calibrated and can be used to receive DAB/DAB+ audio.</dd>
</dl> <p>The calibration data is stored in the file ~/.grdab/adjustment.yaml. Whenever connecting a new SDR, you will have to repeat the adjustment procedure above.</p>
<dl> 
<dt><b>Check available channels:</b></dt> 

</dl>
<p>To see what channels are available on a chosen frequency, run:</p>

<pre>    grdab info -f &lt;frequency_in_mhz&gt;
</pre>
<dl> 
<dt><b>Listen to DAB/DAB+:</b></dt> 

</dl>
<p>When you find a channel, you can start receiving audio with:</p>

<pre>    grdab receive -f 227.360 --bit_rate 80 --address 204 --subch_size 60 --protect_level 2 --audiorate 48000
</pre><p>where you replace the different <i>options</i> with the output from '<b>grdab</b> info' for the desired channel. You might have to experiment with a few different values for '<b>--audiorate</b>' (such as 44100 or 48000). Note that DAB+ is default. To receive classic DAB, add '<b>--classic</b>' an argument.</p><dl> 
<dt><b>Ncurses app:</b></dt> 

</dl>
<p>If you create a file called ~/.grdab/channels.yaml, and list all the channels in your area, you can afterward use the <b>grdab</b> ncurses application:</p>

<pre>    grdab curses
</pre><p>It allows you to select a channel and listen to it. See /usr/share/doc/gr-dab/examples/channels.yaml for an example of a channels.yaml file</p><dl> 
<dt><b>ZMQ source:</b></dt> 

</dl>
<p>To allow starting and stopping <b>grdab</b> without having to reinitialize the Software Defined Radio, you can start apps/sdr-zmq-daemon in the background. If you then start <b>grdab</b> with `<b>grdab</b> <b>-z</b>`, it will start much faster.</p> <h2>OPTIONS</h2>
<p>Commands:</p>

<pre>    grdab [global_options] adjust [options]   - Adjustment GUI for gain, timing error etc.
    grdab [global_options] info [options]     - List DAB/DAB+ channels on a specific frequency
    grdab [global_options] receive [options]  - Receive audio from a DAB/DAB+ channel
    grdab [global_options] curses [options]   - Ncurses GUI for selecting between multiple channels
</pre>
<dl> 
<dt><b>Global <i>options</i>:</b></dt> 

</dl> <dl> 
<dt><b><b>-z</b></b></dt> 
<dd>ZeroMQ mode. Expects zmq-sdr-daemon to be running</dd> 
<dt><b><b>--server</b> &lt;address&gt;</b></dt> 
<dd>Address to ZeroMQ (Default is: tcp://127.0.0.1:10444)</dd> 
<dt><b><b>--server_control</b> &lt;address&gt;</b></dt> 
<dd>Address to ZeroMQ for configuration (Default is: tcp://127.0.0.1:10445)</dd>
</dl> <dl> 
<dt><b>Other <i>options</i> (common for all):</b></dt> 

</dl> <dl> 
<dt><b><b>-f</b>/<b>--freq</b> &lt;freq&gt;</b></dt> 
<dd>Receive frequency in MHz</dd>
</dl> <dl> 
<dt><b>Other <i>options</i> (for '<b>grdab</b> receive' only):</b></dt> 

</dl> <dl> 
<dt><b><b>-a</b>/<b>--audiorate</b> &lt;rate&gt;</b></dt> 
<dd>Audio rate in Hz (default: 48000)</dd> 
<dt><b><b>--bit_rate</b> &lt;val&gt;</b></dt> 
<dd>Bit rate of the DAB/DAB+ channel.</dd> 
<dt><b><b>--address</b> &lt;val&gt;</b></dt> 
<dd>Address of the DAB/DAB+ channel.</dd> 
<dt><b><b>--subch_size</b> &lt;val&gt;</b></dt> 
<dd>Subchannel size of the DAB/DAB+ channel.</dd> 
<dt><b><b>--protect_level</b> &lt;val&gt;</b></dt> 
<dd>Protection level of the DAB/DAB+ channel.</dd> 
<dt><b><b>--classic</b></b></dt> 
<dd>Use DAB instead of DAB+</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sdr-zmq-daemon</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ruben Undheim &lt;rubund@debian.org&gt; for the Debian project (and may be used by others). <br/>
</p>
