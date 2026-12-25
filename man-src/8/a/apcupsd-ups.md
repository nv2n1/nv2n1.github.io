---
title: "apcupsd-ups(8)"
name: "apcupsd-ups"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apcupsd-ups/"
description: "apcupsd-ups – Driver for apcupsd client access"
---

<p>apcupsd-ups – Driver for apcupsd client access</p> <h2>SYNOPSIS</h2>
<p>apcupsd-ups -h</p><p>apcupsd-ups -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the specific features of the apcupsd-ups driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>DESCRIPTION</h2>
<p>This driver is a client to <b>apcupsd</b> (another UPS monitoring project).</p>
<p><b>apcupsd-ups</b> acts as an <b>apcupsd</b> client, simply forwarding data. This can be useful in cases where both protocols are required in a network, or in case apcupsd code base has a required UPS access mode missing from NUT.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in <b>nut.conf</b>(5):</p>
<p><b>port</b>=&lt;hostname&gt;[:&lt;port&gt;]</p>
<p>This is the name of a remote host running apcupsd (plus an optional port).</p>
<p>For instance:</p>
 <pre>[apcupsd]
        driver = apcupsd-ups
        port = localhost
        desc = &quot;apcupsd client&quot;</pre> <h2>BACKGROUND</h2>
<p>This driver was originally written in one evening to allow interoperating with <b>apcupsd</b>.</p> <h2>SUPPORTED VARIABLES</h2>
<p>The following variables are translated from <b>apcupsd</b> to NUT. All times should be converted to seconds (please file a bug if you notice a mismatch in units).</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>apcupsd variable</b></td> <td style="vertical-align: top;"><b>NUT variable(s)</b></td> </tr> <tr> <td style="vertical-align: top;">BCHARGE</td> <td style="vertical-align: top;">battery.charge</td> </tr> <tr> <td style="vertical-align: top;">MBATTCHG</td> <td style="vertical-align: top;">battery.charge.low</td> </tr> <tr> <td style="vertical-align: top;">RETPCT</td> <td style="vertical-align: top;">battery.charge.restart</td> </tr> <tr> <td style="vertical-align: top;">BATTDATE</td> <td style="vertical-align: top;">battery.date</td> </tr> <tr> <td style="vertical-align: top;">TIMELEFT</td> <td style="vertical-align: top;">battery.runtime</td> </tr> <tr> <td style="vertical-align: top;">MINTIMEL</td> <td style="vertical-align: top;">battery.runtime.low</td> </tr> <tr> <td style="vertical-align: top;">BATTV</td> <td style="vertical-align: top;">battery.voltage</td> </tr> <tr> <td style="vertical-align: top;">NOMBATTV</td> <td style="vertical-align: top;">battery.voltage.nominal</td> </tr> <tr> <td style="vertical-align: top;">LINEFREQ</td> <td style="vertical-align: top;">input.frequency</td> </tr> <tr> <td style="vertical-align: top;">SENSE</td> <td style="vertical-align: top;">input.sensitivity</td> </tr> <tr> <td style="vertical-align: top;">HITRANS</td> <td style="vertical-align: top;">input.transfer.high</td> </tr> <tr> <td style="vertical-align: top;">LOTRANS</td> <td style="vertical-align: top;">input.transfer.low</td> </tr> <tr> <td style="vertical-align: top;">LASTXFER</td> <td style="vertical-align: top;">input.transfer.reason</td> </tr> <tr> <td style="vertical-align: top;">LINEV</td> <td style="vertical-align: top;">input.voltage</td> </tr> <tr> <td style="vertical-align: top;">MAXLINEV</td> <td style="vertical-align: top;">input.voltage.maximum</td> </tr> <tr> <td style="vertical-align: top;">MINLINEV</td> <td style="vertical-align: top;">input.voltage.minimum</td> </tr> <tr> <td style="vertical-align: top;">NOMINV</td> <td style="vertical-align: top;">input.voltage.nominal</td> </tr> <tr> <td style="vertical-align: top;">LINEFREQ</td> <td style="vertical-align: top;">output.frequency</td> </tr> <tr> <td style="vertical-align: top;">OUTPUTV</td> <td style="vertical-align: top;">output.voltage</td> </tr> <tr> <td style="vertical-align: top;">NOMOUTV</td> <td style="vertical-align: top;">output.voltage.nominal</td> </tr> <tr> <td style="vertical-align: top;">DATE</td> <td style="vertical-align: top;">ups.date, ups.time</td> </tr> <tr> <td style="vertical-align: top;">DSHUTD</td> <td style="vertical-align: top;">ups.delay.shutdown</td> </tr> <tr> <td style="vertical-align: top;">DWAKE</td> <td style="vertical-align: top;">ups.delay.start</td> </tr> <tr> <td style="vertical-align: top;">FIRMWARE</td> <td style="vertical-align: top;">ups.firmware, ups.firmware.aux</td> </tr> <tr> <td style="vertical-align: top;">UPSNAME</td> <td style="vertical-align: top;">ups.id</td> </tr> <tr> <td style="vertical-align: top;">LOADPCT</td> <td style="vertical-align: top;">ups.load</td> </tr> <tr> <td style="vertical-align: top;">MANDATE</td> <td style="vertical-align: top;">ups.mfr.date</td> </tr> <tr> <td style="vertical-align: top;">NOMPOWER</td> <td style="vertical-align: top;">ups.realpower.nominal</td> </tr> <tr> <td style="vertical-align: top;">SERIALNO</td> <td style="vertical-align: top;">ups.serial</td> </tr> <tr> <td style="vertical-align: top;">STATUS</td> <td style="vertical-align: top;">ups.status</td> </tr> <tr> <td style="vertical-align: top;">ITEMP</td> <td style="vertical-align: top;">ups.temperature</td> </tr> <tr> <td style="vertical-align: top;">STESTI</td> <td style="vertical-align: top;">ups.test.interval</td> </tr> <tr> <td style="vertical-align: top;">SELFTEST</td> <td style="vertical-align: top;">ups.test.result</td> </tr>
</table>
 <h2>LIMITATIONS</h2>
<p>Access to <b>apcupsd</b> is strictly read only: no commands can be issued. This stems from the design of <b>apcupsd</b>, where the settings are changed in <b>apctest</b>. In order to run <b>apctest</b>, <b>apcupsd</b> must be stopped (and it is <b>apcupsd</b> that exposes the UPS to the network and to this NUT driver as its client).</p> <h2>AUTHOR</h2>
<p>Andreas Steinmetz</p> <h2>SEE ALSO</h2>
<p><b>ups.conf</b>(5), <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet Resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•The apcupsd home page: http://www.apcupsd.org/</p>
<p>•Development of <b>apcupsd</b> project itself seems to have stalled in 2016/2017, with release 3.14.14 being the latest official tag. Its community discussions do remain quite active, however.</p>

<p>•Just in case, a replica of its sources is stored at https://github.com/networkupstools/apcupsd</p>
