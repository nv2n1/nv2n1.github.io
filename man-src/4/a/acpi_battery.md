---
title: "acpi_battery(4)"
name: "acpi_battery"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_battery/"
description: "acpi_battery – ACPI battery management subsystem"
---

<p><code>acpi_battery</code> – ACPI battery management subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>device acpi</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_battery</code> is a driver for battery management features of the ACPI module.</p>
<p>An ACPI-compatible battery device supports either a Control Method Battery interface or a Smart Battery subsystem interface. The former is accessed by the AML (ACPI Machine Language) code control methods, and the latter is controlled directly through the ACPI EC (Embedded Controller) typically via an SMBus interface.</p>
<p>This driver supports the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) and <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) interfaces as well as the devd(8) event notification interface.</p> <h2>IOCTLS</h2>
<p>Every ioctl for the <code>acpi_battery</code> driver takes a single integer value for the battery unit number as an argument, and returns a specific structure for each request. A special unit number <code>ACPI_BATTERY_ALL_UNITS</code> specifies all of the attached units and reports accumulated information.</p>
<dl> 
<dt><code>ACPIIO_BATT_GET_UNITS</code> <var>int</var></dt> 
<dd>Returns the number of battery units in the system. The unit number argument will be ignored.</dd> 
<dt><code>ACPIIO_BATT_GET_BATTINFO</code> <var>struct acpi_battinfo</var></dt> 
<dd>Returns the following: <dl> 
<dt><var>cap</var></dt> 
<dd>Battery capacity in percent,</dd> 
<dt><var>min</var></dt> 
<dd>Remaining battery life in minutes,</dd> 
<dt><var>state</var></dt> 
<dd>Current status of the battery encoded in the following: <dl> 
<dt><code>ACPI_BATT_STAT_DISCHARG</code> (0x0001)</dt> 
<dd>Battery is discharging,</dd> 
<dt><code>ACPI_BATT_STAT_CHARGING</code> (0x0002)</dt> 
<dd>Battery is being charged, or</dd> 
<dt><code>ACPI_BATT_STAT_CRITICAL</code> (0x0004)</dt> 
<dd>Remaining battery life is critically low.</dd> </dl> <p>Note that the status bits of each battery will be consolidated when <code>ACPI_BATTERY_ALL_UNITS</code> is specified.</p> </dd> 
<dt><var>rate</var></dt> 
<dd>Current battery discharging rate in mW. <code>-1</code> means not discharging right now.</dd> </dl> </dd> 
<dt><code>ACPIIO_BATT_GET_BIX</code> <var>struct acpi_bix</var></dt> 
<dd>Returns battery information given by the ACPI <code>_BIX</code> (Battery Information) object, which is the static portion of the Control Method Battery information. In the case of a Smart Battery attached to SMBus or a Control Method Battery with a <code>_BIF</code> object, this ioctl will build a <var>struct acpi_bix</var> structure based on the obtained information and return it. <dl> 
<dt><var>rev</var></dt> 
<dd>Revision number of the object. There are the following well-known values: <dl> 
<dt><code>ACPI_BIX_REV_0</code> (0x0000)</dt> 
<dd>A <code>_BIX</code> object in ACPI 4.0.</dd> 
<dt><code>ACPI_BIX_REV_1</code> (0x0001)</dt> 
<dd>A <code>_BIX</code> object in ACPI 6.0.</dd> 
<dt><code>ACPI_BIX_REV_BIF</code> (0xffff)</dt> 
<dd>A <code>_BIX</code> object built from the <code>_BIF</code> object found on the system.</dd> </dl> <p>Note that this field should be checked by using <code>ACPI_BIX_REV_MIN_CHECK</code>(<var>var</var>, <var>rev</var>) macro when checking the minimum revision number.</p> </dd> 
<dt><var>units</var></dt> 
<dd>Indicates the units used by the battery to report its capacity and charge rate encoded in the following: <dl> 
<dt>ACPI_BIX_UNITS_MW (0x00000000)</dt> 
<dd>in mW (power)</dd> 
<dt>ACPI_BIX_UNITS_MA (0x00000001)</dt> 
<dd>in mA (current)</dd> </dl> <p>Note that capacity is expressed in mWh or mAh, and rate is expressed in mW or mA, respectively.</p> </dd> 
<dt><var>dcap</var></dt> 
<dd>The Battery's design capacity, which is the nominal capacity of a new battery. This is expressed as power or current depending on the value of <var>units</var>.</dd> 
<dt><var>lfcap</var></dt> 
<dd>Predicted battery capacity when fully charged. Typically this will decrease every charging cycle.</dd> 
<dt>btech</dt> 
<dd>Battery technology: <dl> 
<dt>0x00000000 Primary cell (non-rechargable)</dt> <dd style="width: auto;"> </dd> 
<dt>0x00000001 Secondary cell (rechargable)</dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><var>dvol</var></dt> 
<dd>Design voltage in mV, which is the nominal voltage of a new battery.</dd> 
<dt><var>wcap</var></dt> 
<dd>Design capacity of warning. When a discharging battery device reaches this capacity, notification is sent to the system.</dd> 
<dt><var>lcap</var></dt> 
<dd>Design capacity of low.</dd> 
<dt><var>cycles</var></dt> 
<dd>(rev 0 or newer) The number of cycles the battery has experienced. A cycle means an amount of discharge occurred which was approximately equal to the value of Design Capacity.</dd> 
<dt><var>accuracy</var></dt> 
<dd>(rev 0 or newer) The accuracy of the battery capacity measurement, in thousandth of a percent.</dd> 
<dt><var>stmax</var></dt> 
<dd>(rev 0 or newer) The Maximum Sampling Time of the battery in milliseconds. This is the maximum duration between two consecutive measurements of the battery's capacities specified in <code>_BST</code>. If two succeeding readings of <code>_BST</code> beyond this duration occur, two different results can be returned.</dd> 
<dt><var>stmin</var></dt> 
<dd>(rev 0 or newer) The Minimum Sampling Time of the battery in milliseconds.</dd> 
<dt><var>aimax</var></dt> 
<dd>(rev 0 or newer) The Maximum Average Interval of the battery in milliseconds. This is the length of time within which the battery averages the capacity measurements specified in <code>_BST</code>. The Sampling Time specifies the frequency of measurements, and the Average Interval specifies the width of the time window of every measurement.</dd> 
<dt><var>aimin</var></dt> 
<dd>(rev 0 or newer) The Minimum Average Interval of the battery in milliseconds.</dd> 
<dt><var>gra1</var></dt> 
<dd>Battery capacity granularity between <var>low</var> and <var>warning</var>. This is expressed as power or current depending on the value of <var>units</var>.</dd> 
<dt><var>gra2</var></dt> 
<dd>Battery capacity granularity between <var>warning</var> and <var>full</var>. This is expressed as power or current depending on the value of <var>units</var>.</dd> 
<dt><var>model</var></dt> 
<dd>Model number of the battery as a string.</dd> 
<dt><var>serial</var></dt> 
<dd>Serial number of the battery as a string.</dd> 
<dt><var>type</var></dt> 
<dd>Type identifier of the battery as a string.</dd> 
<dt><var>oeminfo</var></dt> 
<dd>OEM-specific information of the battery as a string.</dd> 
<dt><var>scap</var></dt> 
<dd>(rev 1 or newer) Battery swapping capability encoded in the following: <dl> 
<dt>ACPI_BIX_SCAP_NO (0x00000000)</dt> 
<dd>Non-swappable</dd> 
<dt>ACPI_BIX_SCAP_COLD (0x00000001)</dt> 
<dd>Cold-swappable</dd> 
<dt>ACPI_BIX_SCAP_HOT (0x00000010)</dt> 
<dd>Hot-swappable</dd> </dl> </dd> </dl> </dd> 
<dt><code>ACPIIO_BATT_GET_BIF</code> <var>struct acpi_bif</var></dt> 
<dd>(deprecated) Returns battery information given by the ACPI <code>_BIF</code> (Battery Information) object, which was deprecated in ACPI 4.0 specification. The data structure is a subset of <var>struct acpi_bix</var>. <p>Note that this ioctl will built a <var>struct acpi_bif</var> structure based on the obtained information even if this object is not available and a <code>_BIX</code> object is found.</p> </dd> 
<dt>ACPIIO_BATT_GET_BST <var>struct acpi_bst</var></dt> 
<dd>Returns battery information given by the ACPI <code>_BST</code> (Battery Status) object, which is the present battery status. In the case of a Smart Battery attached to SMBus, this ioctl will build a <var>struct acpi_bst</var> structure based on the obtained information and return it. <dl> 
<dt><var>state</var></dt> 
<dd>Battery state. The value is encoded in the same way as <var>state</var> of <var>struct acpi_battinfo</var>.</dd> 
<dt><var>rate</var></dt> 
<dd>Battery present rate of charging or discharging. The unit of the value depends on <var>unit</var> of <var>struct acpi_bif</var>.</dd> 
<dt><var>cap</var></dt> 
<dd>Battery remaining capacity. The unit of this value depends on <var>unit</var> of <var>struct acpi_bif</var>.</dd> 
<dt><var>volt</var></dt> 
<dd>Battery present voltage.</dd> </dl> </dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables export battery status. Note that they are accumulated status of all of the connected batteries:</p>
<dl> 
<dt><var>hw.acpi.battery.info_expire</var></dt> 
<dd>Information cache expiration time in seconds. The battery information obtained by <code>_BIX</code> or <code>_BIF</code> object will be stored and reused for successive read access to this MIB within the specified period.</dd> 
<dt><var>hw.acpi.battery.units</var></dt> 
<dd>Number of battery units in the system.</dd> 
<dt><var>hw.acpi.battery.state</var></dt> 
<dd>Current battery charging status. This is same as <var>state</var> of <var>struct acpi_battinfo</var>.</dd> 
<dt><var>hw.acpi.battery.rate</var></dt> 
<dd>Current battery discharging rate in mW.</dd> 
<dt><var>hw.acpi.battery.time</var></dt> 
<dd>Remaining battery life in minutes. If the battery is not discharging, the value shows <code>-1</code>.</dd> 
<dt><var>hw.acpi.battery.life</var></dt> 
<dd>Battery capacity in percent.</dd>
</dl> <h2>EVENT NOTIFICATIONS</h2>
<p>Battery-related event notifications are sent to the userland via the devd(8) interface. See /etc/devd.conf and devd.conf(5) for more details. Note that notifications are supported only by the Control Method Battery.</p>
<p>The <code>acpi_battery</code> driver sends events with the following attributes:</p>

<dl> 
<dt>system</dt> 
<dd><code>ACPI</code></dd> 
<dt>subsystem</dt> 
<dd><code>CMBAT</code></dd> 
<dt>type</dt> 
<dd>The fully qualified battery object path as in the ASL.</dd> 
<dt>notify</dt> 
<dd>An integer designating the event:  <dl> 
<dt><code>0x80</code></dt> 
<dd>Battery status was changed.</dd> 
<dt><code>0x81</code></dt> 
<dd>Battery information was changed.</dd> </dl> </dd>
</dl> <h2>SEE ALSO</h2>
<p>acpi(4), acpiconf(8)</p> <h2>AUTHORS</h2>
<p>Nate Lawson &lt;<a href="mailto:njl@FreeBSD.org">njl@FreeBSD.org</a>&gt;, Munehiro Matsuda, Takanori Watanabe &lt;<a href="mailto:takawata@FreeBSD.org">takawata@FreeBSD.org</a>&gt;, Mitsuru IWASAKI &lt;<a href="mailto:iwasaki@FreeBSD.org">iwasaki@FreeBSD.org</a>&gt;, Hans Petter Selasky &lt;<a href="mailto:hselasky@FreeBSD.org">hselasky@FreeBSD.org</a>&gt;, and Hiroki Sato &lt;<a href="mailto:hrs@FreeBSD.org">hrs@FreeBSD.org</a>&gt;.</p>
<p>This manual page was written by Takanori Watanabe &lt;<a href="mailto:takawata@FreeBSD.org">takawata@FreeBSD.org</a>&gt; and Hiroki Sato &lt;<a href="mailto:hrs@FreeBSD.org">hrs@FreeBSD.org</a>&gt;.</p>
