---
title: "hwmon_ina219(8)"
name: "hwmon_ina219"
section: "8"
letter: "h"
url: "/docs/linux/man/8-hwmon_ina219/"
description: "hwmon_ina219 – Driver for UPS based on INA219"
---

<p>hwmon_ina219 – Driver for UPS based on INA219</p> <h2>SYNOPSIS</h2>
<p>hwmon_ina219 -h</p><p>hwmon_ina219 -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the specific features of the hwmon_ina219 driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><p>The driver implements reading of current and voltage from INA219 by using hwmon sysfs API of the Linux Kernel. There is no other UPS-like logic in there. Based on the measurements of the battery voltage and charging current, the driver makes assumptions of the current state of the system.</p><h2>SUPPORTED HARDWARE</h2>
<p>The <b>hwmon_ina219</b> driver is based on setup with Raspberry PI Compute Module 4 and its baseboard Waveshare CM4-POE-UPS-BASE.</p> <h2>EXTRA ARGUMENTS</h2>
<p>The required parameter for this driver:</p>
<p><b>port</b>=<i>hwmon-dir</i></p>
<p>Path to appropriate /sys/hwmon/hwmonX or <i>auto</i> to detect automatically.</p>
<p>Optional parameters:</p>
<p><b>default.battery.charge.low</b>=<i>low-battery-threshold</i></p>
<p>Threshold for low battery state (in percent).</p>
<p><b>default.battery.voltage.nominal</b>=<i>voltage-value</i></p>
<p>Nominal voltage (V) value of utilized batteries, used to derive their low and high watermark settings (see below). Default: 3.6.</p><p>Known pre-sets include: 3.6, 3.7, 3.8, 3.85.</p> <p><b>default.battery.voltage.low</b>=<i>voltage-value</i></p>
<p>Low voltage (V) value of used batteries. Practically, it denotes depleted batteries. If not given, it is derived from the <b>battery.voltage.nominal</b>.</p>
<p><b>default.battery.voltage.high</b>=<i>voltage-value</i></p>
<p>High voltage (V) value of used batteries. Practically, it denotes fully charged batteries. If not given, it is derived from the <b>battery.voltage.nominal</b>.</p> <h2>INSTALLATION</h2>
<p>This driver is specific to the Linux hwmon API.</p>
<p>When using with the Waveshare CM4-POE-UPS-BASE baseboard, there are few steps to be done to enable access to the INA219 circuit:</p>

<p>1.edit boot/config.txt:</p> <pre>  dtparam=i2c_vc=on
  dtoverlay=i2c-ina219</pre> 
<p>2.create a new device tree overlay file i2c-ina219.dts:</p> <pre>/dts-v1/;
/plugin/;
/ {
    compatible = &quot;brcm,bcm2835&quot;;
    fragment@0 {
        target = &lt;&amp;i2c_csi_dsi&gt;;
        __overlay__ {
            #address-cells = <b>(1)</b>;
            #size-cells = <b>(2)</b>;
            ina219@43 {
                status = &quot;okay&quot;;
                compatible = &quot;ti,ina219&quot;;
                reg = &lt;0x43&gt;;
                shunt-resistor = <b>(3)</b>;  // R100
            };
        };
    };
};</pre> 
<p>3.convert i2c-ina219.dts to dtbo and place it into /boot/overlays:</p> <pre>$ dtc -@ -I dts -O dtb -o /boot/overlays/i2c-ina219.dtbo i2c-ina219.dts</pre> 
<p>4.configure hwmon_ina219 UPS driver for NUT (ups.conf):</p> <pre>[ina219]
driver = hwmon_ina219
port = auto</pre> <h2>KNOWN ISSUES AND BUGS</h2>
<p>The driver shutdown function is not implemented.</p> <h2>AUTHORS</h2>
<p>Andrew Anderson &lt;aander07@gmail.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>•Initial pull requests adding this driver:</p>
<p>•https://github.com/networkupstools/nut/pull/2430</p>

<p>•https://github.com/networkupstools/nut/issues/2378</p> 
<p>•Baseboard with INA219: https://www.waveshare.com/wiki/CM4-POE-UPS-BASE</p>

<p>•TI INA219: https://www.ti.com/lit/ds/symlink/ina219.pdf</p>

<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
