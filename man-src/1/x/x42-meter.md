---
title: "x42-meter(1)"
name: "x42-meter"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x42-meter/"
description: "x42-meter – JACK Audio Meter Collection"
---

<p>x42-meter – JACK Audio Meter Collection</p> <h2>SYNOPSIS</h2>
<pre><code>x42-meter [ OPTIONS ] [ Plugin-ID or URI ]</code></pre><h2>DESCRIPTION</h2>
<p>x42-meter - JACK Meter Collection</p>
<p>This is a standalone JACK application of a collection of LV2 plugins. Use ID <b>-1</b>, <b>-l</b> or <b>--list</b> for a dedicated list of included plugins. By default the first listed plugin (ID 0) is used.</p>
<p>List of available plugins: (ID &quot;Name&quot; URI)</p>
<dl> 
<dt>0</dt> 
<dd>&quot;EBU R128 Meter&quot; http://gareus.org/oss/lv2/meters#EBUr128</dd> 
<dt>1</dt> 
<dd>&quot;K20/RMS Meter (Stereo)&quot; http://gareus.org/oss/lv2/meters#K20stereo</dd> 
<dt>2</dt> 
<dd>&quot;K14/RMS Meter (Stereo)&quot; http://gareus.org/oss/lv2/meters#K14stereo</dd> 
<dt>3</dt> 
<dd>&quot;K12/RMS Meter (Stereo)&quot; http://gareus.org/oss/lv2/meters#K12stereo</dd> 
<dt>4</dt> 
<dd>&quot;BBC Meter (Stereo)&quot; http://gareus.org/oss/lv2/meters#BBCstereo</dd> 
<dt>5</dt> 
<dd>&quot;BBC M-6&quot; http://gareus.org/oss/lv2/meters#BBCM6</dd> 
<dt>6</dt> 
<dd>&quot;DIN Meter (Stereo)&quot; http://gareus.org/oss/lv2/meters#DINstereo</dd> 
<dt>7</dt> 
<dd>&quot;EBU Meter (Stereo)&quot; http://gareus.org/oss/lv2/meters#EBUstereo</dd> 
<dt>8</dt> 
<dd>&quot;Nordic Meter (Stereo)&quot; http://gareus.org/oss/lv2/meters#NORstereo</dd> 
<dt>9</dt> 
<dd>&quot;VU Meter (Stereo)&quot; http://gareus.org/oss/lv2/meters#VUstereo</dd> 
<dt>10</dt> 
<dd>&quot;True-Peak and RMS Meter (Stereo)&quot; http://gareus.org/oss/lv2/meters#TPnRMSstereo</dd> 
<dt>11</dt> 
<dd>&quot;DR-14 - Crest Factor Loudness Range Meter&quot; http://gareus.org/oss/lv2/meters#dr14stereo</dd> 
<dt>12</dt> 
<dd>&quot;Stereo Phase-Correlation Meter&quot; http://gareus.org/oss/lv2/meters#COR</dd> 
<dt>13</dt> 
<dd>&quot;Goniometer&quot; http://gareus.org/oss/lv2/meters#goniometer</dd> 
<dt>14</dt> 
<dd>&quot;Phase/Frequency Wheel&quot; http://gareus.org/oss/lv2/meters#phasewheel</dd> 
<dt>15</dt> 
<dd>&quot;1/3 Octave Spectrum Analyzer&quot; http://gareus.org/oss/lv2/meters#spectr30mono</dd> 
<dt>16</dt> 
<dd>&quot;Stereo/Frequency Scope&quot; http://gareus.org/oss/lv2/meters#stereoscope</dd> 
<dt>17</dt> 
<dd>&quot;Signal Distribution Histogram&quot; http://gareus.org/oss/lv2/meters#SigDistHist</dd> 
<dt>18</dt> 
<dd>&quot;Bit Meter&quot; http://gareus.org/oss/lv2/meters#bitmeter</dd> 
<dt>19</dt> 
<dd>&quot;Surround Level 8&quot; http://gareus.org/oss/lv2/meters#surround8</dd>
</dl>
<p>Usage: All control elements are operated in using the mouse:</p>
<dl> 
<dt>Click+Drag</dt> 
<dd>left/down: decrease, right/up: increase value. Hold the Ctrl key to increase sensitivity.</dd> 
<dt>Shift+Click</dt> 
<dd>reset to default value</dd> 
<dt>Scroll-wheel</dt> 
<dd>up/down by 1 step (smallest possible adjustment for given setting). Rapid continuous scrolling increases the step-size.</dd>
</dl>
<p>The application can be closed by sending a SIGTERM (CTRL+C) on the command-line of by closing the window.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help and exit</dd> 
<dt><b>-j</b>, <b>--jack-name</b> &lt;name&gt;</dt> 
<dd>Set the JACK client name (defaults to plugin-name)</dd> 
<dt><b>-G</b>, <b>--nogui</b></dt> 
<dd>run headless, useful for OSC remote ctrl.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Print list of available plugins and exit</dd> 
<dt><b>-O</b> &lt;port&gt;, <b>--osc</b> &lt;port&gt;</dt> 
<dd>Listen for OSC messages on the given UDP port</dd> 
<dt><b>-p</b> &lt;idx&gt;:&lt;val&gt;, <b>--port</b> &lt;idx&gt;:&lt;val&gt;</dt> 
<dd>Set initial value for given control port</dd> 
<dt><b>-P</b>, <b>--portlist</b></dt> 
<dd>Print control port list on startup</dd> 
<dt><b>--osc-doc</b></dt> 
<dd>Print available OSC commands and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit</dd>
</dl>
<p>See also: &lt;http://gareus.org/oss/lv2/meters&gt; Website: &lt;http://x42-plugins.com/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © GPL 2013-2019 Robin Gareus &lt;robin@gareus.org&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
