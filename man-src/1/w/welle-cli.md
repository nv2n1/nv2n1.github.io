---
title: "welle-cli(1)"
name: "welle-cli"
section: "1"
letter: "w"
url: "/docs/linux/man/1-welle-cli/"
description: "welle-cli – welle.io command line interface"
---

<p>welle-cli – welle.io command line interface</p> <h2>SYNOPSIS</h2>
<pre><code>welle-cli [OPTION]
welle-cli -w &lt;port&gt; [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>welle-cli is welle.io's command line interface.</p> <h2>OPTIONS</h2> <h3>Tuning:</h3>
<dl> 
<dt><b>-c</b> channel</dt> 
<dd>Tune to &lt;channel&gt; (eg. 10B, 5A, LD...).</dd> 
<dt><b>-p</b> programme</dt> 
<dd>Play &lt;programme&gt; with ALSA (text name of the radio: eg. GRIFF).</dd>
</dl> <h3>Dumping:</h3>
<dl> 
<dt><b>-D</b></dt> 
<dd>Dump FIC and all programmes to files (cannot be used with <b>-C</b>). This generates: dump.fic; &lt;programme_name.msc&gt; files; &lt;programme_name.wav&gt; files.</dd> 
<dt><b>-d</b></dt> 
<dd>Dump programme to &lt;programme_name.msc&gt; file.</dd>
</dl> <h3>Web server mode:</h3>
<dl> 
<dt><b>-w</b> port</dt> 
<dd>Enable web server on port &lt;port&gt;.</dd> 
<dt><b>-C</b> number</dt> 
<dd>Number of programmes to decode in a carousel (to be used with <b>-w</b>, cannot be used with <b>-D</b>). This is useful if your machine cannot decode all programmes simultaneously, but you still want to get an overview of the ensemble.</dd> 
<dt><b>-P</b></dt> 
<dd>Without the <b>-P</b> option, welle-cli will switch every 10 seconds. With the <b>-P</b> option, welle-cli will switch once DLS and a slide were decoded, staying at most 80 seconds on a given programme.</dd>
</dl> <h3>Backend and input options:</h3>
<dl> 
<dt><b>-f</b> file</dt> 
<dd>Read an IQ file &lt;file&gt; and play with ALSA IQ file format is u8, unless the file ends with FORMAT.iq</dd> 
<dt><b>-u</b></dt> 
<dd>Disable coarse corrector, for receivers who have a low frequency offset.</dd> 
<dt><b>-g</b> gain</dt> 
<dd>Set input gain to &lt;gain&gt; or <b>-1</b> for auto gain.</dd> 
<dt><b>-F</b> driver</dt> 
<dd>Set input driver and arguments. Default: &quot;auto&quot;. Valid drivers depending on compilation options at build time are: airspy, rtl_sdr, android_rtl_sdr, rtl_tcp, soapysdr. With &quot;rtl_tcp&quot;, host IP and port can be specified as &quot;rtl_tcp,&lt;HOST_IP&gt;:&lt;PORT&gt;&quot;.</dd> 
<dt><b>-s</b> args</dt> 
<dd>SoapySDR Driver arguments.</dd> 
<dt><b>-A</b> antenna</dt> 
<dd>Set input antenna to ANT (for SoapySDR input only).</dd> 
<dt><b>-T</b></dt> 
<dd>Disable TII decoding to reduce CPU usage.</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>-t</b> test_id</dt> 
<dd>Run test &lt;test_id&gt;. To understand what the tests do, please see source code.</dd> 
<dt><b>-h</b></dt> 
<dd>Display this help and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>welle-cli -c 10B -p GRRIF</p>
<dl> 
 
<dd>Receive 'GRRIF' on channel '10B' using 'auto' driver, and play with ALSA.</dd>
</dl>
<p>welle-cli -f ./ofdm.iq -p GRRIF</p>
<dl> 
 
<dd>Read IQ file './ofdm.iq' (in u8 format) and play programme 'GRIFF' with ALSA.</dd>
</dl>
<p>welle-cli -f ./ofdm.iq -t 1</p>
<dl> 
 
<dd>Read IQ file './ofdm.iq' (in u8 format), and run test 1.</dd>
</dl>
<p>welle-cli -c 10B -D</p>
<dl> 
 
<dd>Dump FIC and all programmes of channel 10B to files.</dd>
</dl>
<p>welle-cli -c 10B -w 8000</p>
<dl> 
 
<dd>Enable web server on port 8000, decode programmes on channel 10B on demand (http://localhost:8000).</dd>
</dl>
<p>welle-cli -c 10B -Dw 8000</p>
<dl> 
 
<dd>Enable web server on port 8000, decode all programmes on channel 10B.</dd>
</dl>
<p>welle-cli -c 10B -C 1 -w 8000</p>
<dl> 
 
<dd>Enable web server on port 8000, decode programmes one by one in a carousel on channel 10B; welle-cli will switch every 10 seconds.</dd>
</dl>
<p>welle-cli -c 10B -PC 1 -w 8000</p>
<dl> 
 
<dd>Enable web server on port 8000, decode programmes one by one in a carousel on channel 10B; welle-cli will switch once DLS and a slide were decoded, staying at most 80 seconds on a given programme.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by: Albrecht Lohofener &amp; Matthias P. Braendli. Other contributors: &lt;https://github.com/AlbrechtL/welle.io/blob/master/AUTHORS&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/AlbrechtL/welle.io/issues&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Matthias P. Braendli. <br/> Copyright © 2017 Albrecht Lohofener. License GPL-2.0-or-later: GNU General Public License v2.0 or later &lt;https://www.gnu.org/licenses/old-licenses/gpl-2.0-standalone.html&gt;</p>
