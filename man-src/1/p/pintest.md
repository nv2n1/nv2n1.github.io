---
title: "pintest(1)"
name: "pintest"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pintest/"
description: "pintest – GPIO Zero pintest tool"
---

<p>pintest – GPIO Zero pintest tool</p>
<p>A utility for testing the GPIO pins on a Raspberry Pi, inspired by pigpio's gpiotest example script, and wiringPi's pintest utility.</p> <h2>SYNOPSIS</h2>
<pre><code>pintest [-h] [--version] [-p PINS] [-s SKIP] [-y] [-r REVISION]</code></pre><h2>DESCRIPTION</h2>
<p>A utility for testing the function of GPIOs on a Raspberry Pi. It is possible to damage the GPIOs on a Pi by passing too much current (or voltage in the case of inputs) through them. The <b>pintest</b> utility can be used to determine if any of the GPIOs on a Pi are broken.</p>
<p>The utility will test all physically exposed GPIOs (those on the main GPIO header) by default, but you may wish to only test a subset, or to exclude certain GPIOs which can be accomplished with the <b>pintest --pins</b> or <b>pintest --skip</b> options.</p>
<p><b>Note:</b></p> <p>You must ensure that nothing is connected to the GPIOs that you intend to test. By default, the utility will prompt you before proceeding, repeating this warning.</p><p>In the event that any GPIO is found to be faulty, it will be reported in the output and the utility will exit with a return code of 1. If all specified GPIOs test fine, the return code is zero.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Show the program's version number and exit</dd>
</dl><dl> 
<dt><b>-p PINS, --pins PINS</b></dt> 
<dd>The pin(s) to test. Can be specified as a comma-separated list of pins. Pin numbers can be given in any form accepted by gpiozero, e.g. 14, GPIO14, BOARD8. The default is to test all pins</dd>
</dl><dl> 
<dt><b>-s SKIP, --skip SKIP</b></dt> 
<dd>The pin(s) to skip testing. Can be specified as comma-separated list of pins. Pin numbers can be given in any form accepted by gpiozero, e.g. 14, GPIO14, BOARD8. The default is to skip no pins</dd>
</dl><dl> 
<dt><b>-y, --yes</b></dt> 
<dd>Proceed without prompting</dd>
</dl><dl> 
<dt><b>-r REVISION, --revision REVISION</b></dt> 
<dd>Force board revision. Default is to autodetect revision of current device. You should avoid this option unless you are very sure the detection is incorrect</dd>
</dl><h2>EXAMPLES</h2>
<p>Test all physically exposed GPIOs on the board:</p> 
<pre>$ pintest
</pre>
<p>Test just the I2C GPIOs without prompting:</p> 
<pre>$ pintest --pins 2,3 --yes
</pre>
<p>Exclude the SPI GPIOs from testing:</p> 
<pre>$ pintest --exclude GPIO7,GPIO8,GPIO9,GPIO10,GPIO11
</pre>
<p>Note that pin numbers can be given in any form accepted by GPIO Zero, e.g. 14, GPIO14, or BOARD8.</p> <h2>SEE ALSO</h2>
<p><b>pinout(1) &lt;https://manpages.debian.org/bookworm/pinout.1.en.html&gt;</b>, <b>gpiozero-env(7) &lt;https://manpages.debian.org/bookworm/gpiozero-env.7.en.html&gt;</b></p> <h2>Author</h2>
<p>Ben Nuttall</p> <h2>Copyright</h2>
<p>2015-2025 Ben Nuttall</p>
