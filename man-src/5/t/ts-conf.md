---
title: "ts.conf(5)"
name: "ts-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-ts-conf/"
description: "ts.conf – Configuration file for tslib, controlling touch screens for embedded devices."
---

<p>ts.conf – Configuration file for tslib, controlling touch screens for embedded devices.</p> <h2>DESCRIPTION</h2>
<p>The idea of tslib is to have a core library that provides standard services, and a set of plugins to manage the conversion and filtering as needed.</p>
<p>The plugins for a particular touchscreen are loaded automatically by the library under the control of a static configuration file, /etc/ts.conf. /etc/ts.conf gives the library basic configuration information. Each line specifies one module, and the parameters for that module. The modules are loaded in order, with the first one processing the touchscreen data first. For example:</p>
 <pre>  module_raw input
  module variance delta=30
  module dejitter delta=100
  module linear
   </pre> <h2>ENVIRONMENT VARIABLES</h2>
<p>Latest versions of the Xorg tslib input driver use <b>hal</b> to configure the touchscreen within Xorg. Environment variables are only needed for the tslib commands.</p>
<p><b>TSLIB_TSDEVICE</b></p>
<p>If the default touchscreen device cannot be found, set the <b>TSLIB_TSDEVICE</b> environment variable to the touchscreen device to use.</p><p>Default when using ts_setup(): We try to open /dev/input/ts, /dev/input/touchscreen and /dev/touchscreen/ucb1x00 and on Linux, we then scan /dev/input/event* for the first device with property INPUT_PROP_DIRECT.</p> <p><b>TSLIB_CONSOLEDEVICE</b></p>
<p>Tslib default console device.</p><p>Default: /dev/tty</p> <p><b>TSLIB_CALIBFILE </b></p>
<p>Stores calibration data obtained using ts_calibrate.</p><p>Default: /etc/pointercal</p> <p><b>TSLIB_CONFFILE</b></p>
<p>Set a different location for the ts.conf configuration file itself.</p><p>Default; /etc/ts.conf.</p> <p><b>TSLIB_FBDEVICE</b></p>
<p>Framebuffer device to use for the touchscreen support.</p><p>Default: /dev/fb0.</p> <p><b>TSLIB_PLUGINDIR</b></p>
<p>Plugin directory for tslib.</p><p>Default: /usr/lib/$triplet/ts0/ where triplet is the MultiArch path, e.g. arm-linux-gnueabi.</p> <h2>MODULE PARAMETERS</h2>
<p><b>dejitter</b></p>
<p>Removes jitter on the X and Y co-ordinates. This is achieved by applying a weighted smoothing filter. The latest samples have most weight; earlier samples have less weight. This allows one to achieve 1:1 input-&gt;output rate.</p>
<p>•<b>delta</b></p><p>Squared distance between two samples ((X2-X1)^2 + (Y2-Y1)^2) that defines the quick motion threshold. If the pen moves quick, it is not feasible to smooth pen motion, besides quick motion is not precise anyway; so if quick motion is detected the module just discards the backlog and simply copies input to output.</p> <p><b>linear</b></p>
<p>Linear scaling module, primarily used for conversion of touch screen co-ordinates to screen co-ordinates.</p>
<p>•<b>rot</b></p><p>Rotation of touch coorinates. 0=no, 1=CW, 2=UD, 3=CCW. Default: the screen-rotation that was used with ts_calibrate (-r option).</p> 
<p>•<b>xyswap</b></p><p>Interchange the X and Y co-ordinates -- no longer used or needed if the new linear calibration utility ts_calibrate is used.</p> 
<p>•<b>pressure_offset</b></p><p>Offset applied to the pressure value. Default: 0.</p> 
<p>•<b>pressure_mul</b></p><p>Factor to multiply the pressure value with. Default: 1.</p> 
<p>•<b>pressure_div</b></p><p>Value to divide the pressure value by. Default: 1.</p>
 <p><b>iir</b></p>
<p>Infinite impulse response filter. Similar to dejitter, this is a smoothing filter to remove low-level noise. There is a trade-off between noise removal (smoothing) and responsiveness. The parameters N and D specify the level of smoothing in the form of a fraction (N/D).</p>
<p>•<b>N</b></p><p>numerator of the smoothing fraction. Default: 0.</p> 
<p>•<b>D</b></p><p>denominator of the smoothing fraction. Default: 1.</p> <p><b>pthres</b></p>
<p>Pressure threshold filter. Given a release is always pressure 0 and a press is always &gt;= 1, this discards samples below / above the specified pressure threshold.</p>
<p>•<b>pmin</b></p><p>Minimum pressure value for a sample to be valid. Default: 1.</p> 
<p>•<b>pmax</b></p><p>Maximum pressure value for a sample to be valid. Default: INT_MAX.</p>
 <p><b>debounce</b></p>
<p>Simple debounce mechanism that drops input events for the specified time after a touch gesture stopped.</p>
<p>•<b>drop_threshold</b></p><p>drop events up to this number of milliseconds after the last release event. Default: 0.</p>
 <p><b>skip</b></p>
<p>Skip nhead samples after press and ntail samples before release. This should help if for the device the first or last samples are unreliable.</p>
<p>•<b>nhead</b></p><p>Number of events to drop after pressure. Default: 1.</p> 
<p>•<b>ntail</b></p><p>Number of events to drop before release. Default: 1.</p>
 <p><b>median</b></p>
<p>Similar to what the variance filter does, the median filter suppresses spikes in the gesture.</p>
<p>•<b>depth</b></p><p>Number of samples to apply the median filter to. Default: 3.</p>
 <p><b>invert</b></p>
<p>Invert values in X and/or Y direction around a given value.</p>
<p>•<b>x0</b></p><p>X-axis (horizontal) value around which to invert. Default: 0.</p> 
<p>•<b>y0</b></p><p>Y-axis (horizontal) value around which to invert. Default: 0.</p>
 <p><b>lowpass</b></p>
<p>simple exponential averaging lowpass filter</p>
<p>•<b>factor</b></p><p>floating point values betwenn 0 and 1. Default: 0.4.</p> 
<p>•<b>threshold</b></p><p>x or y minimum distance between two samples to start applying the filter. Default: 2.</p>
 <p><b>evthres</b></p>
<p>Number of samples needed from the device after considered a valid touch. This filter will drop a tapping when too little samples are between &quot;down&quot; and &quot;up&quot;.</p>
<p>•<b>N</b></p><p>Minimum number of events needed between &quot;down&quot; and &quot;up&quot;. Default: 5.</p>
 <p><b>variance</b></p>
<p>Tries to do it's best in order to filter out random noise coming from touchscreen ADCs. This is achieved by limiting the sample movement speed to some value (e.g. the pen is not supposed to move quicker than some threshold).</p><p>This is a greedy filter, e.g. it gives less samples on output than receives on input. There is <b>no multitouch</b> support for this filter.</p>

<p>•<b>delta</b></p><p>Set the squared distance in touchscreen units between previous and current pen position (e.g. (X2-X1)^2 + (Y2-Y1)^2). This defines the criteria for determining whenever two samples are near or far to each other.</p>
<p>If the distance between previous and current sample is far, the sample is marked as potential noise. This doesn't mean yet that it will be discarded; if the next reading will be close to it, this will be considered just a regular quick motion event, and it will sneak to the next layer. Also, if the sample after the potential noise is far from both previously discussed samples, this is also considered a quick motion event and the sample sneaks into the output stream.</p> <p><b>hardware</b> <b>support</b></p>
<p><br/>
On Linux, use the <b>module_raw input</b> if you can. The other raw access modules are device specific userspace drivers. If you need one of those, enable it explicitly when building tslib. The list of modules enabled by default might shrink in the future. <b>module_raw input</b> supports multitouch (MT) too.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>module_raw</b></td> <td><b>supported devices</b></td> <td><b>interface</b></td> <td><b>platforms</b></td> <td><b>MT</b></td> <td><b>how to enable</b></td> </tr> <tr> <td>input</td> <td>all with Linux evdev drivers</td> <td>any (driver) /dev/input/</td> <td>Linux, FreeBSD</td> <td>yes</td> <td>enabled by default</td> </tr> <tr> <td>arctic2</td> <td>IBM Arctic II</td> <td>.</td> <td>Linux, BSD, Hurd, Haiku</td> <td>no</td> <td>--enable-arctic2</td> </tr> <tr> <td>collie</td> <td>Sharp Zaurus SL-5000d/SL-5500</td> <td>.</td> <td>Linux, BSD, Hurd, Haiku</td> <td>no</td> <td>--enable-collie</td> </tr> <tr> <td>corgi</td> <td>Sharp Zaurus SL-C700</td> <td>.</td> <td>Linux, BSD, Hurd, Haiku</td> <td>no</td> <td>--enable-corgi</td> </tr> <tr> <td>dmc_dus3000</td> <td>DMC DUS Series (DUS3000, ...)</td> <td>UART</td> <td>Linux</td> <td>no</td> <td>--enable-dmc_dus3000</td> </tr> <tr> <td>dmc</td> <td>DMC (others)</td> <td>.</td> <td>Linux, BSD, Hurd, Haiku</td> <td>no</td> <td>--enable-dmc</td> </tr> <tr> <td>galax</td> <td>eGalax 100, 112, 210</td> <td>any (driver)</td> <td>Linux, BSD</td> <td>no</td> <td>--enable-galax</td> </tr> <tr> <td>h3600</td> <td>Compaq IPAQ</td> <td>.</td> <td>Linux, BSD, Hurd, Haiku</td> <td>no</td> <td>--enable-h3600</td> </tr> <tr> <td>mk712</td> <td>Hitachi Webpad</td> <td>.</td> <td>Linux, BSD, Hurd, Haiku</td> <td>no</td> <td>--enable-mk712</td> </tr> <tr> <td>tatung</td> <td>Tatung Webpad</td> <td>.</td> <td>Linux, BSD, Hurd, Haiku</td> <td>no</td> <td>--enable-tatung</td> </tr> <tr> <td>touchkit</td> <td>Touchkit SAT4000UR</td> <td>RS232</td> <td>Linux, BSD, Hurd</td> <td>no</td> <td>enabled by default</td> </tr> <tr> <td>ucb1x00</td> <td>UCB1x00 Touchscreens</td> <td>.</td> <td>Linux, BSD, Hurd, Haiku</td> <td>no</td> <td>--enable-ucb1x00</td> </tr> <tr> <td>waveshare</td> <td>Waveshare Touchscreens</td> <td>/dev/hidrawX</td> <td>Linux</td> <td>no</td> <td>enabled by default</td> </tr> <tr> <td>cy8mrln_palmpre</td> <td>in Palm Pre/Pre Plus/Pre 2</td> <td>.</td> <td>Linux</td> <td>no</td> <td>--enable-cy8mrln-palmpre</td> </tr> <tr> <td>one_wire_ts_input</td> <td>FriendlyARM one-wire touch screen</td> <td>.</td> <td>Linux</td> <td>no</td> <td>--enable-one-wire-ts-input</td> </tr> <tr> <td>input_evdev</td> <td>Linux evdev drivers (libevdev)</td> <td>.</td> <td>Linux</td> <td>yes</td> <td>--enable-input-evdev</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ts_calibrate/">ts_calibrate</a></b>(1), <b><a href="/docs/linux/man/1-ts_test/">ts_test</a></b>(1), <b><a href="/docs/linux/man/1-ts_test_mt/">ts_test_mt</a></b>(1)</p>
