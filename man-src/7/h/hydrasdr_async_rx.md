---
title: "hydrasdr_async_rx(7)"
name: "hydrasdr_async_rx"
section: "7"
letter: "h"
url: "/docs/linux/man/7-hydrasdr_async_rx/"
description: "hydrasdr_async_rx – HydraSDR Async RX Tool."
---

<p>hydrasdr_async_rx – HydraSDR Async RX Tool.</p> <h2>DESCRIPTION</h2>
<p>Receive data to a file.</p> <h2>USAGE</h2>
<p>hydrasdr_async_rx -o &lt;file&gt; [options]</p> <h2>OPTIONS</h2>
<p>Required:</p>
<p>-o &lt;file&gt; Output file for captured data</p>
<p>Optional:</p>
<p>-f &lt;MHz&gt; Set RF frequency in MHz (e.g., 100.5)</p>
<p>-s &lt;SPS&gt; Set sample rate</p>
<p>-B &lt;Hz&gt; Set bandwidth (if supported by device)</p>
<p>-t &lt;type&gt; Set sample type (0=FloatIQ, 1=FloatReal, 2=Int16IQ, 3=Int16Real, 5=Raw)</p>
<p>Gain control (device-specific, in priority order):</p>
<p>-g &lt;value&gt; Set linearity gain (if supported)</p>
<p>-G &lt;value&gt; Set sensitivity gain (if supported)</p>
<p>-l &lt;value&gt; Set LNA gain (if supported)</p>
<p>-r &lt;value&gt; Set RF gain (if supported)</p>
<p>-m &lt;value&gt; Set Mixer gain (if supported)</p>
<p>-F &lt;value&gt; Set Filter gain (if supported)</p>
<p>-v &lt;value&gt; Set VGA gain (if supported)</p>
<p>-a &lt;0/1&gt; LNA AGC off/on (if supported)</p>
<p>-A &lt;0/1&gt; Mixer AGC off/on (if supported)</p>
<p>-b &lt;0/1&gt; Bias-T off/on (default: 0)</p>
<p>-p &lt;0/1&gt; Packing mode: 0=16-bit, 1=12-bit packed (if supported)</p>
<p>-P &lt;port&gt; Select RF port (0-based index)</p>
<p>-D &lt;0/1&gt; Decimation mode: 0=Low Bandwidth (default), 1=High Definition <br/> High Definition uses highest HW sample rate with decimation -h Show help</p>
<p>Note: Connect a device and run with -h for device-specific defaults and ranges.</p> <h2>AUTHORS</h2><p> <b>HydraSDR RFOne</b> <br/> was primarily written by Benjamin VERNOUX.</p> <h2>SEE ALSO</h2>
<p>Package documentation in /usr/share/doc/hydrasdr-tools/</p>
<p>For more information visit https://www.hydrasdr.com</p>
