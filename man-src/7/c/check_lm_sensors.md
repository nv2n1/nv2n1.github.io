---
title: "check_lm_sensors(7)"
name: "check_lm_sensors"
section: "7"
letter: "c"
url: "/docs/linux/man/7-check_lm_sensors/"
description: "\"check_lm_sensors\" – Nagios plugin to monitor hardware sensors and disk temperatures"
---

<p>&quot;check_lm_sensors&quot; – Nagios plugin to monitor hardware sensors and disk temperatures</p> <h2>DESCRIPTION</h2>
<p>check_lm_sensors is a Nagios plugin to monitor the values of on board sensors and hard disk temperatures on Linux systems</p> <h2>VERSION</h2>
<p>Version 3.1.1</p> <h2>SYNOPSIS</h2>
<pre><code> check_lm_sensors [--help] [--verbose] [--version] [OPTIONS]
 Options
  -?, --help      help
  -l, --low       specifies a check for a sensor value which is too low.
  -h, --high      specifies a check for a sensor value which is too high.
  -r, --range     specifies a check for a sensor value which should stay
                  in a given range.
  --rename        renames a sensor in the performance output (useful if you
                  want to have common names for similar sensors across different
                  machines)
  --sanitize      sanitize sensor names (e.g., removing spaces)
  --nosensors     disable checks on check lm_sensors
  --nodrives      disable checks on drive temperatures
  -d, --drives    enable checks on drive temperature
  --hddtemp_bin   manually specifies the location of the hddtemp binary
  --sensors_bin   manually specified the location of the sensors binary
  -v, --verbose   verbose output
  --version       prints $prog_name's version and exits</code></pre>   <h2>DIAGNOSTICS</h2>
<p>You can specify multiple --verbose options to increase the program verbosity.</p> <h2>EXIT STATUS</h2>
<p>0 if OK, 1 in case of a warning, 2 in case of a critical status and 3 in case of an unknown problem</p> <h2>DEPENDENCIES</h2>
<p>check_updates depends on</p>
<ul> <li>Carp</li> <li>English</li> <li>Getopt::Long</li> <li>Monitoring::Plugin</li> <li>Monitoring::Plugin::Threshold</li> <li>version</li>
</ul>  <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>SEE ALSO</h2>
<p>Nagios documentation</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to matteo@corti.li, or through the web interface at https://github.com/matteocorti/check_lm_sensors/issues</p> <h2>AUTHOR</h2>
<p>Matteo Corti &lt;matteo@corti.li&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, ETH Zurich. Copyright (c) 2007-2105, Matteo Corti</p>
<p>This module is free software; you can redistribute it and/or modify it under the terms of GNU general public license (gpl) version 3. See the LICENSE file for details.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
