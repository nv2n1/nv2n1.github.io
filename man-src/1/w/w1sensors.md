---
title: "w1sensors(1)"
name: "w1sensors"
section: "1"
letter: "w"
url: "/docs/linux/man/1-w1sensors/"
description: "w1sensors – Convert w1find output to w1retap configuration (text or SQL)"
---

<p>w1sensors – Convert w1find output to w1retap configuration (text or SQL)</p> <h2>SYNOPSIS</h2>
<pre><code>w1sensors [OPTIONS] [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>w1sensors is used to convert the output of w1find into configuration for w1retap. It can read from stdin or a FILE and can output to STDOUT or a file with the -o option. By default it outputs SQL statements that insert the sensor configuration into a w1retap database. Alternatively with the -f option it will output file based configuration.</p> <h2>OPTIONS</h2>
<p><b>-?, --help</b></p>
<p>Show help options</p>
<p><b>-f, --file-based-config</b></p>
<p>Output file type w1reftap configuration rather than SQL</p>
<p><b>-o, --output</b></p>
<p>Output to file</p> <h2>EXAMPLE</h2>
<p>•$ sudo -u w1retap w1find /dev/ttyUSBS0 | w1sensors | psql w1retap</p>

<p>•$ w1find DS2490-1 | w1sensors -f | tee -a /etc/w1retap-sensors.dat</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Returns 0</p> <h2>SEE ALSO</h2>
<p>w1find(1), w1retap(1)</p> <h2>RESOURCES</h2>
<p>•/usr/share/doc/w1retap-doc/w1retap.odt</p>

<p>•http://www.zen35309.zen.co.uk/wx/tech.html</p> <h2>AUTHOR</h2>
<p>This manual page was written by Thomas Stewart &lt;thomas@stewarts.org.uk&gt; for the Debian GNU/Linux system (but may be used by others). Permission is granted to modify and distribute this manpage under the terms of GNU General Public Licence version 2 or (at your opinion) any later version.</p>
