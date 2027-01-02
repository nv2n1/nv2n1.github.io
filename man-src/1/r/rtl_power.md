---
title: "rtl_power(1)"
name: "rtl_power"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtl_power/"
description: "rtl_power: – wideband spectrum monitor utility"
---

<p>rtl_power: – wideband spectrum monitor utility</p> <h2>DESCRIPTION</h2>
<p>Uses a re-purposed DVB-T receiver as a software defined radio to receive signals in I/Q data form. Written for and incorporated in the osmocom rtl-sdr project.</p> <h2>USAGE</h2>
<p>rtl_power, a simple FFT logger for RTL2832 based DVB-T receivers</p>
<p>This tool gathers signal data over a very wide area of the frequency spectrum, and then that data can be used to find active areas of the spectrum.</p>
<p>Use: rtl_power <b>-f</b> freq_range [-options] [filename]</p>
<p><b>-f</b> lower:upper:bin_size [Hz]</p>
<dl> 
 
<dd>(bin size is a maximum, smaller more convenient bins</dd>
</dl>
<dl> 
<dt>will be used.</dt> 
<dd>valid range 1Hz - 2.8MHz)</dd>
<dd>[-i integration_interval (default: 10 seconds)]</dd> 
 
<dd>(buggy if a full sweep takes longer than the interval)</dd> 
 
<dd>[-1 enables single-shot mode (default: off)] [-e exit_timer (default: off/0)] [-d device_index (default: 0)] [-g tuner_gain (default: automatic)] [-p ppm_error (default: 0)] filename (a '-' dumps samples to stdout)</dd> 
 
<dd>(omitting the filename also uses stdout)</dd></dl> <h3>Experimental options:</h3>
<dl> 
 
<dd>[-w window (default: rectangle)]</dd> 
 
<dd>(hamming, blackman, blackman-harris, hann-poisson, bartlett, youssef)</dd> 
 
<dd>[-c crop_percent (default: 0%, recommended: 20%-50%)]</dd> 
 
<dd>(discards data at the edges, 100% discards everything) (has no effect for bins larger than 1MHz)</dd> 
 
<dd>[-F fir_size (default: disabled)]</dd> 
 
<dd>(enables low-leakage downsample filter,</dd>
</dl>
<dl> 
<dt>fir_size can be 0 or 9.</dt> 
<dd>0 has bad roll off,</dd>
<dd>try with '-c 50%')</dd> 
 
<dd>[-P enables peak hold (default: off)] [-D enable direct sampling (default: off)] [-O enable offset tuning (default: off)]</dd></dl> <h3>CSV FFT output columns:</h3>
<dl> 
 
<dd>date, time, Hz low, Hz high, Hz step, samples, dbm, dbm, ...</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>rtl_power <b>-f</b> 88M:108M:125k fm_stations.csv</dd> 
 
<dd>(creates 160 bins across the FM band,</dd> 
 
<dd>individual stations should be visible)</dd> 
 
<dd>rtl_power <b>-f</b> 100M:1G:1M <b>-i</b> 5m <b>-1</b> survey.csv</dd> 
 
<dd>(a five minute low res scan of nearly everything)</dd> 
 
<dd>rtl_power <b>-f</b> ... <b>-i</b> 15m <b>-1</b> log.csv</dd> 
 
<dd>(integrate for 15 minutes and exit afterwards)</dd> 
 
<dd>rtl_power <b>-f</b> ... <b>-e</b> 1h | gzip &gt; log.csv.gz</dd> 
 
<dd>(collect data for one hour and compress it on the fly)</dd>
</dl> <h3>Convert CSV to a waterfall graphic with:</h3>
<dl> 
 
<dd>http://kmkeen.com/tmp/heatmap.py.txt</dd>
</dl>
<p>rtl_power, a simple FFT logger for RTL2832 based DVB-T receivers</p>
<p>Use: rtl_power <b>-f</b> freq_range [-options] [filename]</p>
<p><b>-f</b> lower:upper:bin_size [Hz]</p>
<dl> 
 
<dd>(bin size is a maximum, smaller more convenient bins</dd>
</dl>
<dl> 
<dt>will be used.</dt> 
<dd>valid range 1Hz - 2.8MHz)</dd>
<dd>[-i integration_interval (default: 10 seconds)]</dd> 
 
<dd>(buggy if a full sweep takes longer than the interval)</dd> 
 
<dd>[-1 enables single-shot mode (default: off)] [-e exit_timer (default: off/0)] [-d device_index (default: 0)] [-g tuner_gain (default: automatic)] [-p ppm_error (default: 0)] filename (a '-' dumps samples to stdout)</dd> 
 
<dd>(omitting the filename also uses stdout)</dd></dl> <h3>Experimental options:</h3>
<dl> 
 
<dd>[-w window (default: rectangle)]</dd> 
 
<dd>(hamming, blackman, blackman-harris, hann-poisson, bartlett, youssef)</dd> 
 
<dd>[-c crop_percent (default: 0%, recommended: 20%-50%)]</dd> 
 
<dd>(discards data at the edges, 100% discards everything) (has no effect for bins larger than 1MHz)</dd> 
 
<dd>[-F fir_size (default: disabled)]</dd> 
 
<dd>(enables low-leakage downsample filter,</dd>
</dl>
<dl> 
<dt>fir_size can be 0 or 9.</dt> 
<dd>0 has bad roll off,</dd>
<dd>try with '-c 50%')</dd> 
 
<dd>[-P enables peak hold (default: off)] [-D enable direct sampling (default: off)] [-O enable offset tuning (default: off)]</dd></dl> <h3>CSV FFT output columns:</h3>
<dl> 
 
<dd>date, time, Hz low, Hz high, Hz step, samples, dbm, dbm, ...</dd> 
 
<dd>rtl_power <b>-f</b> 88M:108M:125k fm_stations.csv</dd> 
 
<dd>(creates 160 bins across the FM band,</dd> 
 
<dd>individual stations should be visible)</dd> 
 
<dd>rtl_power <b>-f</b> 100M:1G:1M <b>-i</b> 5m <b>-1</b> survey.csv</dd> 
 
<dd>(a five minute low res scan of nearly everything)</dd> 
 
<dd>rtl_power <b>-f</b> ... <b>-i</b> 15m <b>-1</b> log.csv</dd> 
 
<dd>(integrate for 15 minutes and exit afterwards)</dd> 
 
<dd>rtl_power <b>-f</b> ... <b>-e</b> 1h | gzip &gt; log.csv.gz</dd> 
 
<dd>(collect data for one hour and compress it on the fly)</dd>
</dl> <h3>Convert CSV to a waterfall graphic with:</h3>
<dl> 
 
<dd>http://kmkeen.com/tmp/heatmap.py.txt</dd>
</dl> <h2>SEE ALSO</h2>
<p>RTL-SDR wiki documentation: <b>http://sdr.osmocom.org/trac/wiki/rtl-sdr</b></p>
<p>Other rtl-sdr programs:</p>
<p>rtl_adsb(1), rtl_eeprom(1), rtl_fm(1), rtl_sdr(1), rtl_tcp(1), rtl_test(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
