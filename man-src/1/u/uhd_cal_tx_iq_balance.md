---

title: "uhd_cal_tx_iq_balance(1)"
name: "uhd_cal_tx_iq_balance"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uhd_cal_tx_iq_balance/"
description: "uhd_cal_tx_iq_balance – Generate TX IQ Balance Calibration Table for a UHD Device"
---

<p>uhd_cal_tx_iq_balance – Generate TX IQ Balance Calibration Table for a UHD Device</p> <h2>DESCRIPTION</h2>
<p>The Universal Software Radio Peripheral Hardware Drivers handle calibration information. This application reduces TX IQ imbalance within the specified frequency range using transmit leakage into the receive path. Remove all external hardware from the RF antenna ports before using this application. This can take up to several minutes with default settings.</p>
<p>NOTE: This application can only be used with the WBX, SBX, XCVR2450, and RFX daughterboards.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>help message</dd> 
<dt><b>--verbose</b></dt> 
<dd>enable some verbose</dd> 
<dt><b>--args</b> arg</dt> 
<dd>device address args [default = &quot;&quot;]</dd> 
<dt><b>--tx_wave_freq</b> arg (=507123)</dt> 
<dd>Transmit wave frequency in Hz</dd> 
<dt><b>--tx_wave_ampl</b> arg (=0.69999999999999996)</dt> 
<dd>Transmit wave amplitude in counts</dd> 
<dt><b>--tx_gain</b> arg</dt> 
<dd>Tx gain in dB (will use default gain if unspecified)</dd> 
<dt><b>--rx_offset</b> arg (=934400)</dt> 
<dd>RX LO offset from the TX LO in Hz</dd> 
<dt><b>--freq_start</b> arg</dt> 
<dd>Frequency start in Hz (will use beginning of frequency range if unspecified)</dd> 
<dt><b>--freq_stop</b> arg</dt> 
<dd>Frequency stop in Hz (will use end of frequency range if unspecified)</dd> 
<dt><b>--freq_step</b> arg (=7300000)</dt> 
<dd>Step size for LO sweep in Hz</dd> 
<dt><b>--nsamps</b> arg (=10000)</dt> 
<dd>Samples per data capture</dd>
</dl> <h2>SEE ALSO</h2>
<p>UHD documentation: <b>http://files.ettus.com/manual/</b></p>
<p>GR-UHD documentation: <b>http://gnuradio.org/doc/doxygen/page_uhd.html</b></p>
<p>Other UHD programs:</p>
<p><a href="/docs/linux/man/1-uhd_cal_tx_dc_offset/">uhd_cal_tx_dc_offset</a>(1) <a href="/docs/linux/man/1-uhd_cal_rx_iq_balance/">uhd_cal_rx_iq_balance</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms and Nicholas Corgan for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012-2022 Ettus Research, A National Instruments Brand</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
