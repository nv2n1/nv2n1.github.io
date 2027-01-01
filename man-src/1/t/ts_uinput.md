---
title: "ts_uinput(1)"
name: "ts_uinput"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ts_uinput/"
description: "ts_uinput – A daemon program creating a tslib-filtered and calibrated input event device"
---

<p>ts_uinput – A daemon program creating a tslib-filtered and calibrated input event device</p>
 <h2>SYNOPSIS</h2>
<pre><code>ts_uinput [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_uinput</b> provides an alternative for using tslib's API in order to get filtered and calibrated touch screen inputs. Using Linux' uinput system, it <b>creates an input event device</b> to be used in your environment. It uses ts_read_mt() and thus supports single and multi touch.</p>

<p><b>-d, --daemonize</b></p>

<p>Start ts_uinput as a daemon and return. The sysfs' input device name of the newly created device is printed to stdout before returning. If --verbose is chosen too, the /dev/input/eventX path to the device node is printed.</p>

<p><b>-v, --verbose</b></p>

<p>Print debug information to stdout and stderr. Only if --daemonize is not chosen. If used together with --daemonize, the path to the created input event device node /dev/input/eventX is printed before the program forks and returns.</p>

<p><b>-n, --name</b></p>

<p>Set the name of the new input event device. Default: <b>ts_uinput</b>.</p>

<p><b>-i, --idev</b></p>

<p>Explicitly choose the original input event device for tslib to use. Default: the environment variable <b>TSLIB_TSDEVICE</b>'s value.</p>

<p><b>-f, --fbdev</b></p>

<p>Explicitly choose the framebuffer device to use. Default: the environment variable <b>TSLIB_FBDEVICE</b>'s value.</p>

<p><b>-s, --slots</b></p>

<p>Explicitly set the possible concurrent touch contacts supported. May be only needed if the original input device doesn't report it.</p>

<p><b>-b, --nofb</b></p>

<p>Read the screen resolution values from the input device, not the framebuffer device.</p>

 <h2>SEE ALSO</h2>
<p>ts.conf (5), ts_calibrate (1), ts_test (1)</p>
