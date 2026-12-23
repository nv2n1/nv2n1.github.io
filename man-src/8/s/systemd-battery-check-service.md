---
title: "systemd-battery-check.service(8)"
name: "systemd-battery-check-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-battery-check-service/"
description: "systemd-battery-check.service, systemd-battery-check – Check battery level whether there's enough charge, and power off if not"
---

<p>systemd-battery-check.service, systemd-battery-check – Check battery level whether there's enough charge, and power off if not</p> <h2>SYNOPSIS</h2>
<p>systemd-battery-check.service</p><p>/usr/lib/systemd/systemd-battery-check [OPTIONS...]</p><h2>DESCRIPTION</h2>
<p>This service checks the presence of an external power supply and the battery level during the early boot stage to determine whether there is sufficient power to carry on with the booting process.</p>
<p><b>systemd-battery-check</b> returns success if the device is connected to an AC power source or if the battery charge is greater than 5%. It returns failure otherwise.</p> <h2>OPTIONS</h2>
<p>The following options are understood by <b>systemd-battery-check</b>:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success (running on AC power or battery capacity greater than 5%), 0 is returned, a non-zero failure code otherwise.</p> <h2>KERNEL COMMAND LINE</h2>
<p>The following variables are understood:</p>
<p><i>systemd.battery_check=</i><i></i><i>BOOL</i></p>
<p>Takes a boolean. If specified with false, <b>systemd-battery-check</b> command will return immediately with exit status 0 without checking battery capacity and AC power existence, and the service systemd-battery-check.service will succeed. This may be useful when the command wrongly detects and reports battery capacity percentage or AC power existence, or when you want to boot the system forcibly.</p><p>Added in version 254.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
