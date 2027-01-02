---
title: "fbgrab(1)"
name: "fbgrab"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbgrab/"
description: "fbgrab – takes a screenshot using the framebuffer device"
---

<p>fbgrab – takes a screenshot using the framebuffer device</p> <h2>SYNOPSIS</h2>
<p>fbgrab [option...] png-file</p><p>fbgrab -?</p><h2>DESCRIPTION</h2>
<p><b>fbgrab</b> is a wrapper around <b>fbcat</b> which emulates the behaviour of Gunnar Monell's <b>fbgrab</b> utility.</p> <h2>OPTIONS</h2>
<p><b>fbgrab</b> accepts the following options:</p>
<p><b>-c </b><b></b><i>N</i></p>
<p>Grab the /dev/ttyN virtual terminal.</p>
<p><br/>
<b>Note</b>
<br/>
This option might require root privileges (or <i>CAP_SYS_TTY_CONFIG</i> capability).</p> <p><b>-C </b><b></b><i>N</i></p>
<p>Switch to the /dev/ttyN virtual terminal, then wait a few seconds before grabbing it.</p>
<p><br/>
<b>Note</b>
<br/>
This option might require root privileges (or <i>CAP_SYS_TTY_CONFIG</i> capability).</p> <p><b>-d </b><b></b><i>fb-device</i></p>
<p>Use the <i>fb-device</i> framebuffer device.</p><p>By default, the device name is taken from the <i>FRAMEBUFFER</i> environment variable. If it is unset or empty, the default is /dev/fb0.</p> <p><b>-i</b></p>
<p>Enable PNG interlacing.</p>
<p><b>-s </b><b></b><i>N</i></p>
<p>Sleep <i>N</i> seconds before making the screenshot or switching virtual terminals.</p>
<p><b>-?</b></p>
<p>Display help and exit.</p>
<p>Specify <i>png-file</i> as “-” to write to standard output.</p> <h2>UNSUPPORTED OPTIONS</h2>
<p>The following options of Gunnar Monell's <b>fbgrab</b> are recognized but not supported:</p>
<p><b>-f </b><b></b><i>fb-dump-file</i></p>

<p><b>-b </b><b></b><i>N</i></p>

<p><b>-w </b><b></b><i>N</i></p>

<p><b>-h </b><b></b><i>N</i></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-png/">png</a></b>(5), <b>fbcat</b>(1)</p>
