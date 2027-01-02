---
title: "ecpbram(1)"
name: "ecpbram"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecpbram/"
description: "ecpbram – Project Trellis"
---

<p>ecpbram – Project Trellis</p> <h2>DESCRIPTION</h2>
<p>Project Trellis - Open Source Tools for ECP5 FPGAs debian/tmp/usr/bin/ecpbram: ECP5 BRAM content initialization tool</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019 Sylvain Munaut &lt;tnt@246tNt.com&gt; <br/> Copyright © 2016 Claire Xenia Wolf &lt;claire@yosyshq.com&gt;</p>
<p>Allowed options:</p> <h3>Generic options:</h3>
<dl> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>show help</dd> 
<dt><b>-v</b> [ <b>--verbose</b> ]</dt> 
<dd>verbose output</dd>
</dl> <h3>Initialize options:</h3>
<dl> 
<dt><b>-i</b> [ <b>--input</b> ] arg</dt> 
<dd>input configuration file</dd> 
<dt><b>-o</b> [ <b>--output</b> ] arg</dt> 
<dd>output configuration file</dd> 
<dt><b>-f</b> [ <b>--from</b> ] arg</dt> 
<dd>original content hex file</dd> 
<dt><b>-t</b> [ <b>--to</b> ] arg</dt> 
<dd>new content hex file</dd>
</dl> <h3>Generate options:</h3>
<dl> 
<dt><b>-g</b> [ <b>--generate</b> ] arg</dt> 
<dd>Generate random hex of given geometry into given file</dd> 
<dt><b>-s</b> [ <b>--seed</b> ] arg</dt> 
<dd>seed random generator with fixed value</dd> 
<dt><b>-w</b> [ <b>--width</b> ] arg</dt> 
<dd>width of the BRAM content (in bits)</dd> 
<dt><b>-d</b> [ <b>--depth</b> ] arg</dt> 
<dd>idepth of the BRAM content (in # of words)</dd>
</dl>
