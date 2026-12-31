---
title: "massagevendor(8)"
name: "massagevendor"
section: "8"
letter: "m"
url: "/docs/linux/man/8-massagevendor/"
description: "massagevendor – convert the ethernet vendor codes master list to arpwatch format"
---

<p>massagevendor – convert the ethernet vendor codes master list to arpwatch format</p> <h2>SYNOPSIS</h2>
<pre><code>massagevendor vendorfile</code></pre><h2>DESCRIPTION</h2>
<p><b>massagevendor</b> is a program that converts a text file containing ethernet vendor codes into a format suitable for use by <b><a href="/docs/linux/man/8-arpwatch/">arpwatch</a>(8)</b> and <b><a href="/docs/linux/man/8-arpsnmp/">arpsnmp</a>(8).</b> The input <i>vendorfile</i> is a master text file containing vendor codes. The output is sent to <i>stdout.</i> Each line of the <i>vendorfile</i> is expected to have a six digit hexadecimal vendor code followed by spaces followed by the name of the manufacturer.</p>
<p>All ethernet devices have a unique identifier which includes a vendor code specifying the manufacturer of the device. In normal operation <b><a href="/docs/linux/man/8-arpwatch/">arpwatch</a>(8)</b> and <b><a href="/docs/linux/man/8-arpsnmp/">arpsnmp</a>(8)</b> use the file <i>ethercodes.dat</i> to report this vendor code. <b>massagevendor</b> is used to generate the <i>ethercodes.dat</i> file from text files containing these vendor codes.</p>
<p>Locations where an ethernet vendor codes master text file can be obtained are given below.</p> <h2>FILES</h2>
<pre>/usr/share/arpwatch - default location of the ethernet vendor list
ethercodes.dat - file containing the list of ethernet vendor codes</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-arpwatch/">arpwatch</a>(8),</b> <b><a href="/docs/linux/man/8-arpsnmp/">arpsnmp</a>(8)</b></p> <h2>NOTES</h2>
<p>Sources for ethernet vendor codes seen in the wild are</p>
 <pre><i>http://map-ne.com/Ethernet/vendor.html</i>
<i>ftp://ftp.cavebear.com/pub/Ethernet.txt</i>
<i>http://www.cavebear.com/CaveBear/Ethernet/vendor.html</i></pre> <pre>Useful for comparison or completeness are the
ethernet vendor codes as assigned
by the IEEE which can be found at</pre>
 <pre><i>http://standards.ieee.org/regauth/oui/oui.txt</i></pre> <h2>BUGS</h2>
<p>Please send bug reports to arpwatch@ee.lbl.gov.</p> <h2>AUTHORS</h2>
<p>Craig Leres of the Lawrence Berkeley National Laboratory Network Research Group, University of California, Berkeley, CA.</p>
<p>The current version is available via anonymous ftp:</p>

<p><i>ftp://ftp.ee.lbl.gov/arpwatch.tar.gz</i></p>
<p>This manual page was contributed by Hugo Graumann.</p>
