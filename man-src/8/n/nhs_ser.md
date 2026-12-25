---
title: "nhs_ser(8)"
name: "nhs_ser"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nhs_ser/"
description: "nhs_ser – Driver for NHS Nobreaks, senoidal line, with serial port"
---

<p>nhs_ser – Driver for NHS Nobreaks, senoidal line, with serial port</p> <h2>SYNOPSIS</h2>
<p>nhs_ser -h</p><p>nhs_ser -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the nhs_ser driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p><b>nhs_ser</b> supports numerous UPS models made by NHS Sistemas Eletronicos LTDA and marketed in Brazil. They feature a serial port and a binary wire protocol.</p>

<p><br/>
<b>Note</b></p><p>Currently this driver only builds on Linux. This is expected to change in future revisions of the code.</p>
 <h2>EXTRA ARGUMENTS</h2>
<p>This driver also supports the following optional settings:</p>
<p><b>baud</b>=<i>num</i></p>
<p>Set the value of serial port baud rate (default: 2400)</p>
<p><b>ah</b>=<i>num</i></p>
<p>Battery discharge capacity in Ampere/hour.</p>
<p><b>va</b>=<i>num</i></p>
<p>Nobreak NOMINAL POWER in VA.</p>
<p><b>pf</b>=<i>num</i></p>
<p>Power Factor to use in calculations of battery time (default: 0.90).</p>
<p><b>vin_low_warn_perc</b>=<i>num</i></p>
<p>Voltage In Percentage to calculate warning low level (default: 2.00).</p>
<p><b>vin_low_crit_perc</b>=<i>num</i></p>
<p>Voltage In Percentage to calculate critical low level (default: 2.00).</p>
<p><b>vin_high_warn_perc</b>=<i>num</i></p>
<p>Voltage In Percentage to calculate warning high level (default: 2.00).</p>
<p><b>vin_high_crit_perc</b>=<i>num</i></p>
<p>Voltage In Percentage to calculate critical high level (default: 2.00).</p>
<p><b>numbatteries</b>=<i>num</i></p>
<p>Num Batteries (override value from nobreak).</p>
<p><b>vbat</b>=<i>num</i></p>
<p>Battery Voltage (default: 12.00).</p>
<p><b>debug_pkt_raw</b></p>
<p>Optional flag to enable debug logging of packet bytes.</p>
<p><b>debug_pkt_data</b></p>
<p>Optional flag to enable debug logging of data packet decoding.</p>
<p><b>debug_pkt_hwinfo</b></p>
<p>Optional flag to enable debug logging of hwinfo packet decoding.</p> <h2>AUTHORS</h2>
<p>Lucas Willian Bocchi &lt;lucas@lucas.inf.br&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
