---
title: "systemd-bsod.service(8)"
name: "systemd-bsod-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-bsod-service/"
description: "systemd-bsod.service, systemd-bsod – Displays boot-time emergency log message in full screen"
---

<p>systemd-bsod.service, systemd-bsod – Displays boot-time emergency log message in full screen</p> <h2>SYNOPSIS</h2>
<p>systemd-bsod.service</p><p>/usr/lib/systemd/systemd-bsod [OPTIONS...]</p><h2>DESCRIPTION</h2>
<p>systemd-bsod.service is used to display a blue screen which contains a message relating to a boot failure, including a QR code which can be scanned to get helpful information about the failure.</p> <h2>OPTIONS</h2>
<p>The following options are understood by <b>systemd-bsod</b>:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>-c</b>, <b>--continuous</b></p>
<p>When specified, <b>systemd-bsod</b> waits continuously for changes in the journal if it does not find any emergency messages on the initial attempt.</p><p>Added in version 255.</p> <p><b>--tty=</b><b></b></p>
<p>Specify the TTY to output to. By default, <b>systemd-bsod</b> will automatically find a free VT to display the message on. If this option is specified a TTY may be selected explicitly. Use <b>--tty=/dev/tty</b> to direct output to the terminal the command is invoked on.</p><p>Added in version 256.</p> <h2>EXIT STATUS</h2>
<p>On success (displaying the journal message successfully), 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
