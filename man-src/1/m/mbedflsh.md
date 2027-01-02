---
title: "mbedflsh(1)"
name: "mbedflsh"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbedflsh/"
description: "mbedflsh – flash Mbed Enabled devices from the command line"
---

<p><b>mbedflsh</b> - flash Mbed Enabled devices from the command line</p> <h2>SYNOPSIS</h2>
<p>mbedflsh --file FILE --disk TARGET_PATH [--copy METHOD]</p><p>mbedflsh –-plugins</p><p>mbedflsh –-version</p><p>mbedflsh –-help</p><h2>DESCRIPTION</h2>
<p><b>mbedflsh</b> allows a file to be flashed directly to a mounted Mbed Enabled device from the command line.</p>
<p>Whilst test automation tools such as <b>mbed-test-wrapper</b> can provide automated flashing of Mbed devices after successful embedded software build, <b>mbedflsh</b> provides a simple and convenient CLI to flash devices directly.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-f, --file <i>FILE</i></dt> 
<dd>file to flash onto Mbed Enabled device</dd> 
<dt>-d, --disk <i>TARGET_PATH</i></dt> 
<dd>target path (mount point) to flash file to</dd> 
<dt>-c, --copy <i>METHOD</i></dt> 
<dd>method to use for flashing; use mbedflsh --plugins to see available plugins</dd> 
<dt>--plugins</dt> 
<dd>print registered plugins and exit</dd> 
<dt>--version</dt> 
<dd>print version and exit</dd> 
<dt>--help</dt> 
<dd>print usage details and exit</dd>
</dl> <h2>EXAMPLES</h2>
<p>To flash the file /tmp/firmware.bin to the mounted path /mnt/MBED, run:</p>
<dl> 
 
<dd> <pre>$ mbedflsh --file /tmp/firmware.bin --disk /mnt/MBED
    </pre> </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Upstream bug tracker: https://github.com/ARMmbed/htrun/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2018 ARM Limited</p> <h2>AUTHOR</h2>
<p>This manual page is based on the mbed-host-tests documentation. It was created by Nick Morrott <a href="mailto:nickm@debian.org">nickm@debian.org</a> for the Debian GNU/Linux system, but may be used by others</p> <h2>SEE ALSO</h2>
<p><b>yotta</b>(1), <b>mbed-test-wrapper</b>(1), <b>mbedhtrun</b>(1)</p>
