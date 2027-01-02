---
title: "comedi_calibrate(8)"
name: "comedi_calibrate"
section: "8"
letter: "c"
url: "/docs/linux/man/8-comedi_calibrate/"
description: "comedi_calibrate – COMEDI calibration utility"
---

<p><b>comedi_calibrate</b> - COMEDI calibration utility</p> <h2>SYNOPSIS</h2>
<pre><code>comedi_calibrate [-f /dev/comediN]</code></pre><h2>DESCRIPTION</h2>
<p><b>comedi_calibrate</b> is used to autocalibrate <b>comedi</b> devices. Some <b>comedi</b> devices have the ability to measure internal stable voltage references and control gains and offsets using programmable DACs. On these devices, <b>comedi_calibrate</b> determines the proper values to feed into the programmable calibration DACs. These calibration settings are then saved to a file, which can be fed to comedi_apply_calibration() and related functions.</p>
<p>If comedi_calibrate finds an existing calibration file, it will not perform a new calibration by default. It will simply read its calibration information from the file. This behaviour may be overridden with the <b>--calibrate</b> option, to force a new calibration to be performed.</p>
<p>After obtaining the calibration information for the board, comedi_calibrate will then apply a calibration setting appropriate for the specified subdevice, channel, and range (see the <b>--subdevice</b> , <b>--channel</b> , and <b>--range</b> options below). See the comedilib documentation for comedi_apply_calibration() for more information.</p>
<p><b>comedi_calibrate</b> prints a lot of debugging information as it runs.</p>
 <h2>LIMITATIONS</h2>
<p><b>comedi_calibrate</b> only works on boards that it understands. For boards that are known to have autocalibration ability, but are not currently supported, <b>comedi_calibrate</b> will output basic debugging information that is useful for the author to add support for your device. Please send this output to him.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>comedi_calibrate --file </b><i>/dev/comediN</i></dt> 
<dd>If no default calibration for <i>/dev/comediN</i> already exists, perform a calibration and save results to default location.  </dd> 
<dt><b>comedi_calibrate --calibrate</b></dt> 
<dd>Perform a calibration, using existing calibration (if it exists) as starting point.  </dd> 
<dt><b>comedi_calibrate --reset --calibrate</b></dt> 
<dd>Perform a fresh calibration and save results to default location.  </dd> 
<dt><b>comedi_calibrate --no-calibrate --subdevice </b><i>subd.BI</i><b>--range </b><i>range </i><b>--save-file </b><i>cal_file</i></dt> 
<dd>Apply calibration for subdevice <i>subd</i>, range <i>range</i>, using the settings in the calibration file <i>cal_file</i>.   </dd>
</dl> <h2>OPTIONS</h2>
<p><b>comedi_calibrate</b> recognizes the following options:</p>

<dl> 
<dt><b>-a </b><i>aref</i><b>, --aref </b><i>aref</i></dt> 
<dd>Along with <b>--channel</b>, <b>--range</b> and <b>--subdevice</b>, this specifies which calibration you want comedi_calibrate leave applied to the board. The default is 0.  </dd> 
<dt><b>--[no-]calibrate</b></dt> 
<dd>Force calibration to be performed (or not). By default, comedi_calibrate will only perform a new calibration if no existing calibration file is found (see <b>--save-file</b>).  </dd> 
<dt><b>-c </b><i>channel,</i><b>--channel </b><i>channel</i></dt> 
<dd>Along with <b>--subdevice</b>, <b>--range</b> and <b>--aref</b>, this specifies which calibration you want comedi_calibrate to leave applied to the board. The default is 0.  </dd> 
<dt><b>--[no-]dump</b></dt> 
<dd>Perform (or not) dump of various information about state of calibration prior to performing new calibration.  </dd> 
<dt><b>-f </b><i>/dev/comediN,</i><b>--file </b><i>/dev/comediN</i></dt> 
<dd>Perform calibration on device <b>/dev/comediN</b>.  </dd> 
<dt><b>--help</b></dt> 
<dd>Print help for options then exit.  </dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Don't generate output to stdout.  </dd> 
<dt><b>-r </b><i>range</i><b>, --range </b><i>range</i></dt> 
<dd>Along with <b>--channel</b>, <b>--subdevice</b> and <b>--aref</b>, this specifies which calibration you want comedi_calibrate to leave applied to the board. The default is 0.  </dd> 
<dt><b>--[no-]reset</b></dt> 
<dd>Reset (or don't reset) calibration subdevice to a reasonable starting point before performing calibration. The default is <b>--no-reset</b>. If <b>--no-reset</b> is used, the calibration routine will try to use an existing calibration (see <b>--save-file</b>) as a starting point. This is useful if a single calibration pass is not sufficient, and you wish to perform another calibration pass starting from the results of the previous pass.  </dd> 
<dt><b>--[no-]results</b></dt> 
<dd>Perform (or not) dump of various information about state of calibration after performing new calibration.  </dd> 
<dt><b>-S </b><i>file</i><b>, --save-file </b><i>file</i></dt> 
<dd>Save calibration information to specified file, instead of default location. If the file already exists, comedi_calibrate will also use its contents as a starting point for the calibration pass (see <b>--no-reset</b>).  </dd> 
<dt><b>-s </b><i>subdevice</i><b>, --subdevice </b><i>subdevice</i></dt> 
<dd>Along with <b>--channel</b>, <b>--range</b> and <b>--aref</b>, this specifies which calibration you want comedi_calibrate to leave applied to the board. The default is 0.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Generate more verbose output to stdout, can be specified multiple times   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>comedi</b>(7)</p>
 <h2>VERSION</h2>
<p>0.7.x</p>
 <h2>AUTHOR</h2>
<p>David Schleef, &lt;ds@schleef.org&gt;</p>
<p>Frank Mori Hess, &lt;fmhess@users.sourceforge.net&gt;</p>
