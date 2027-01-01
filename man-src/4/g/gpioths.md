---
title: "gpioths(4)"
name: "gpioths"
section: "4"
letter: "g"
url: "/docs/linux/man/4-gpioths/"
description: "gpioths – driver for DHTxx and AM320x temperature and humidity sensors"
---

<p><code>gpioths</code> – driver for DHTxx and AM320x temperature and humidity sensors</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device gpioths</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>gpioths_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>gpioths</code> driver supports the DHTxx and AM320x family of temperature and humidity sensors. The driver automatically reads the values from the sensor once every 5 seconds, and makes the results available via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables.</p> <h2>HARDWARE</h2>
<p>The <code>gpioths</code> driver provides support for the following devices:</p>

<table> <tr> <td>DHT11</td> <td>DHT12</td> </tr> <tr> <td>DHT21</td> <td>DHT22</td> </tr> <tr> <td>AM3201</td> <td>AM3202</td> </tr>
</table>
<p>The supported devices are all similar to each other, varying primarily in accuracy and resolution. The devices require a single wire for data communications, using a custom protocol which is not compatible with Maxim's 1-wire(tm). The AM320x devices also support connection to an i2c bus, but this driver supports only the single-wire connection option.</p> <h2>SYSCTL VARIABLES</h2>
<p>Sysctl variables are used to access the most recent temperature and humidity measurements.</p>
<dl> 
<dt><var>dev.gpioths.&lt;unit&gt;.temp</var></dt> 
<dd>The current temperature in integer deciKelvins. Note that <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) will convert those units to display in decimal degrees Celcius.</dd> 
<dt><var>dev.gpioths.&lt;unit&gt;.hum</var></dt> 
<dd>The current relative humidity, as an integer percentage.</dd> 
<dt><var>dev.gpioths.&lt;unit&gt;.fails</var></dt> 
<dd>The number of failed attempts to communicate with the sensor since the last good access. Cleared whenever a set of measurements is successfully retrieved.</dd>
</dl> <h2>FDT CONFIGURATION</h2>
<p>On an fdt(4) based system, a <code>gpioths</code> device node is typically defined directly under the root node, or under a simplebus node that represents a collection of devices on a board.</p>
<p>The following properties are required in the <code>gpioths</code> device subnode:</p>
<dl> 
<dt><var>compatible</var></dt> 
<dd>Must be &quot;dht11&quot;.</dd> 
<dt><var>gpios</var></dt> 
<dd>A reference to the gpio device and pin for data communications.</dd>
</dl> <h3>Example of adding a sensor with an overlay</h3> <pre>/dts-v1/;
/plugin/;
#include &lt;dt-bindings/gpio/gpio.h&gt;

/ {
    compatible = &quot;wand,imx6q-wandboard&quot;;
};

&amp;{/} {
    dht0 {
        compatible = &quot;dht11&quot;;
        gpios = &lt;&amp;gpio5 15 GPIO_ACTIVE_HIGH&gt;;
    };
};</pre> <h2>HINTS CONFIGURATION</h2>
<p>On a device.hints(5) based system, such as <code>MIPS</code>, these values are configurable for <code>gpioths</code>:</p>
<dl> 
<dt><var>hint.gpioths.&lt;unit&gt;.at</var></dt> 
<dd>The gpiobus(4) instance the <code>gpioths</code> instance is attached to.</dd> 
<dt><var>hint.gpioths.pins</var></dt> 
<dd>A bitmask with a single bit set to indicate which gpio pin on the gpiobus(4) to use for data communications.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fdt(4), gpiobus(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>gpioths</code> driver first appeared in FreeBSD 11.1.</p>
