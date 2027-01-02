---
title: "sndioctl(1)"
name: "sndioctl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndioctl/"
description: "sndioctl – manipulate audio device controls"
---

<p><code>sndioctl</code> – manipulate audio device controls</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sndioctl</code></td> <td>[<code>-dimnqv</code>] [<code>-f</code> <var>device</var>] [<var>command ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sndioctl</code> utility can display or manipulate controls of sndio(7) audio devices, like the output level. The options are as follows:</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Dump the raw list of available controls and exit. Useful as a debugging tool.</dd> 
<dt><code>-f</code> <var>device</var></dt> 
<dd>Use this sndio(7) audio device.</dd> 
<dt><code>-i</code></dt> 
<dd>Display characteristics of requested controls instead of their values.</dd> 
<dt><code>-m</code></dt> 
<dd>Monitor and display audio controls changes.</dd> 
<dt><code>-n</code></dt> 
<dd>Suppress printing of the variable name.</dd> 
<dt><code>-q</code></dt> 
<dd>Suppress all printing when setting a variable.</dd> 
<dt><code>-v</code></dt> 
<dd>Enable verbose mode, a.k.a. multi-channel mode. By default controls affecting different channels of the same stream are disguised as a single mono control to hide details that are not essential.</dd>
</dl>
<p>If no commands are specified, all valid controls are displayed on <i>stdout</i>. Unless <code>-d</code>, <code>-m</code>, <code>-n</code>, or <code>-i</code> are used, displayed lines are valid commands. The set of available controls depends on the audio device.</p>
<p>Commands use the following two formats to display and change controls respectively:</p>

<p><code>[group/]stream[channel].function</code></p>
<p><code>[group/]stream[channel].function=value</code></p>
<p>On the left-hand side are specified the control group (if any), the affected stream name, and the optional channel number. Examples of left-hand side terms:</p>

<p><code>output.level</code></p>
<p><code>output[0].level</code></p>
<p>If the channel number (including the brackets) is omitted, the command is applied to all channels.</p>
<p>Values are numbers between 0 and 1. Two-state controls (switches) take either 0 or 1 as value, typically corresponding to the <i>off</i> and <i>on</i> states respectively.</p>
<p>If a decimal is prefixed by the plus (minus) sign then the given value is added to (subtracted from) the current value of the control. If &quot;!&quot; is used instead of a number, then the switch is toggled.</p> <h2>EXAMPLES</h2>
<p>Increase the <code>level</code> control affecting all <code>output</code> channels by 10% of the maximum:</p>

<p><code>$ sndioctl output.level=+0.1</code></p>
<p>Mute all <code>output</code> channels:</p>

<p><code>$ sndioctl output.mute=1</code></p>
<p>Toggle the above <code>mute</code> control:</p>

<p><code>$ sndioctl output.mute=!</code></p>
<p>Allow audio recording and set all <code>input</code> channels to 50%:</p> <pre># sysctl kern.audio.record=1
$ sndioctl input.mute=0 input.level=0.5</pre> <h2>SEE ALSO</h2>
<p>sioctl_open(3)</p>
