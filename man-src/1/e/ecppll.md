---
title: "ecppll(1)"
name: "ecppll"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecppll/"
description: "ecppll – Project Trellis"
---

<p>ecppll – Project Trellis</p> <h2>DESCRIPTION</h2>
<p>Project Trellis - Open Source Tools for ECP5 FPGAs debian/tmp/usr/bin/ecppll: ECP5 PLL Configuration Calculator Version 1.4-3</p>
<p>This tool is experimental! Use at your own risk!</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2019 gatecat &lt;gatecat@ds0.me&gt;</p> <h3>Allowed options:</h3>
<dl> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>show help</dd> 
<dt><b>-n</b> [ <b>--module</b> ] arg</dt> 
<dd>module name</dd> 
<dt><b>--clkin_name</b> arg</dt> 
<dd>Input signal name</dd> 
<dt><b>-i</b> [ <b>--clkin</b> ] arg</dt> 
<dd>Input frequency in MHz</dd> 
<dt><b>--clkout0_name</b> arg</dt> 
<dd>Primary Output(0) signal name</dd> 
<dt><b>-o</b> [ <b>--clkout0</b> ] arg</dt> 
<dd>Primary Output(0) frequency in MHz</dd> 
<dt><b>--clkout1_name</b> arg</dt> 
<dd>Secondary Output(1) signal name</dd> 
<dt><b>--clkout1</b> arg</dt> 
<dd>Secondary Output(1) frequency in MHz</dd> 
<dt><b>--phase1</b> arg (=0)</dt> 
<dd>Secondary Output(1) phase in degrees</dd> 
<dt><b>--clkout2_name</b> arg</dt> 
<dd>Secondary Output(2) signal name</dd> 
<dt><b>--clkout2</b> arg</dt> 
<dd>Secondary Output(2) frequency in MHz</dd> 
<dt><b>--phase2</b> arg (=0)</dt> 
<dd>Secondary Output(2) phase in degrees</dd> 
<dt><b>--clkout3_name</b> arg</dt> 
<dd>Secondary Output(3) signal name</dd> 
<dt><b>--clkout3</b> arg</dt> 
<dd>Secondary Output(3) frequency in MHz</dd> 
<dt><b>--phase3</b> arg (=0)</dt> 
<dd>Secondary Output(3) phase in degrees</dd> 
<dt><b>-f</b> [ <b>--file</b> ] arg</dt> 
<dd>Output to file</dd> 
<dt><b>--highres</b></dt> 
<dd>Use secondary PLL output for higher frequency resolution</dd> 
<dt><b>--dynamic</b></dt> 
<dd>Use dynamic clock control</dd> 
<dt><b>--reset</b></dt> 
<dd>Enable reset input</dd> 
<dt><b>--standby</b></dt> 
<dd>Enable standby input</dd> 
<dt><b>--feedback_clkout</b> arg</dt> 
<dd>Use Nth Output as feedback signal</dd> 
<dt><b>--internal_feedback</b></dt> 
<dd>Use internal feedback (instead of external)</dd> 
<dt><b>--internal_feedback_wake</b></dt> 
<dd>Wake internal feedback</dd> 
<dt><b>--xo2</b></dt> 
<dd>Generate MachXO2/3 PLL</dd>
</dl>
