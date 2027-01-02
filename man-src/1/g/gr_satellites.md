---
title: "gr_satellites(1)"
name: "gr_satellites"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gr_satellites/"
description: "gr_satellites – gr-satellites is a GNU Radio command line decoder for the telemetry of Amateur satellites."
---

<p>gr_satellites – gr-satellites is a GNU Radio command line decoder for the telemetry of Amateur satellites.</p> <h2>SYNOPSIS</h2>
<pre><code>gr_satellites satellite [options]</code></pre><h2>DESCRIPTION</h2>
<p>gr-satellites is a GNU Radio out-of-tree module encompassing a collection of telemetry decoders that supports many different Amateur satellites. It supports most popular protocols, such as AX.25, the GOMspace NanoCom U482C and AX100 modems, an important part of the CCSDS stack, the AO-40 protocol used in the FUNcube satellites, and several ad-hoc protocols used in other satellites.</p>
<p>The <b>gr_satellites</b> command line tool can be used to decode frames from each of the supported satellites by using either real-time RF samples from an SDR or conventional radio, or a recording.</p> <h2>OPTIONS</h2>
<p>The <i>satellite</i> parameter can be specified using name, NORAD ID or path to YAML file. The set of available options will change depending on the satellite, so it is mandatory to specify a satellite even to print the full help.</p>
<p>The options shown below are for the satellite AO-73. Other satellites have slightly different options.</p> <h3>General options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show the help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>--list_satellites</b></dt> 
<dd>list supported satellites and exit</dd>
</dl> <h3>Input options</h3>
<dl> 
<dt><b>--wavfile <i>WAVFILE</i></b></dt> 
<dd>WAV/OGG/FLAC input file (using libsndfile)</dd> 
<dt><b>--rawfile <i>RAWFILE</i></b></dt> 
<dd>RAW input file (float32 or complex64)</dd> 
<dt><b>--rawint16 <i>RAWINT16</i></b></dt> 
<dd>RAW input file (int16)</dd> 
<dt><b>--audio</b> [<i>DEVICE</i>]</dt> 
<dd>Soundcard device input</dd> 
<dt><b>--udp</b></dt> 
<dd>Use UDP input</dd> 
<dt><b>--kiss_in <i>KISS_IN</i></b></dt> 
<dd>KISS input file</dd> 
<dt><b>--sigmf <i>SIGMF</i></b></dt> 
<dd>SigMF input file</dd> 
<dt><b>--samp_rate <i>SAMP_RATE</i></b></dt> 
<dd>Sample rate (Hz)</dd> 
<dt><b>--udp_ip <i>UDP_IP</i></b></dt> 
<dd>UDP input listen IP [default='::']</dd> 
<dt><b>--udp_port <i>UDP_PORT</i></b></dt> 
<dd>UDP input listen port [default='7355']</dd> 
<dt><b>--iq</b></dt> 
<dd>Use IQ input</dd> 
<dt><b>--input_gain <i>INPUT_GAIN</i></b></dt> 
<dd>Input gain (can be negative to invert signal) [default=1]</dd> 
<dt><b>--start_time <i>START_TIME</i></b></dt> 
<dd>Recording start timestamp</dd> 
<dt><b>--throttle</b></dt> 
<dd>Throttle recording input to 1x speed</dd>
</dl> <h3>Output options</h3>
<dl> 
<dt><b>--kiss_out <i>KISS_OUT</i></b></dt> 
<dd>KISS output file</dd> 
<dt><b>--kiss_append</b></dt> 
<dd>Append to KISS output file</dd> 
<dt><b>--kiss_server</b> [<i>PORT</i>]</dt> 
<dd>Enable KISS server [default port=8100]</dd> 
<dt><b>--kiss_server_address <i>KISS_SERVER_ADDRESS</i></b></dt> 
<dd>KISS server bind address [default='127.0.0.1']</dd> 
<dt><b>--zmq_pub</b> [<i>ADDRESS</i>]</dt> 
<dd>Enable ZMQ PUB socket [default address=tcp://127.0.0.1:5555]</dd> 
<dt><b>--hexdump</b></dt> 
<dd>Hexdump instead of telemetry parse</dd> 
<dt><b>--dump_path <i>DUMP_PATH</i></b></dt> 
<dd>Path to dump internal signals</dd>
</dl> <h3>Demodulation options</h3>
<dl> 
<dt><b>--f_offset <i>F_OFFSET</i></b></dt> 
<dd>Frequency offset (Hz) [default=1500 or 12000]</dd> 
<dt><b>--rrc_alpha <i>RRC_ALPHA</i></b></dt> 
<dd>RRC roll-off (Hz) [default=0.35]</dd> 
<dt><b>--disable_fll</b></dt> 
<dd>Disable FLL</dd> 
<dt><b>--fll_bw <i>FLL_BW</i></b></dt> 
<dd>FLL bandwidth (Hz) [default=25]</dd> 
<dt><b>--clk_bw <i>CLK_BW</i></b></dt> 
<dd>Clock recovery bandwidth (relative to baudrate) [default=0.06]</dd> 
<dt><b>--clk_limit <i>CLK_LIMIT</i></b></dt> 
<dd>Clock recovery limit (relative to baudrate) [default=0.02]</dd> 
<dt><b>--costas_bw <i>COSTAS_BW</i></b></dt> 
<dd>Costas loop bandwidth (Hz) [default=50]</dd> 
<dt><b>--manchester_history <i>MANCHESTER_HISTORY</i></b></dt> 
<dd>Manchester recovery history (symbols) [default=32]</dd>
</dl> <h3>Deframing options</h3>
<dl> 
<dt><b>--syncword_threshold <i>SYNCWORD_THRESHOLD</i></b></dt> 
<dd>Syncword bit errors [default=8]</dd> 
<dt><b>--verbose_rs</b></dt> 
<dd>Verbose RS decoder</dd>
</dl> <h3>Data sink</h3>
<dl> 
<dt><b>--telemetry_output <i>TELEMETRY_OUTPUT</i></b></dt> 
<dd>Telemetry output file [default=stdout]</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gr_satellites_ssdv</b>(1), <b>smog_p_spectrum</b>(1)</p>
