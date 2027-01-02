---
title: "wmacpi-cli(1)"
name: "wmacpi-cli"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmacpi-cli/"
description: "wmacpi-cli – Query battery status for systems supporting ACPI"
---

<p>wmacpi – Battery status monitor for systems supporting ACPI</p> <h2>NAME</h2>
<p>wmacpi-cli - Query battery status for systems supporting ACPI</p> <h2>SYNOPSIS</h2>
<p>wmacpi [ -c value ] [ -d display ] [ -m battery no ] [ -s sample rate ] [ -f ] [ -v ] [ -n ] [ -x ] [ -a samples ] [ -v ] [ -h ]</p><p>wmacpi-cli [ -a samples ] [ -V ] [ -v ] ] -b ] [ -r ] [ -h ]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>wmacpi</b> command.</p>
<p><b>wmacpi</b> is a program that displays the current battery status in a WindowMaker dock app, on systems that support Intel's Advanced Configuration and Power Interface specification (ACPI).</p>
<p>The program monitors a battery, displaying its current percentage charge via a bar and a numeric value. It also displays the current power status for the system, the time remaining (calculated based on the remaining battery capacity and the current rate of power usage), and a scrolling message with some hopefully useful information.</p>
<p>Clicking on the window cycles through the batteries that the ACPI system knows about.</p>
<p><b>wmacpi-cli</b> queries the battery status from the command line. It prints the power status, the percentage remaining for each battery found, and the time remaining if the system is on battery, or the time remaining for each battery to reach full charge if the batteries are charging.</p> <h2>OPTIONS</h2>
<p><b>wmacpi</b></p>
<dl> 
<dt><b>-c, --critical=percentage</b></dt> 
<dd>Set critical low alarm at &lt;percentage&gt;% (default: 10%).</dd> 
<dt><b>-d, --display=display</b></dt> 
<dd>Set the X display to open the window on.</dd> 
<dt><b>-m, --battery=battery number</b></dt> 
<dd>Set the battery to monitor initially.</dd> 
<dt><b>-s, --sample-rate=sample rate</b></dt> 
<dd>Set the rate at which to sample the ACPI data, in number of times per minute. Minimum is 1, ie once a minute, default is 20, maximum is 600.</dd> 
<dt><b>-n, --no-blink</b></dt> 
<dd>Disable blinking power glyph when charging. Note that it still blinks when the battery reports its capacity state as critical.</dd> 
<dt><b>-f, --force-capacity-mode</b></dt> 
<dd>Force the use of capacity mode for calculating time remaining. By default <b>wmacpi</b> will use the reported values of remaining capacity and present rate to calculate the time remaining on battery. This flag will force the use of the remaining capacity and time samples to calculate the present rate of drain, and from there the time remaining. Note that this mode of calculation generally underreports the time remaining. This mode works around certain buggy ACPI BIOSes that fail to report the current rate.</dd> 
<dt><b>-x, --cmdline</b></dt> 
<dd>Run wmacpi in command line mode - this operates identically to <b>wmacpi-cli.</b></dd> 
<dt><b>-a, --samples=samples</b></dt> 
<dd>Average the time remaining over num samples. This greatly improves the accuracy of the reported time remaining.</dd> 
<dt><b>-V, --verbosity=num</b></dt> 
<dd>Increase the verbosity of the program. Setting this to 1 will print extra error information; 2 will produce informational output; 3 will produce copious debugging output.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print the version information.</dd> 
<dt><b>-r, --no-scroll</b></dt> 
<dd>Disable scrolling message.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display help.</dd> 
<dt><b>wmacpi-cli</b></dt> 
 
<dt><b>-a num</b></dt> 
<dd>Average the time remaining over num samples. This greatly improves the accuracy of the reported time remaining.</dd> 
<dt><b>-V</b></dt> 
<dd>Increase the verbosity of the program. If repeated, the result is the same as setting <b>--verbosity</b> for <b>wmacpi</b> to the number of repetitions.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the version information.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>wmacpi</b> was originally written by Tim Copperfield &lt;timecop@japan.co.jp&gt;, then completely rewritten after 1.34 by Simon Fowler &lt;simon@himi.org&gt;.</p>
<p>This manual page was originally written by Simon Richter &lt;sjr@debian.org&gt; for the Debian GNU/Linux system, and then updated by Simon Fowler. <br/> Last modification by Simon Fowler &lt;simon@himi.org&gt;, 2007-07-13.</p>
