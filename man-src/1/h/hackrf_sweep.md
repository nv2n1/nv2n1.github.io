---
title: "hackrf_sweep(1)"
name: "hackrf_sweep"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hackrf_sweep/"
description: "hackrf_sweep – control frequency sweep of hackrf"
---

<p>hackrf_sweep – control frequency sweep of hackrf</p> <h2>DESCRIPTION</h2>
<p>hackrf_sweep Usage:</p>
<dl> 
 
<dd>[-h] # this help</dd> 
 
<dd>[-d serial_number] # Serial number of desired HackRF</dd> 
 
<dd>[-a amp_enable] # RX RF amplifier 1=Enable, 0=Disable</dd> 
 
<dd>[-f freq_min:freq_max] # minimum and maximum frequencies in MHz</dd> 
 
<dd>[-p antenna_enable] # Antenna port power, 1=Enable, 0=Disable</dd> 
 
<dd>[-l gain_db] # RX LNA (IF) gain, 0-40dB, 8dB steps</dd> 
 
<dd>[-g gain_db] # RX VGA (baseband) gain, 0-62dB, 2dB steps</dd> 
 
<dd>[-w bin_width] # FFT bin width (frequency resolution) in Hz</dd> 
 
<dd>[-P estimate|measure|patient|exhaustive] # FFTW plan type, default is 'measure'</dd> 
 
<dd>[-1] # one shot mode</dd> 
 
<dd>[-N num_sweeps] # Number of sweeps to perform</dd> 
 
<dd>[-B] # binary output</dd> 
 
<dd>[-I] # binary inverse FFT output</dd> 
 
<dd>[-n] # keep the same timestamp within a sweep</dd> 
 
<dd><b>-r</b> filename # output file</dd>
</dl> <h3>Output fields:</h3>
<dl> 
 
<dd>date, time, hz_low, hz_high, hz_bin_width, num_samples, dB, dB, . . .</dd>
</dl> <h2>SEE ALSO</h2>
<p>The primary source of documentation is the wiki on github:</p>
<p>https://github.com/mossmann/hackrf/wiki</p>
