---
title: "amtapetype(8)"
name: "amtapetype"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amtapetype/"
description: "amtapetype – generate a tapetype definition by testing the device directly"
---

<p>amtapetype – generate a tapetype definition by testing the device directly</p> <h2>SYNOPSIS</h2>
<pre><code>amtapetype [-h] [-c] [-f] [-p] [-b blocksize] [-t typename] [-l label] [-o configoption...] [config] [device]</code></pre><h2>DESCRIPTION</h2>
<p><b>amtapetype</b> generates a tapetype entry for Amanda by testing the device directly.</p> <h2>OPTIONS</h2>
<p><br/>
<b>Note</b>
</p><p>The options for <b>amtapetype</b> have changed in version 2.6.1</p>
 <p><b>-h</b></p>
<p>Display the help message.</p>
<p><b>-c</b></p>
<p>Run only the hardware compression detection heuristic test and stop. This takes a few minutes only.</p>
<p><b>-f</b></p>
<p>Run amtapetype even if the loaded volume is already labeled.</p>
<p><b>-p</b></p>
<p>Run only the device property discovery.</p>
<p><b>-b</b><i> blocksize</i></p>
<p>block size to use with the device (default: 32k)</p>
<p><b>-t</b> <i>typename</i></p>
<p>Name to give to the new tapetype definition.</p>
<p><b>-l</b><i> label</i></p>
<p>Label to write on the tape (default is randomly generated).</p>
<p><b>-o </b><b></b><i>configoption</i></p>
<p>See the &quot;CONFIGURATION OVERRIDE&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p>
<p>If a configuration is specified, it is loaded and used to configure the device. Note that global configuration parameters are not applied to the device, so if you need to apply properties to a device to run amtapetype, you should supply those properties in a named <i>device</i> section.</p> <h2>EXAMPLE</h2>
<p>Generate a tapetype definition for your tape device:</p>
 <pre>% amtapetype -f /dev/nst0</pre> <h2>NOTES</h2>
<p>If the device cannot reliably report its comprssion status (and as of this writing, no devices can do so), hardware compression is detected by measuring the writing speed difference of the tape drive when writing an amount of compressable and uncompresseable data. If your tape drive has very large buffers or is very fast, the program could fail to detect hardware compression status reliably.</p>
<p>Volume capacity is determined by writing one large file until an error, interpereted as end-of-tape, is encountered. In the next phase, about 100 files are written to fill the tape. This second phase will write less data, because each filemark consumes some tape. With a little arithmetic, <b>amtapetype</b> calculates the size of these filemarks.</p>
<p>All sorts of things might happen to cause the amount of data written to vary enough to generate a strange file mark size guess. A little more &quot;shoe shining&quot; because of the additional file marks (and flushes), dirt left on the heads from the first pass of a brand new tape, the temperature/humidity changed during the multi-hour run, a different amount of data was written after the last file mark before EOT was reported, etc.</p>
<p>Note that the file mark size might really be zero for whatever device this is, and it was just the measured capacity variation that caused <b>amtapetype</b> to think those extra file marks in pass 2 actually took up space.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
