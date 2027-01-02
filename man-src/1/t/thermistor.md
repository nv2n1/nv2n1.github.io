---
title: "thermistor(1)"
name: "thermistor"
section: "1"
letter: "t"
url: "/docs/linux/man/1-thermistor/"
description: "thermistor – compute temperature indicated by a thermistor"
---

<p>thermistor – compute temperature indicated by a thermistor</p> <h2>SYNOPSIS</h2>
<pre><code>thermistor</code></pre><h2>DESCRIPTION</h2>
<p>This component computes the temperature indicated by a thermistor in a voltage-divider ladder. It uses the Beta-parameter variant of the Steinhart-Hart equation, described here:</p>
<p> <br/> http://en.wikipedia.org/wiki/Thermistor</p> <h2>PINS</h2>
<dl> 
<dt><b>thermistor.<i>N</i><b>.t0-c</b> float in </b></dt> 
<dd>Reference temperature of the thermistor, in degrees Celsius (typically 25 C). This must be set before the component can compute the thermistor temperature. The reference temperature information is supplied by the thermistor manufacturer.</dd> 
<dt><b>thermistor.<i>N</i><b>.r0</b> float in </b></dt> 
<dd>Resistance of the thermistor at the reference temperature. This must be set before the component can compute the thermistor temperature. The reference resistance information is supplied by the thermistor manufacturer.</dd> 
<dt><b>thermistor.<i>N</i><b>.beta</b> float in </b></dt> 
<dd>Beta parameter of the thermistor (sometimes just called B). This must be set before the component can compute the thermistor temperature. The Beta parameter is supplied by the thermistor manufacturer.</dd> 
<dt><b>thermistor.<i>N</i><b>.r-other</b> float in </b></dt> 
<dd>Resistance of the other resistor in the voltage-divider ladder. This must be set before the component can compute the thermistor temperature.</dd> 
<dt><b>thermistor.<i>N</i><b>.v-total</b> float in </b></dt> 
<dd>Supply voltage of the voltage-divider ladder.</dd> 
<dt><b>thermistor.<i>N</i><b>.v-thermistor</b> float in </b></dt> 
<dd>Voltage drop across the termistor.</dd> 
<dt><b>thermistor.<i>N</i><b>.temperature-c</b> float out </b></dt> 
<dd>Temperature sensed by the thermistor, in degrees Celsius.</dd> 
<dt><b>thermistor.<i>N</i><b>.temperature-k</b> float out </b></dt> 
<dd>Temperature sensed by the thermistor, in Kelvins.</dd> 
<dt><b>thermistor.<i>N</i><b>.temperature-f</b> float out </b></dt> 
<dd>Temperature sensed by the thermistor, in degrees Fahrenheit.</dd> 
<dt><b>thermistor.<i>N</i><b>.resistance</b> float out </b></dt> 
<dd>Computed resistance of the thermistor.</dd>
</dl> <h2>LICENSE</h2>
<p>GPL</p>
