---
title: "libinput-analyze-per-slot-delta(1)"
name: "libinput-analyze-per-slot-delta"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-analyze-per-slot-delta/"
description: "libinput-analyze-per-slot-delta – analyze the per-event delta movement for touch slots"
---

<p>libinput-analyze-per-slot-delta – analyze the per-event delta movement for touch slots</p> <h2>SYNOPSIS</h2>
<pre><code>libinput analyze per-slot-delta [--help] [options] recording.yml</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput analyze per-slot-delta</b> tool analyzes a recording made with <b>libinput record</b> and prints the delta movement per touch slot.</p>
<p>This is a debugging tool only, its output may change at any time. Do not rely on the output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>--ignore-below=&lt;units or mm&gt;</b></dt> 
<dd>Ignore any movement below the given threshold. The threshold is in mm if <b>--use-mm</b> is selected or in device units otherwise.</dd> 
<dt><b>--show-distance</b></dt> 
<dd>Also show the distance relative to the initial position of the current touch. The distance is mm if <b>--use-mm</b> is selected or in device units otherwise.</dd> 
<dt><b>--threshold=&lt;units or mm&gt;</b></dt> 
<dd>Color any movement above this threshold in red. The threshold is in mm if <b>--use-mm</b> is selected or in device units otherwise.</dd> 
<dt><b>--use-mm</b></dt> 
<dd>Print data in mm instead of device units</dd> 
<dt><b>--use-st</b></dt> 
<dd>Use the single-touch ABS_X/ABS_Y instead of the multitouch axes</dd> 
<dt><b>--use-absolute</b></dt> 
<dd>Print absolute coordinates, not deltas</dd>
</dl> <h2>OUTPUT</h2>
<p>An example output for a single finger touch on a touchpad supporting two slots is below. This output is with the use of the <b>--use-mm</b> flag.</p>

<pre> 0.000000   +0ms TOU:     ++++++     |  ************* |
 0.021900  +21ms TOU: →↘ +1.10/+0.14 |  ************* |
 0.033468  +11ms TOU: →↘ +1.15/+0.19 |  ************* |
 0.043856  +10ms TOU: →↘ +1.76/+0.22 |  ************* |
 0.053237   +9ms TOU: →↘ +2.20/+0.19 |  ************* |</pre><p>The entry <b>++++++</b> indicates a finger has been put down, <b>------</b> indicates the finger has lifted. The left-most column is the absolute timestamp in seconds.microseconds followed by the relative time of the event to the previous event.</p>
<p>The word <b>TOU</b> in this example represents BTN_TOUCH, similar abbreviations exist for BTN_TOOL_DOUBLETAP, BTN_TOOL_TRIPLETAP, BTN_TOOL_QUADTAP, and BTN_TOOL_QUINTTAP.</p>
<p>The arrows indicate the approximate direction on a 16-point compass, in this example EastSouthEast.</p>
<p>Each multitouch slot supported by the hardware has one column, where the column shows asterisk <b>********</b> no finger is down for that slot. Where the column shows spaces only, a finger is down but no data is currently available.</p>
<p>In the above example, the third events occurs ~33ms into the recording, is 11ms after the previous event and has an east south-east direction. The movement for this event was x: 1.15 and y: 0.19 mm. A second finger is not currently down.</p> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
