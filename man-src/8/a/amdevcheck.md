---
title: "amdevcheck(8)"
name: "amdevcheck"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amdevcheck/"
description: "amdevcheck – Validate an Amanda device and volume."
---

<p>amdevcheck – Validate an Amanda device and volume.</p> <h2>SYNOPSIS</h2>
<pre><code>amdevcheck [--label] [-properties list] [-o configoption...] config [device-name]</code></pre><h2>DESCRIPTION</h2>
<p><b>Amdevcheck</b> provides a way to check that a particular Amanda device is accessible, whether or not it contains a volume, and whether or not that volume is labeled. Some devices can't distinguish between all of these cases; a missing volume and an unlabeled volume might generate the same error code, for example. In those cases, this tool reports all possible causes of the error. Optionally this tools lists the properties for the device.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda. See <b><a href="/docs/linux/man/7-amanda-devices/">amanda-devices</a></b>(7) for more information on devices.</p> <h2>OPTIONS</h2>
<p><i>config</i></p>
<p>Amanda configuration to use. Note that <b>amdevcheck</b> ignores any tape changer configuration.</p>
<p><i>device</i></p>
<p>Amanda device to use. This option overrides any tapedev configuration specified in the configuration file.</p>
<p><i>--label</i></p>
<p>Get the device's label. If this option is given, the usual check output is omitted, and the label of the loaded volume is printed to stdout. Returns with error if the label is not found.</p>
<p><i>--properties [list]</i></p>
<p>List device properties. If this option is given, the usual check output is omitted, and property values are printed to stdout, one per line, as a property name, followed by '=', followed by the property value. Returns with error if properties are not available.</p><p>If <i>list</i> is given, it is treated as a comma-separated list of properties to display. If it is omitted, all supported properties are displayed.</p> <p><b>-o </b><b></b><i>configoption</i></p>
<p>See the &quot;CONFIGURATION OVERRIDE&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p> <h2>OUTPUT</h2>
<p><b>amdevcheck</b> exit with code 0 if the device is working of if it get an expected error, look at the MESSAGE line for the error. It exit with code 1 if it get an unexpected error.</p>
<p><b>Amdevcheck</b> returns one or more of the following lines. If multiple lines appear, then at least one, but not necessarily all of the messages apply. This situation can occur when working with hardware or operating systems which cannot distinguish, for example, between a malfunctioning drive and a functional but unloaded drive.</p>
<p><b>SUCCESS</b></p>
<p>A tape is ready.</p>
<p><b>DEVICE_ERROR</b></p>
<p>A device error has occurred.</p>
<p><b>DEVICE_BUSY</b></p>
<p>The device is busy.</p>
<p><b>VOLUME_MISSING</b></p>
<p>No tape is loaded in the drive.</p>
<p><b>VOLUME_UNLABELED</b></p>
<p>The tape in the drive is unlabeled.</p>
<p><b>VOLUME_ERROR</b></p>
<p>A volume error has occurred.</p>
<p><b>MESSAGE</b> <i>text</i></p>
<p>Where text provides a human-readable description of the problem.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/7-amanda-devices/">amanda-devices</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Ian Turner</b> &lt;ian@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
