---
title: "powertop(8)"
name: "powertop"
section: "8"
letter: "p"
url: "/docs/linux/man/8-powertop/"
description: "powertop – a power consumption and power management diagnosis tool."
---

<p>powertop – a power consumption and power management diagnosis tool.</p> <h2>SYNOPSIS</h2>
<pre><code>powertop [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>powertop</b> is a program that helps to diagnose various issues with power consumption and power management. It also has an interactive mode allowing one to experiment with various power management settings. When invoking powertop without arguments powertop starts in interactive mode.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--auto-tune</b></dt> 
<dd>Set all tunable options to their good setting without interaction.</dd> 
<dt><b>-c</b>, <b>--calibrate</b></dt> 
<dd>Runs powertop in calibration mode. When running on battery, powertop can track power consumption as well as system activity. When there are enough measurements, powertop can start to report power estimates. One can get more accurate estimates by using this option to enable a calibration cycle. This will cycle through various display levels and USB device activities and workloads.</dd> 
<dt><b>-C</b>, <b>--csv</b>[=<i>filename</i>]</dt> 
<dd>Generate a CSV report. If a <i>filename</i> is not specified then the default name <b>powertop.csv</b> is used. The CSV report can be used for reporting and data analysis.</dd> 
<dt><b>--debug</b></dt> 
<dd>Run in debug mode.</dd> 
<dt><b>--extech</b>=<i>devnode</i></dt> 
<dd>Use the Extech Power Analyzer for measurements. This allows one to specify the serial device node of the serial to USB adaptor connecting to the Extech Power Analyzer, for example <i>/dev/ttyUSB0</i>.</dd> 
<dt><b>-r</b>, <b>--html</b>[=<i>filename</i>]</dt> 
<dd>Generate an HTML report. If a <i>filename</i> is not specified then the default name <b>powertop.html</b> is used. The HTML report can be sent to others to help diagnose power issues.</dd> 
<dt><b>-i</b>, <b>--iteration</b>[=<i>iterations</i>]</dt> 
<dd>Number of times to run each test.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress stderr output.</dd> 
<dt><b>-t</b>, <b>--time</b>[=<i>seconds</i>]</dt> 
<dd>Generate a report for a specified number of <i>seconds</i>.</dd> 
<dt><b>-w</b>, <b>--workload</b>[=<i>workload</i>]</dt> 
<dd>Execute <i>workload</i> file as a part of calibration before making a report.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the help message and exit.</dd>
</dl> <h2>COMMANDS</h2>
<p>In interactive mode, the following key bindings are available:</p>
<dl> 
 
<dd> <table> <tr> <td><b>Tab</b></td> <td>Show next tab</td> </tr> <tr> <td><b>BackTab</b></td> <td>Show previous tab</td> </tr> <tr> <td><b>Right Arrow</b></td> <td>Scroll to the right</td> </tr> <tr> <td><b>Left Arrow</b></td> <td>Scroll to the left</td> </tr> <tr> <td><b>Up Arrow</b>, <b>PageUp</b></td> <td>Scroll up or select previous item</td> </tr> <tr> <td><b>Down Arrow</b>, <b>PageDown</b></td> <td>Scroll down or select next item</td> </tr> <tr> <td><b>Space</b>, <b>Return</b></td> <td>Activate current item</td> </tr> <tr> <td><b>s</b></td> <td>Set refresh timeout</td> </tr> <tr> <td><b>r</b></td> <td>Refresh window</td> </tr> <tr> <td><b>q</b>, <b>Ctrl-C</b>, <b>Escape</b></td> <td>Exit powertop</td> </tr> </table> </dd>
</dl> <h2>BUGS</h2>
<p>Send bug reports to <a href="mailto:powertop@lists.01.org">powertop@lists.01.org</a></p> <h2>SEE ALSO</h2>
<p>The program is more fully described at <a href="https://01.org/powertop">https://01.org/powertop</a></p> <h2>AUTHOR</h2>
<p>powertop was written by <a href="mailto:arjan@linux.intel.com">Arjan van de Ven</a>, and is currently maintained by <a href="mailto:chris.e.ferron@linux.intel.com">Chris E Ferron</a>.</p>
