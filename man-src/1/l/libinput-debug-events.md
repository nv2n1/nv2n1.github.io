---

title: "libinput-debug-events(1)"
name: "libinput-debug-events"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-debug-events/"
description: "libinput-debug-events – debug helper for libinput"
---

<p>libinput-debug-events – debug helper for libinput</p> <h2>SYNOPSIS</h2>
<p>libinput debug-events [options]</p><p>libinput debug-events [options] --udev &lt;seat&gt;</p><p>libinput debug-events [options] [--device] /dev/input/event0 [/dev/input/event1...]</p><h2>DESCRIPTION</h2>
<p>The <b>libinput debug-events</b> tool creates a libinput context and prints all events from these devices.</p>
<p>This is a debugging tool only, its output may change at any time. Do not rely on the output.</p>
<p>This tool usually needs to be run as root to have access to the /dev/input/eventX nodes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--device <i>/dev/input/event0</i></b></dt> 
<dd>Use the given device(s) with the path backend. The <b>--device</b> argument may be omitted.</dd> 
<dt><b>--grab</b></dt> 
<dd>Exclusively grab all opened devices. This will prevent events from being delivered to the host system.</dd> 
<dt><b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>--quiet</b></dt> 
<dd>Only print libinput messages, don't print anything from this tool. This is useful in combination with --verbose for internal state debugging.</dd> 
<dt><b>--show-keycodes</b></dt> 
<dd>Key events shown by this tool are partially obfuscated to avoid passwords and other sensitive information showing up in the output. Use the <b>--show-keycodes</b> argument to make all keycodes visible.</dd> 
<dt><b>--udev <i>&lt;seat&gt;</i></b></dt> 
<dd>Use the udev backend to listen for device notifications on the given seat. The default behavior is equivalent to --udev &quot;seat0&quot;.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Use verbose output</dd>
</dl> <h3>libinput configuration options</h3>
<dl> 
<dt><b>--apply-to=&quot;pattern&quot;</b></dt> 
<dd>Configuration options are only applied where the device name matches the pattern. This pattern has no effect on the <b>--disable-sendevents</b> option.</dd> 
<dt><b>--disable-sendevents=&quot;pattern&quot;</b></dt> 
<dd>Set the send-events option to disabled for the devices matching patterns. This option is not affected by the <b>--apply-to=&quot;pattern&quot;</b> option.</dd> 
<dt><b>--enable-drag|--disable-drag</b></dt> 
<dd>Enable or disable tap-and-drag</dd> 
<dt><b>--enable-drag-lock|--disable-drag-lock</b></dt> 
<dd>Enable (in timeout mode) or disable drag-lock <b>--enable-drag-lock=[sticky|timeout]</b> Enable drag-lock in sticky or timeout mode</dd> 
<dt><b>--enable-dwt|--disable-dwt</b></dt> 
<dd>Enable or disable disable-while-typing</dd> 
<dt><b>--enable-dwtp|--disable-dwtp</b></dt> 
<dd>Enable or disable disable-while-trackpointing</dd> 
<dt><b>--enable-left-handed|--disable-left-handed</b></dt> 
<dd>Enable or disable left handed button configuration</dd> 
<dt><b>--enable-middlebutton|--disable-middlebutton</b></dt> 
<dd>Enable or disable middle button emulation</dd> 
<dt><b>--enable-natural-scrolling|--disable-natural-scrolling</b></dt> 
<dd>Enable or disable natural scrolling</dd> 
<dt><b>--enable-scroll-button-lock|--disable-scroll-button-lock</b></dt> 
<dd>Enable or disable the scroll button lock</dd> 
<dt><b>--enable-tap|--disable-tap</b></dt> 
<dd>Enable or disable tap-to-click</dd> 
<dt><b>--set-area=&quot;x1/y1 x2/y2&quot;</b></dt> 
<dd>Set the tablet area to the rectangle described by the two points x1/y1 and x2/y2. All coordinates must be in the range [0.0, 1.0].</dd> 
<dt><b>--set-calibration=&quot;1.0 0.0 0.0 0.0 1.0 0.0&quot;</b></dt> 
<dd>Set the first 6 elements of a 3x3 matrix to use for calibration. The third row of the matrix is always &quot;0.0 0.0 0.1&quot;.</dd> 
<dt><b>--set-click-method=[none|clickfinger|buttonareas]</b></dt> 
<dd>Set the desired click method</dd> 
<dt><b>--set-clickfinger-map=[lrm|lmr]</b></dt> 
<dd>Set button mapping for clickfinger</dd> 
<dt><b>--set-custom-points=&quot;&lt;value&gt;;...;&lt;value&gt;&quot;</b></dt> 
<dd>Sets the n points defining a custom acceleration function The points are defined in a semicolon-separated list of floating point non-negative numbers. Defaults to &quot;0.0;1.0&quot;. This only applies to the custom profile.</dd> 
<dt><b>--set-custom-step=&lt;value&gt;</b></dt> 
<dd>Sets the distance along the x-axis between each point, starting from 0. Defaults to 1.0. This only applies to the custom profile.</dd> 
<dt><b>--set-custom-type=[fallback|motion|scroll]</b></dt> 
<dd>Sets the type of the custom acceleration function. Defaults to fallback. This only applies to the custom profile.</dd> 
<dt><b>--set-eraser-button-button=[BTN_STYLUS|BTN_STYLUS2|BTN_STYLUS3]</b></dt> 
<dd>Sets the eraser button button to the given tablet tool button. Only takes effect if combined with <b>--set-eraser-button-mode=on-button-down.</b></dd> 
<dt><b>--set-eraser-button-mode=[default|on-button-down]</b></dt> 
<dd>Sets the eraser button mode to the given mode.</dd> 
<dt><b>--set-pressure-range=&lt;min&gt;:&lt;max&gt;</b></dt> 
<dd>Set the tablet tool pressure range to min:max. min and max must be in range [0.0, 1.0].</dd> 
<dt><b>--set-profile=[adaptive|flat|custom]</b></dt> 
<dd>Set pointer acceleration profile</dd> 
<dt><b>--set-rotation-angle=&lt;degrees&gt;</b></dt> 
<dd>Set the rotation angle in degrees (0 to 360).</dd> 
<dt><b>--set-scroll-button=BTN_MIDDLE</b></dt> 
<dd>Set the button to the given button code</dd> 
<dt><b>--set-scroll-method=[none|twofinger|edge|button]</b></dt> 
<dd>Set the desired scroll method</dd> 
<dt><b>--set-sendevents=[disabled|enabled|disabled-on-external-mouse]</b></dt> 
<dd>Set the given sendevents mode. This option overrides <b>--disable-sendevents=&quot;pattern&quot;</b> for any devices it matches via the <b>--apply-to=&quot;pattern&quot;</b> option.</dd> 
<dt><b>--set-speed=&lt;value&gt;</b></dt> 
<dd>Set pointer acceleration speed. The allowed range is [-1, 1]. This only applies to the flat or adaptive profile.</dd> 
<dt><b>--set-tap-map=[lrm|lmr]</b></dt> 
<dd>Set button mapping for tapping</dd>
</dl> <h2>NOTES</h2>
<p>Events shown by this tool may not correspond to the events seen by a different user of libinput. This tool initializes a separate context.</p> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
