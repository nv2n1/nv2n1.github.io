---
title: "gpx(1)"
name: "gpx"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpx/"
description: "gpx – G-code to X3G converter"
---

<p>gpx – G-code to X3G converter</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>gpx [<i>-CFdgilpqrstvw</i>] [<i>-b BAUDRATE</i>] [<i>-c CONFIG</i>] [<i>-e EEPROM</i>] [<i>-f DIAMETER</i>] [<i>-m MACHINE</i>] [<i>-N h|t|ht</i>] [<i>-n SCALE</i>] [<i>-x X</i>] [<i>-y Y</i>] [<i>-z Z</i>] <i>IN</i> [<i>OUT</i>]</dt> 

</dl><h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>Create temporary file with a copy of the machine configuration</dd> 
<dt><b>-C</b></dt> 
<dd>Create temporary file with a copy of the machine configuration</dd> 
<dt><b>-F</b></dt> 
<dd>write X3G on-wire framing data to output file</dd> 
<dt><b>-N</b> <i>h|t|ht</i></dt> 
<dd>Disable writing of the X3G header (start build notice), tail (end build notice), or both</dd> 
<dt><b>-d</b></dt> 
<dd>simulated ditto printing</dd> 
<dt><b>-g</b></dt> 
<dd>Makerbot/ReplicatorG GCODE flavor</dd> 
<dt><b>-i</b></dt> 
<dd>enable stdin and stdout support for command line pipes</dd> 
<dt><b>-l</b></dt> 
<dd>log to file</dd> 
<dt><b>-p</b></dt> 
<dd>override build percentage</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode</dd> 
<dt><b>-r</b></dt> 
<dd>Reprap GCODE flavor</dd> 
<dt><b>-s</b></dt> 
<dd>enable USB serial I/O and send x3G output to 3D printer</dd> 
<dt><b>-t</b></dt> 
<dd>truncate filename (DOS 8.3 format)</dd> 
<dt><b>-v</b></dt> 
<dd>verose mode</dd> 
<dt><b>-w</b></dt> 
<dd>rewrite 5d extrusion values</dd> 
<dt><b>-b</b> <i>BAUDRATE</i></dt> 
<dd>Set <i>BAUDRATE</i> for serial I/O. Default is 115200.</dd> 
<dt><b>-c</b> <i>CONFIG</i></dt> 
<dd><i>CONFIG</i> is the filename of a custom machine definition (ini file).</dd> 
<dt><b>-e</b> <i>EEPROM</i></dt> 
<dd><i>EEPROM</i> is the filename of an eeprom settings definition (ini file).</dd> 
<dt><b>-f</b> <i>DIAMETER</i></dt> 
<dd><i>DIAMETER</i> is the actual filament diameter in the printer.</dd> 
<dt><b>-m</b> <i>MACHINE</i></dt> 
<dd><i>MACHINE</i> is the predefined machine type. Available configurations are:</dd>
</dl> <dl> 
<dt>c3</dt> 
<dd>= Cupcake Gen3 XYZ, Mk5/6 + Gen4 Extruder</dd> 
<dt>c4</dt> 
<dd>= Cupcake Gen4 XYZ, Mk5/6 + Gen4 Extruder</dd> 
<dt>cp4</dt> 
<dd>= Cupcake Pololu XYZ, Mk5/6 + Gen4 Extruder</dd> 
<dt>cpp</dt> 
<dd>= Cupcake Pololu XYZ, Mk5/6 + Pololu Extruder</dd> 
<dt>cxy</dt> 
<dd>= Core-XY with HBP - single extruder</dd> 
<dt>cxysz</dt> 
<dd>= Core-XY with HBP - single extruder, slow Z</dd> 
<dt>cr1</dt> 
<dd>= Clone R1 Single with HBP</dd> 
<dt>cr1d</dt> 
<dd>= Clone R1 Dual with HBP</dd> 
<dt>r1</dt> 
<dd>= Replicator 1 - single extruder</dd> 
<dt>r1d</dt> 
<dd>= Replicator 1 - dual extruder</dd> 
<dt>r2</dt> 
<dd>= Replicator 2 (default)</dd> 
<dt>r2h</dt> 
<dd>= Replicator 2 with HBP</dd> 
<dt>r2x</dt> 
<dd>= Replicator 2X</dd> 
<dt>t6</dt> 
<dd>= TOM Mk6 - single extruder</dd> 
<dt>t7</dt> 
<dd>= TOM Mk7 - single extruder</dd> 
<dt>t7d</dt> 
<dd>= TOM Mk7 - dual extruder</dd> 
<dt>z</dt> 
<dd>= ZYYX - single extruder</dd> 
<dt>zd</dt> 
<dd>= ZYYX - dual extruder</dd>
</dl> 
<dl> 
<dt><b>-n</b> <i>SCALE</i></dt> 
<dd><i>SCALE</i> is the coordinate system scale for the conversion (ABS = 1.0035)</dd> 
<dt><b>-x</b> <i>X</i>, <b>-y</b> <i>Y</i>, <b>-z</b> <i>Y</i></dt> 
<dd><i>X</i> = the x axis offset <p><i>Y</i> = the y axis offset</p> <p><i>Z</i> = the z axis offset</p> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gpx -p -m r2 my-sliced-model.gcode</dt> 
 
<dt>gpx -c custom-tom.ini example.gcode /volumes/things/example.x3g</dt> 
 
<dt>gpx -x 3 -y -3 offset-model.gcode</dt> 
 
<dt>gpx -m c4 -s sio-example.gcode /dev/tty.usbmodem</dt> 

</dl>
