---
title: "org.bluez.ThermometerWatcher(5)"
name: "org-bluez-thermometerwatcher"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-thermometerwatcher/"
description: "org.bluez.ThermometerWatcher – BlueZ D-Bus Health Thermometer Watcher API documentation"
---

<p>org.bluez.ThermometerWatcher - BlueZ D-Bus Health Thermometer Watcher API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>unique name</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.ThermometerWatcher1</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable</dd>
</dl><h3>Methods</h3> <h3>void MeasurementReceived(dict measurement)</h3>
<p>This callback gets called when a measurement has been scanned in the thermometer.</p>
<p>Possible measurement values:</p> <dl> 
<dt><b>int16 Exponent</b></dt> 
 
<dt><b>int32 Mantissa</b></dt> 
<dd>Exponent and Mantissa values as extracted from float value defined by IEEE-11073-20601. <p>Measurement value is calculated as (Mantissa) * (10^Exponent)</p> <p>For special cases Exponent is set to 0 and Mantissa is set to one of following values:</p> </dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">+(2^23 - 1)</td> <td>NaN (invalid or missing data)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-(2^23)</td> <td>NRes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">+(2^23 - 2)</td> <td>+Infinity</td> </tr> <tr> <td style="border-right-style: solid;">-(2^23 - 2)</td> <td>-Infinity</td> </tr>
</table> <dl> 
<dt><b>string Unit</b></dt> 

</dl> <dl> 
<dt><b>Possible values: &quot;celsius&quot; or</b></dt> 
<dd>&quot;fahrenheit&quot;</dd>
</dl>
<dl> 
<dt><b>uint64 Time (optional)</b></dt> 
<dd>Time of measurement, if supported by device. Expressed in seconds since epoch.</dd> 
<dt><b>string Type (optional)</b></dt> 
<dd>Only present if measurement type is known.</dd>
</dl> <dl> 
<dt><b>Possible values: &quot;armpit&quot;, &quot;body&quot;,</b></dt> 
<dd>&quot;ear&quot;, &quot;finger&quot;, &quot;intestines&quot;, &quot;mouth&quot;, &quot;rectum&quot;, &quot;toe&quot;, &quot;tympanum&quot;</dd>
</dl>
<dl> 
<dt><b>string Measurement</b></dt> 
<dd>Possible values: &quot;final&quot; or &quot;intermediate&quot;</dd>
</dl><h2>Author</h2>
<p>Santiago Carot-Nemesio &lt;sancane@gmail.com&gt;</p>
