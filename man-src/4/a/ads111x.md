---
title: "ads111x(4)"
name: "ads111x"
section: "4"
letter: "a"
url: "/docs/linux/man/4-ads111x/"
description: "ads111x – driver for ADS101x and ADS111x i2c analog to digital converters"
---

<p><code>ads111x</code> – driver for ADS101x and ADS111x i2c analog to digital converters</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ads111x</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ads111x_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ads111x</code> driver provides support for the ADS101x/ADS111x family of analog to digital converter (ADC) devices. The supported devices are all similar to each other, varying in features such as resolution and number of input channels. The devices offer a number of configuration options which can be set via hints, FDT data, and <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p>
<p><a href="/docs/linux/man/8-sysctl/">Sysctl</a>(8) provides access to the voltage measurements made by the device. Each time the <var>dev.ads111x.&lt;unit&gt;.&lt;channel&gt;.voltage</var> variable is accessed for a given channel, the driver switches the chip's internal mux to choose the right input pins for that channel, directs it to make a single measurement, and returns the measured value in microvolts. The amount of time required to make the measurement is a function of the sampling rate configured for the device. While device is directed to make a single measurement, it still averages the input values for the same amount of time as it would to emit one sample if it were in continuous mode. For example, if the sample rate were configured as 125 samples per second, a single measurement would require 8 milliseconds.</p>
<p>For devices that support multiple input pins, the device datasheet describes mux settings to control how those pins are interpeted when making either single-ended or differential measurements. There are eight possible ways to combine the inputs from the four pins. The <code>ads111x</code> driver models that by creating a separate output channel for each of the eight combinations. To make a measurement on a given pin or pair of pins, you simply access the voltage variable for the channel number that corresponds the mux setting number (0 through 7) shown in the datasheet. When the driver is configured with hints or FDT data, it creates sysctl variables for just the channels specified in the config data. When there is no channel config data, it creates all eight possible channels so that you can access whichever one(s) you need.</p>
<p>For devices that include an <var>alert</var> output pin, the <code>ads111x</code> driver does not directly support the pin in terms of sensing or acting on changes in the pin state. However, you may connect the pin to a gpio input or fan controller or other external device, and use the driver's sysctl variables to configure behavior and threshold values for the pin. The driver avoids perturbing your settings as it does other manipulations to the config register.</p> <h2>SYSCTL VARIABLES</h2>
<p>Sysctl variables are used to access the voltage measurements, and to change the configuration of the channels. All writeable variables may also be set as loader(8) tunables. Channel numbers in these sysctl variables range from 0 through 7.</p>
<dl> 
<dt><var>dev.ads111x.&lt;unit&gt;.config</var></dt> 
<dd>Provides access to the configuration register bits that control the alert pin configuration. Other bits which are controlled by the driver are masked out, and cannot be viewed or changed using this variable.</dd> 
<dt><var>dev.ads111x.&lt;unit&gt;.lo_thresh</var></dt> 
<dd>Sets the low threshold for activating the alert pin.</dd> 
<dt><var>dev.ads111x.&lt;unit&gt;.hi_thresh</var></dt> 
<dd>Sets the high threshold for activating the alert pin.</dd> 
<dt><var>dev.ads111x.&lt;unit&gt;.&lt;channel&gt;.rate_index</var></dt> 
<dd>Sets the sample rate for the channel. The device datasheet documents eight available sample rates, chosen by setting a value of 0 through 7 into the corresponding control register bits. This variable sets the value used for those bits when making a measurement on the given channel. <p>Because measurements are always made in single-shot mode, think of this variable as controlling the averaging time for a single sample; the time to make a measurement is 1 / samplerate.</p> </dd> 
<dt><var>dev.ads111x.&lt;unit&gt;.&lt;channel&gt;.gain_index</var></dt> 
<dd>Sets the programmable gain amplifier for the channel on devices which have an internal amplifier. The device datasheet documents eight available gain values, chosen by setting a value of 0 through 7 into the corresponding control register bits. This variable sets the value used for those bits when making a measurement on the given channel.</dd> 
<dt><var>dev.ads111x.&lt;unit&gt;.&lt;channel&gt;.voltage</var></dt> 
<dd>Reading this variable causes the device to make a measurement on the corresponding input pin(s) and return the voltage in microvolts. <p>Note that this variable does not appear when you list multiple sysctl variables -- you must access it specifically by name, because accessing it triggers device I/O.</p> </dd>
</dl> <h2>HARDWARE</h2>
<p>The <code>ads111x</code> driver provides support for the following devices:</p>

<table> <tr> <td>ADS1013</td> <td>ADS1113</td> </tr> <tr> <td>ADS1014</td> <td>ADS1114</td> </tr> <tr> <td>ADS1015</td> <td>ADS1115</td> </tr>
</table> <h2>FDT CONFIGURATION</h2>
<p>On an fdt(4) based system, the <code>ads111x</code> device is defined as a slave device subnode of the i2c bus controller node. All properties documented in the <var>ads1015.txt</var> bindings document can be used with the <code>ads111x</code> device.</p>
<p>The following properties are required in the <code>ads111x</code> device subnode:</p>
<dl> 
<dt><var>compatible</var></dt> 
<dd>One of the following: <table> <tr> <td>“ti,ads1013”</td> <td>“ti,ads1113”</td> </tr> <tr> <td>“ti,ads1014”</td> <td>“ti,ads1114”</td> </tr> <tr> <td>“ti,ads1015”</td> <td>“ti,ads1115”</td> </tr> </table> </dd> 
<dt><var>reg</var></dt> 
<dd>I2c slave address of device.</dd>
</dl>
<p>Specific channels can be configured by adding child nodes to the <code>ads111x</code> node, as described in the standard ads1015.txt bindings document. If no channels are configured, sysctl variables will be created for all possible channels supported by the device type, otherwise only the specified channels are created.</p> <h3>Example including channel configuration</h3> <pre>adc@48 {
    compatible = &quot;ti,ads1115&quot;;
    reg = &lt;0x48&gt;;
    status = &quot;okay&quot;;
    #address-cells = &lt;1&gt;;
    #size-cells = &lt;0&gt;;

    channel@6 {
        reg = &lt;6&gt;;
        ti,gain = &lt;3&gt;;
        ti,datarate = &lt;4&gt;;
    };
    channel@7 {
        reg = &lt;7&gt;;
        ti,gain = &lt;1&gt;;
        ti,datarate = &lt;7&gt;;
    };
};</pre> <h2>HINTS CONFIGURATION</h2>
<p>On a device.hints(5) based system, such as <code>MIPS</code>, these values are configurable for <code>ads111x</code>:</p>
<dl> 
<dt><var>hint.ads111x.&lt;unit&gt;.at</var></dt> 
<dd>The iicbus instance the <code>ads111x</code> instance is attached to.</dd> 
<dt><var>hint.ads111x.&lt;unit&gt;.&lt;channel&gt;.gain_index</var></dt> 
<dd>The amplifier gain, as described above for the sysctl variable <var>dev.ads111x.&lt;unit&gt;.&lt;channel&gt;.gain_index</var>.</dd> 
<dt><var>hint.ads111x.&lt;unit&gt;.&lt;channel&gt;.rate_index</var></dt> 
<dd>The sample rate, as described above for the sysctl variable <var>dev.ads111x.&lt;unit&gt;.&lt;channel&gt;.rate_index</var>.</dd>
</dl>
<p>If no channels are configured, sysctl variables will be created for all possible channels supported by the device type, otherwise only the specified channels are created.</p> <h2>SEE ALSO</h2>
<p>fdt(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>ads111x</code> driver first appeared in FreeBSD 13.0.</p>
