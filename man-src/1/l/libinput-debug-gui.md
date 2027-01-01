---
title: "libinput-debug-gui(1)"
name: "libinput-debug-gui"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-debug-gui/"
description: "libinput-debug-gui – visual debug helper for libinput"
---

<p>libinput-debug-gui – visual debug helper for libinput</p> <h2>SYNOPSIS</h2>
<p>libinput debug-gui [options]</p><p>libinput debug-gui [options] --udev &lt;seat&gt;</p><p>libinput debug-gui [options] [--device] /dev/input/event0</p><h2>DESCRIPTION</h2>
<p>The <b>libinput debug-gui</b> tool creates a libinput context and a full-screen GTK window to visualize events processed by libinput. This tool exclusively grabs pointing devices and stops them from interacting with the rest of the GUI.</p>
<p><b>Hit Esc to exit this tool.</b></p>
<p>This is a debugging tool only, its output or behavior may change at any time. Do not rely on the output or the behavior.</p>
<p>This tool usually needs to be run as root to have access to the /dev/input/eventX nodes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--device <i>/dev/input/event0</i></b></dt> 
<dd>Use the given device with the path backend. The <b>--device</b> argument may be omitted.</dd> 
<dt><b>--grab</b></dt> 
<dd>Exclusively grab all opened devices. This will prevent events from being delivered to the host system.</dd> 
<dt><b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>--udev <i>&lt;seat&gt;</i></b></dt> 
<dd>Use the udev backend to listen for device notifications on the given seat. The default behavior is equivalent to --udev &quot;seat0&quot;.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Use verbose output</dd>
</dl>
<p>For libinput configuration options, see <a href="/docs/linux/man/1-libinput-debug-events/">libinput-debug-events</a>(1)</p> <h2>FEATURES</h2>
<dl> 
<dt><b>Cursor movement</b></dt> 
<dd>The cursor is displayed as black triangle. Various markers are displayed in light grey to help debug cusor positioning. The cursor movement is the one as seen by libinput and may not match the cursor movement of the display server.</dd>
</dl>
<p>The unaccelerated cusor motion is displayed as a grey upside-down triangle. The movement of this cursor typically reflects the relative motion in device units and can differ significantly to the normal cursor movement.</p>
<p>The unaccelerated cursor motion is also displayed as a yellow snake. This is the connected set of recent deltas. Unlike the unaccelerated cursor, these coordinates are not clipped to the window.</p>
<dl> 
<dt><b>Button testing</b></dt> 
<dd>Four oblongs are displayed at the bottom. The top three are left, middle, right, the bottom one is for any other button and displays the button name on press.</dd> 
<dt><b>Scrolling</b></dt> 
<dd>The green oblongs show the scrolling in continuous space, the smaller red oblongs the scroll steps in discrete steps.</dd> 
<dt><b>Gestures</b></dt> 
<dd>A set of four horizontal black rings show swipe gestures, with the number of detected fingers filled in. A set of two black rings show pinch gestures, filled when events are detected.</dd> 
<dt><b>Touch and absolute mouse events</b></dt> 
<dd>Touch and absolute mouse events are displayed as red and blue circles, respectively, at the touch point or absolute position.</dd> 
<dt><b>Tablet tools</b></dt> 
<dd>Events from tablet tools show a cyan square at the proximity-in and proximity-out positions. The tool position is shown as circle and increases in radius with increasing pressure or distance. Pressure and distance are also shown in the vertical bar south-east of center. Where tilt is available, the circle changes to an ellipsis to indicate the tilt angle. Relative events from the tablet tool are displayed as a yellow snake, always starting from the center of the window on proximity in. Button events are displayed in the bottom-most button oblong, with the name of the button displayed on press.</dd> 
<dt><b>Tablet pads</b></dt> 
<dd>Button events are displayed in the bottom-most button oblong, with the name of the button displayed on press. Dials, ring and strip events are displayed in the yellow 'IO' symbol, with the position of the ring or strip or the delta of the dial filled in when events are available. The number of the dial, ring or strip is displayed when an event is available.</dd> 
<dt><b>Kernel events</b></dt> 
<dd>Left of the center is a blue ring to debug kernel relative events (REL_X and REL_Y). Each unit is displayed as one arrow in the respective direction. Right of the center is a blue oblong representing the most recently-used touch device. Touch events are displayed as they are read from the kernel.  </dd>
</dl> <h2>NOTES</h2>
<p>Events shown by this tool may not correspond to the events seen by a different user of libinput. This tool initializes a separate context.</p> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
