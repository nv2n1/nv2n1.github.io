---
title: "RTIMULibCal(1)"
name: "rtimulibcal"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtimulibcal/"
description: "RTIMULibCal – Calibration tool for the Sense HAT IMU"
---

<p>RTIMULibCal – Calibration tool for the Sense HAT IMU</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>RTIMULibCal</code></td> <td>[<i>filename</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>RTIMULibCal</b> is a command line calibration tool for the Raspberry Pi Sense HAT IMU. It has no command line options, but does provide an interactive interface through which the IMU can be calibrated. It is essential to calibrate the IMU's magnetometer (at the very least) or else poor results will be obtained when querying the device's orientation (or “pose”).</p>
<p>The calibration data obtained from this tool will be output to <i>filename</i> which defaults to “RTIMULib.ini” if omitted.</p>
<p>When started, a menu will be presented providing options to calibrate the magnetometer or the accelerometer within the IMU (or select “x” to exit):</p>
<dl> 
 
<dd> <pre>Options are:
  m - calibrate magnetometer with min/max
  e - calibrate magnetometer with ellipsoid (do min/max first)
  a - calibrate accelerometers
  x - exit
    </pre> </dd>
</dl>
<p>Given that calibration typically requires that the HAT is rotated through numerous orientations, it is recommended to perform this on a Raspberry Pi with a minimum number of cables attached to it. For instance, you may wish to set up WiFi connectivity, and operate the calibration application over an SSH connection so that you can remove keyboard and monitor cables from the Pi, leaving just the power cable necessary.</p>
<p>Please note that the magnetometer ellipsoid calibration option (“e”) requires GNU Octave to be installed.</p> <h2>SEE ALSO</h2>
<p><b>RTIMULibDrive11</b>(1)</p>
