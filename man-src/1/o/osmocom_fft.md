---
title: "osmocom_fft(1)"
name: "osmocom_fft"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmocom_fft/"
description: "osmocom_fft – Spectrum Browser"
---

<p>osmocom_fft – Spectrum Browser</p> <h2>SYNOPSIS</h2>
<pre><code>osmocom_fft [options]</code></pre><h2>DESCRIPTION</h2>
<p>Spectrum Browser</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-a</b> ARGS, <b>--args</b>=<i>ARGS</i></dt> 
<dd>Device args, [default=]</dd> 
<dt><b>-A</b> ANTENNA, <b>--antenna</b>=<i>ANTENNA</i></dt> 
<dd>Select RX antenna where appropriate</dd> 
<dt><b>-s</b> SAMP_RATE, <b>--samp-rate</b>=<i>SAMP_RATE</i></dt> 
<dd>Set sample rate (bandwidth), minimum by default</dd> 
<dt><b>-f</b> FREQ, <b>--center-freq</b>=<i>FREQ</i></dt> 
<dd>Set frequency to FREQ</dd> 
<dt><b>-c</b> FREQ_CORR, <b>--freq-corr</b>=<i>FREQ_CORR</i></dt> 
<dd>Set frequency correction (ppm)</dd> 
<dt><b>-g</b> GAIN, <b>--gain</b>=<i>GAIN</i></dt> 
<dd>Set gain in dB (default is midpoint)</dd> 
<dt><b>-W</b>, <b>--waterfall</b></dt> 
<dd>Enable waterfall display</dd> 
<dt><b>-S</b>, <b>--oscilloscope</b></dt> 
<dd>Enable oscilloscope display</dd> 
<dt><b>--avg-alpha</b>=<i>AVG_ALPHA</i></dt> 
<dd>Set fftsink averaging factor, default=[0.1]</dd> 
<dt><b>--averaging</b></dt> 
<dd>Enable fftsink averaging, default=[False]</dd> 
<dt><b>--ref-scale</b>=<i>REF_SCALE</i></dt> 
<dd>Set dBFS=0dB input value, default=[1.0]</dd> 
<dt><b>--fft-size</b>=<i>FFT_SIZE</i></dt> 
<dd>Set number of FFT bins [default=1024]</dd> 
<dt><b>--fft-rate</b>=<i>FFT_RATE</i></dt> 
<dd>Set FFT update rate, [default=30]</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Use verbose console output [default=False]</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>linux;</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>linux;</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info linux;</b></dd>
</dl>
<p>should give you access to the complete manual.</p> <h2>Device specification</h2>
<p>You can specify the source or sink device using a comma separated string of argument=value pairs. The always-up-to-date block documentation with examples is available ​right here.</p> <h2>FCD Source</h2>
<dl> 
<dt>Argument</dt> 
<dd>Notes</dd> 
<dt>fcd=&lt;device-index&gt;</dt> 
<dd>0-based device identifier, optional</dd> 
<dt>device=hw:2</dt> 
<dd>overrides the audio device</dd> 
<dt>type=2</dt> 
<dd>selects the dongle type, 1 for Classic, 2 for Pro+</dd>
</dl>
<p>The &quot;device&quot; argument overrides the audio device used by the underlying driver to access the dongle's IQ sample stream.</p>
<p>The &quot;type&quot; argument selects the dongle type, 1 for Classic, 2 for Pro+.</p> <h2>OsmoSDR Source</h2>
<dl> 
<dt>Argument</dt> 
<dd>Notes</dd> 
<dt>osmosdr=&lt;device-index&gt;</dt> 
<dd>0-based device identifier</dd> 
<dt>buffers=&lt;number-of-buffers&gt;</dt> 
<dd>Default is 32</dd> 
<dt>buflen=&lt;length-of-buffer&gt;</dt> 
<dd>Default is 256kB, must be multiple of 512</dd>
</dl> <h2>RTL-SDR Source</h2>
<dl> 
<dt>Argument</dt> 
<dd>Notes</dd> 
<dt>rtl=&lt;device-index&gt;</dt> 
<dd>0-based device identifier OR serial number</dd> 
<dt>rtl_xtal=&lt;frequency&gt;</dt> 
<dd>Frequency (Hz) used for the RTL chip, accepts eng notation</dd> 
<dt>tuner_xtal=&lt;frequency&gt;</dt> 
<dd>Frequency (Hz) used for the tuner chip, accepts eng notation</dd> 
<dt>buffers=&lt;number-of-buffers&gt;</dt> 
<dd>Default is 32</dd> 
<dt>buflen=&lt;length-of-buffer&gt;</dt> 
<dd>Default is 256kB, must be multiple of 512</dd> 
<dt>direct_samp=0|1|2</dt> 
<dd>Enable direct sampling mode on the RTL chip. 0: Disable, 1: use I channel, 2: use Q channel</dd> 
<dt>offset_tune=0|1</dt> 
<dd>Enable offset tune mode for E4000 tuners</dd>
</dl>
<p>NOTE: use rtl_eeprom -s to program your own serial number to the device</p>
<p>NOTE: if you don't specify rtl_xtal/tuner_xtal, the underlying driver will use 28.0MHz</p> <h2>RTL-SDR TCP Source</h2>
<dl> 
<dt>Argument</dt> 
<dd>Notes</dd> 
<dt>rtl_tcp=&lt;hostname&gt;:&lt;port&gt;</dt> 
<dd>hostname defaults to &quot;localhost&quot;, port to &quot;1234&quot;</dd> 
<dt>psize=&lt;payload-size&gt;</dt> 
<dd>Default is 16384 bytes</dd> 
<dt>direct_samp=0|1|2</dt> 
<dd>Enable direct sampling mode on the RTL chip 0=Off, 1=I-ADC input enabled, 2=Q-ADC input enabled</dd> 
<dt>offset_tune=0|1</dt> 
<dd>Enable offset tune mode for E4000 tuners</dd>
</dl> <h2>Miri Source</h2>
<dl> 
<dt>Argument</dt> 
<dd>Notes</dd> 
<dt>miri=&lt;device-index&gt;</dt> 
<dd>0-based device identifier</dd> 
<dt>buffers=&lt;number-of-buffers&gt;</dt> 
<dd>Default is 32</dd>
</dl> <h2>UHD Source / Sink</h2>
<p>Argument Notes</p>
<dl> 
<dt>uhd</dt> 
<dd>Use this argument without a value</dd> 
<dt>nchan=&lt;channel-count&gt;</dt> 
<dd>For multichannel USRP configurations use the subdev parameter to specify stream mapping</dd> 
<dt>subdev=&lt;subdev-spec&gt;</dt> 
<dd>Examples: &quot;A:0&quot;, &quot;B:0&quot;, &quot;A:0 B:0&quot; when nchan=2. Refer original ettus documentation on this</dd> 
<dt>lo_offset=&lt;frequency&gt;</dt> 
<dd>Offset frequency in Hz, must be within daughterboard bandwidth. Accepts eng notation</dd>
</dl>
<p>Additional argument/value pairs will be passed to the underlying driver, for more information see ​specifying the subdevice and ​common device identifiers in the Ettus documentation.</p> <h2>bladeRF Source / Sink</h2>
<dl> 
<dt>Argument</dt> 
<dd>Notes</dd> 
<dt>bladerf[=0]</dt> 
<dd>0-based device identifier (optional)</dd> 
<dt>fw='/path/to/the/firmware.img'</dt> 
<dd>program MCU firmware from given file. usually not needed. power cycle required.</dd> 
<dt>fpga='/path/to/the/bitstream.rbf'</dt> 
<dd>load FPGA bitstream from given file. required only at first run at the moment.</dd> 
<dt>feature=oversample|default</dt> 
<dd>controls bladeRF hardware features (default: default)</dd> 
<dt>sample_format=16bit|16bit_packed|8bit</dt> 
<dd>specifies the sample format to use (default: 16bit)</dd>
</dl> <h2>HackRF Source / Sink</h2>
<dl> 
<dt>Argument</dt> 
<dd>Notes</dd> 
<dt>hackrf</dt> 
<dd>Use this argument without a value</dd> 
<dt>buffers=&lt;number-of-buffers&gt;</dt> 
<dd>Default is 32</dd>
</dl>
<p>Only the first device found may be used at the moment because of libhackrf limitation.</p>
<p>Transmit support has been verified by using the crc-mmbTools DAB sdr transmitter.</p> <h2>IQ File Source</h2>
<dl> 
<dt>Argument</dt> 
<dd>Notes</dd> 
<dt>file=&lt;path-to-file-name&gt;	</dt> 
 
<dt>freq=&lt;frequency&gt;</dt> 
<dd>Center frequency in Hz, accepts eng notation</dd> 
<dt>rate=&lt;sampling-rate&gt;</dt> 
<dd>Mandatory, in samples/s, accepts eng notation</dd> 
<dt>repeat=true|false</dt> 
<dd>Default is true</dd> 
<dt>throttle=true|false</dt> 
<dd>Throttle flow of samples, default is true</dd>
</dl> <h2>EXAMPLES</h2>
<p>osmocom_fft -a rtl=0 -v -f 100e6 -s 2.4e6 -g 15</p>
<p>osmocom_fft -a hackrf -v</p>
<p>osmocom_fft -a uhd -v</p> <h2>SEE ALSO</h2>
<p>osmocom_siggen(1) osmocom_siggen_nogui(1) osmocom_spectrum_sense(1)</p>
