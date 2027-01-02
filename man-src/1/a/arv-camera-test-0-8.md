---
title: "arv-camera-test-0.8(1)"
name: "arv-camera-test-0-8"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arv-camera-test-0-8/"
description: "arv-camera-test-0.8 – manual page for arv-camera-test-0.8 0.8.23"
---

<p>arv-camera-test-0.8 – manual page for arv-camera-test-0.8 0.8.23</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arv-camera-test-0.8 [OPTION?]</dd>
</dl>
<p>Small utility for basic device checks.</p> <h3>Help Options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show help options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-n</b>, <b>--name=</b>&lt;camera_id&gt;</dt> 
<dd>Camera name</dd> 
<dt><b>-f</b>, <b>--frequency=</b>&lt;Hz&gt;</dt> 
<dd>Acquisition frequency</dd> 
<dt><b>-t</b>, <b>--trigger=</b>&lt;trigger_id&gt;</dt> 
<dd>External trigger</dd> 
<dt><b>-o</b>, <b>--software-trigger=</b>&lt;Hz&gt;</dt> 
<dd>Emit software trigger</dd> 
<dt><b>-w</b>, <b>--width=</b>&lt;n_pixels&gt;</dt> 
<dd>Width</dd> 
<dt><b>-h</b>, <b>--height=</b>&lt;n_pixels&gt;</dt> 
<dd>Height</dd> 
<dt><b>--h-binning=</b>&lt;n_pixels&gt;</dt> 
<dd>Horizontal binning</dd> 
<dt><b>--v-binning=</b>&lt;n_pixels&gt;</dt> 
<dd>Vertical binning</dd> 
<dt><b>-e</b>, <b>--exposure=</b>&lt;time_us&gt;</dt> 
<dd>Exposure time</dd> 
<dt><b>-g</b>, <b>--gain=</b>&lt;dB&gt;</dt> 
<dd>Gain (dB)</dd> 
<dt><b>-a</b>, <b>--auto</b></dt> 
<dd>Auto socket buffer size</dd> 
<dt><b>--features</b></dt> 
<dd>Additional configuration as a space separated list of features</dd> 
<dt><b>-j</b>, <b>--packet-size-adjustment=</b>{never|always|once|on-failure|on-failure-once}</dt> 
<dd>Packet size adjustment</dd> 
<dt><b>-r</b>, <b>--no-packet-resend</b></dt> 
<dd>No packet resend</dd> 
<dt><b>-q</b>, <b>--packet-request-ratio</b>=<i>[0</i>..2.0]</dt> 
<dd>Packet resend request limit as a frame packet ratio</dd> 
<dt><b>-l</b>, <b>--initial-packet-timeout=</b>&lt;ms&gt;</dt> 
<dd>Initial packet timeout</dd> 
<dt><b>-p</b>, <b>--packet-timeout=</b>&lt;ms&gt;</dt> 
<dd>Packet timeout</dd> 
<dt><b>-m</b>, <b>--frame-retention=</b>&lt;ms&gt;</dt> 
<dd>Frame retention</dd> 
<dt><b>-c</b>, <b>--gv-stream-channel=</b>&lt;id&gt;</dt> 
<dd>GigEVision stream channel id</dd> 
<dt><b>-y</b>, <b>--gv-packet-delay=</b>&lt;ns&gt;</dt> 
<dd>GigEVision packet delay</dd> 
<dt><b>-i</b>, <b>--gv-packet-size=</b>&lt;n_bytes&gt;</dt> 
<dd>GigEVision packet size</dd> 
<dt><b>-s</b>, <b>--usb-mode=</b>{sync|async}</dt> 
<dd>USB device I/O mode</dd> 
<dt><b>-u</b>, <b>--chunks=</b>&lt;chunk_id&gt;[,&lt;chunk_id&gt;[...]]</dt> 
<dd>Chunks</dd> 
<dt><b>--realtime</b></dt> 
<dd>Make stream thread realtime</dd> 
<dt><b>--high-priority</b></dt> 
<dd>Make stream thread high priority</dd> 
<dt><b>--no-packet-socket</b></dt> 
<dd>Disable use of packet socket</dd> 
<dt><b>--register-cache=</b>{disable|enable|debug}</dt> 
<dd>Register cache policy</dd> 
<dt><b>--range-check=</b>{disable|enable|debug}</dt> 
<dd>Range check policy</dd> 
<dt><b>--access-check=</b>{disable|enable}</dt> 
<dd>Feature access check policy</dd> 
<dt><b>-b</b>, <b>--bandwidth-limit=</b>&lt;limit&gt;</dt> 
<dd>Desired USB3 Vision device bandwidth limit</dd> 
<dt><b>--duration=</b>&lt;s&gt;</dt> 
<dd>Test duration (s)</dd> 
<dt><b>-d</b>, <b>--debug=</b>{&lt;category&gt;[:&lt;level&gt;][,...]|help}</dt> 
<dd>Debug output selection</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version</dd>
</dl>
<p>This tool configures a camera and starts video streaming, infinitely unless a duration is given.</p>
