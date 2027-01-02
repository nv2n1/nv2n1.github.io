---
title: "gnss-sdr(1)"
name: "gnss-sdr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnss-sdr/"
description: "gnss-sdr – GNSS Software Defined Receiver."
---

<p><b>gnss-sdr</b> - GNSS Software Defined Receiver.</p> <h2>SYNOPSIS</h2>
<pre><code>gnss-sdr -c=&lt;path-to-configuration-file&gt; [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>gnss-sdr</b> is a Global Navigation Satellite Systems Software Defined Receiver written in C++. It implements all the signal processing chain, taking as input raw samples coming from the output of an Analog-to-Digital Converter, and processing them up to the computation of the Position-Velocity-Time solution, including the generation of code and phase measurements.</p>
<dl> 
<dt><b>gnss-sdr</b> is able to work with raw data files or, if there is computational power enough, in real time with suitable radio frequency front-ends. The whole receiver is defined in a single configuration file, and therefore users can define theirs.</dt> 
 
<dt>There is some flexibility in how flags may be specified. The following examples are equivalent:</dt> 

</dl> <dl> 
<dt>gnss-sdr -c=/home/user/rx.conf</dt> 
 
<dt>gnss-sdr --c=/home/user/rx.conf</dt> 
 
<dt>gnss-sdr -c /home/user/rx.conf</dt> 
 
<dt>gnss-sdr --c /home/user/rx.conf</dt> 

</dl> <h2>OPTIONS</h2>
<p><b>gnss-sdr</b> takes the following options:</p>
<dl> 
<dt><b>-c=</b><i>&lt;path-to-configuration-file&gt;</i> or <b>-config_file=</b><i>&lt;path-to-configuration-file&gt;</i></dt> 
<dd>Set the configuration file. This flag is mandatory.</dd> 
<dt><b>-s=</b><i>&lt;path-to-raw-signal-file&gt;</i> or <b>-signal_source=</b><i>&lt;path-to-raw-signal-file&gt;</i></dt> 
<dd>If defined, path to the file containing the signal samples (overrides the data file specified in the configuration file).</dd> 
<dt><b>-log_dir=</b><i>&lt;path-to-directory&gt;</i></dt> 
<dd>If defined, overrides the default directory where logs are saved.</dd> 
<dt><b>-doppler_max=</b><i>&lt;doppler_max&gt;</i></dt> 
<dd>If defined, maximum Doppler value in the search grid, in Hz (overrides the configuration file).</dd> 
<dt><b>-doppler_step=</b><i>&lt;doppler_step&gt;</i></dt> 
<dd>If defined, sets the frequency step in the search grid, in Hz (overrides the configuration file).</dd> 
<dt><b>-cn0_samples=</b><i>&lt;samples&gt;</i></dt> 
<dd>Number of correlators outputs (one per integration time) used for CN0 estimation. It defaults to 20 outputs.</dd> 
<dt><b>-cn0_min=</b><i>&lt;cn0_min&gt;</i></dt> 
<dd>Minimum valid CN0 (in dB-Hz). It defaults to 25 dB-Hz. If set, it overrides the configuration file.</dd> 
<dt><b>-max_lock_fail=</b><i>&lt;max_lock_fail&gt;</i></dt> 
<dd>Maximum number of lock failures before dropping a satellite. It defaults to 50 failures. If set, it overrides the configuration file.</dd> 
<dt><b>-carrier_lock_th=</b><i>&lt;carrier_lock_th&gt;</i></dt> 
<dd>Carrier lock error threshold (in rad). It defaults to 0.85 rad (48.7 degrees). If set, it overrides the configuration file.</dd> 
<dt><b>-dll_bw_hz=</b><i>&lt;dll_bw_hz&gt;</i></dt> 
<dd>If defined, bandwidth of the DLL low pass filter, in Hz (overrides the configuration file).</dd> 
<dt><b>-pll_bw_hz=</b><i>&lt;pll_bw_hz&gt;</i></dt> 
<dd>If defined, bandwidth of the PLL low pass filter, in Hz (overrides the configuration file).</dd> 
<dt><b>-RINEX_version=</b><i>&lt;version&gt;</i></dt> 
<dd>If defined, specifies the RINEX version (2.11 or 3.02). Default: &quot;3.02&quot;. Overrides the configuration file.</dd> 
<dt><b>-version</b></dt> 
<dd>Print program version and exit.</dd> 
<dt><b>-help</b></dt> 
<dd>Print all the available commandline flags and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>volk_gnsssdr_profile</b>(1)</p>
<dl> 
<dt>Examples of configuration files available at: ${prefix}/share/gnss-sdr/conf, where ${prefix} uses to be /usr or /usr/local.</dt> 
 
<dt>Check https://gnss-sdr.org for more information.</dt> 

</dl> <h2>BUGS</h2>
<p>Please report bugs at https://github.com/gnss-sdr/gnss-sdr/issues</p> <h2>AUTHOR</h2>
<p>Carles Fernandez-Prades (carles.fernandez@cttc.es)</p>
<dl> 
<dt>This software package has been developed at CTTC (Centre Tecnologic de Telecomunicacions de Catalunya, https://www.cttc.cat) with contributions from around the world.</dt> 

</dl>
