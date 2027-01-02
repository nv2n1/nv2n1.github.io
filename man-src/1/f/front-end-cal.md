---
title: "front-end-cal(1)"
name: "front-end-cal"
section: "1"
letter: "f"
url: "/docs/linux/man/1-front-end-cal/"
description: "front-end-cal – RF front-end center frequency and sampling rate calibration tool."
---

<p><b>front-end-cal</b> - RF front-end center frequency and sampling rate calibration tool.</p> <h2>SYNOPSIS</h2>
<pre><code>front-end-cal -config_file=&lt;path-to-configuration-file&gt; [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>front-end-cal</b> is a calibration tool for some DVB-T receivers based on the Taiwan's Realtek RTL2832U chipset, sold in form of USB dongles that allow users to watch over-the-air DVB-T European broadcast television on their personal computers, to be used as GNSS front-ends.</p>
<dl> 
<dt>Normally, those devices send partially-decoded MPEG transport frames over the USB, but exploiting an undocumented mode of operation of the demodulator chip, the user is able to obtain raw I&amp;Q samples, stream them through USB to a personal computer and then use <b>gnss-sdr</b>, turning the DVB-T receiver into a GNSS receiver and delivering position in real-time.</dt> 
 
<dt>The crystal oscillator that ships with the RTL2832U family devices exhibits limited accuracy to be used as a GNSS receiver front-end without previous calibration. <b>front-end-cal</b> implements the algorithm proposed in [1], and it requires Internet access since it retrieves Assisted GPS data from SUPL servers.</dt> 
 
<dt><b>front-end-cal</b> is able to work with raw data files or, if there is computational power enough, in real time with suitable radio frequency front-ends. The whole receiver is defined in a single configuration file, and therefore users can define theirs.</dt> 

</dl> <h2>OPTIONS</h2>
<p><b>front-end-cal</b> takes the following options:</p>
<dl> 
<dt><b>-config_file=</b><i>&lt;path-to-configuration-file&gt;</i> Set the configuration file.</dt> 
 
<dt><b>-signal_source=</b><i>&lt;path-to-raw-signal-file&gt;</i> If defined, path to the file containing the signal samples (overrides the data file specified in the configuration file).</dt> 
 
<dt><b>-log_dir=</b><i>&lt;path-to-directory&gt;</i> If defined, overrides the default directory where logs are saved.</dt> 
 
<dt><b>-version</b> Print program version and exit.</dt> 
 
<dt><b>-help</b> Print all the available commandline flags and exit.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>gnss-sdr</b>(1),<b>volk_gnsssdr_profile</b>(1)</p>
<dl> 
<dt>Example of configuration file available at: ${prefix}/share/gnss-sdr/conf/front-end-cal.conf, where ${prefix}$ uses to be /usr or /usr/local. This will be the configuration file used by default if the <b>-config_file</b> option is not set.</dt> 
 
<dt>[1] C. Fernandez-Prades, J. Arribas, P. Closas, <i>Turning a Television into a GNSS Receiver</i>, in Proceedings of ION GNSS+, 15-16 September 2013, Nashville, Tennessee (USA). A draft copy is freely available at https://www.researchgate.net/publication/257137427_Turning_a_Television_into_a_GNSS_Receiver</dt> 
 
<dt>Check https://gnss-sdr.org for more information.</dt> 

</dl> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Javier Arribas (javier.arribas@cttc.es)</p>
<dl> 
<dt>This software has been developed at CTTC (Centre Tecnologic de Telecomunicacions de Catalunya, https://www.cttc.cat) with contributions from around the world.</dt> 

</dl>
