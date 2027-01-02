---
title: "mbedhtrun(1)"
name: "mbedhtrun"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbedhtrun/"
description: "mbedhtrun – flash, reset and perform host-supervised tests on Mbed platforms"
---

<p><b>mbedhtrun</b> - flash, reset and perform host-supervised tests on Mbed platforms</p> <h2>SYNOPSIS</h2>
<p>mbedhtrun --image-path FLASH_FILE --micro MICRO</p><p>--port PORT --disk TARGET_PATH</p><p>[--target-id TARGET_ID] [--sync SYNC]</p><p>[--sync-timeout TIMEOUT] [--copy METHOD]</p><p>[--retry-copy ATTEMPTS] [--tag-filters FILTERS]</p><p>[--reset] [--program_cycle_s TIMEOUT]</p><p>[--reset-timeout TIMEOUT] [--process-start-timeout TIMEOUT]</p><p>[--polling-timeout TIMEOUT]</p><p>[--enum-host-tests DIR] [--test-cfg FILE]</p><p>[--run] [--skip-flashing] [--skip-reset]</p><p>[--send-break] [--baud-rate BAUD_RATE]</p><p>[--serial-output-file FILE] [--compare-log FILE]</p><p>[--verbose]</p><p>mbedhtrun –-list</p><p>mbedhtrun –-plugins</p><p>mbedhtrun –-version</p><p>mbedhtrun –-help</p><h2>DESCRIPTION</h2>
<p><b>mbedhtrun</b> supports flashing, resetting and testing of Mbed Enabled devices from the command line.</p>
<p>Whilst test automation tools such as <b>mbed-test-wrapper</b> can provide automated flashing and testing of Mbed devices, <b>mbedhtrun</b> provides a simple and convenient CLI to flash, reset and test devices directly.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-f, --image-path <i>FLASH_FILE</i></dt> 
<dd>path to file to flash</dd> 
<dt>-m, --micro <i>MICRO</i></dt> 
<dd>target microcontroller name</dd> 
<dt>-p, --port <i>PORT</i></dt> 
<dd>serial port of the target</dd> 
<dt>-d, --disk <i>TARGET_PATH</i></dt> 
<dd>target disk (mount point) path</dd> 
<dt>-t, --target-id <i>TARGET_ID</i></dt> 
<dd>unique Target ID or Mbed platform</dd> 
<dt>--sync <i>SYNC</i></dt> 
<dd>how many times __sync packet will be sent to device (0: none; -1: forever; 1,2,3...: number of times; default: 2)</dd> 
<dt>--sync-timeout <i>TIMEOUT</i></dt> 
<dd>delay in seconds between __sync packet (default: 5)</dd> 
<dt>-c, --copy <i>METHOD</i></dt> 
<dd>copy (flash the target) method selector</dd> 
<dt>--retry-copy <i>ATTEMPTS</i></dt> 
<dd>number of attempts to flash the target (default: 3)</dd> 
<dt>--tag-filters <i>FILTERS</i></dt> 
<dd>comma-separated list of device tags used when allocating a target to specify required hardware or attributes [–tag-filters tag1,tag2]</dd> 
<dt>-r, --reset</dt> 
<dd>force different type of reset</dd> 
<dt>-C, --program_cycle_s <i>TIMEOUT</i></dt> 
<dd>duration for program to sleep after copying binary onto target (default: 4)</dd> 
<dt>-R, --reset-timeout <i>TIMEOUT</i></dt> 
<dd>when forcing a reset (with -r), specify a post-reset idle delay in seconds (default: 1)</dd> 
<dt>--process-start-timeout <i>TIMEOUT</i></dt> 
<dd>set maximum time (seconds) to wait for an internal process to start (default: 60)</dd> 
<dt>-e, --enum-host-tests <i>DIR</i></dt> 
<dd>define directory with local host tests (default: ./test/host_tests)</dd> 
<dt>--test-cfg <i>FILE</i></dt> 
<dd>specify test class data about host test configuration</dd> 
<dt>--run</dt> 
<dd>runs binary image on target (workflow: flash, reset, output console)</dd> 
<dt>--skip-flashing</dt> 
<dd>skips use of copy/flash plugin. Note: target will not be reflashed</dd> 
<dt>--skip-reset</dt> 
<dd>skips use of reset plugin. Note: target will not be reset</dd> 
<dt>-P, --polling-timeout <i>TIMEOUT</i></dt> 
<dd>timeout (seconds) for readiness of mount point and serial port of local or remote device (default: 60)</dd> 
<dt>-b, --send-break</dt> 
<dd>send reset signal to board on specified port (-p PORT) and print serial output; can be combined with -r RESET_TYPE switch</dd> 
<dt>--baud-rate <i>BAUD_RATE</i></dt> 
<dd>baud rate of target; overrides values from mbed-ls, disk/mount point (-d, --disk-path), and serial port -p :</dd> 
<dt>-v, --verbose</dt> 
<dd>enable verbose mode</dd> 
<dt>--serial-output-file <i>FILE</i></dt> 
<dd>save target serial output to this file</dd> 
<dt>--compare-log <i>FILE</i></dt> 
<dd>log file to compare with the serial output from target</dd> 
<dt>--list</dt> 
<dd>print registered host test and exit</dd> 
<dt>--plugins</dt> 
<dd>print registered plugins and exit</dd> 
<dt>--version</dt> 
<dd>print version and exit</dd> 
<dt>--help</dt> 
<dd>print usage details and exit</dd>
</dl> <h2>EXAMPLES</h2>
<p>To flash the file test.bin to the mounted path /mnt/MBED on the K64F microcontroller, using the shell copy method with target serial port COM5, and sleeping for 5 seconds after flashing, run:</p>
<dl> 
 
<dd> <pre>$ mbedhtrun --disk /mnt/MBED --port COM5 --image-path &quot;test.bin&quot; -C 4 --copy shell --micro K64F
    </pre> </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Upstream bug tracker: https://github.com/ARMmbed/htrun/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2018 ARM Limited</p> <h2>AUTHOR</h2>
<p>This manual page is based on the mbed-host-tests documentation. It was created by Nick Morrott <a href="mailto:nickm@debian.org">nickm@debian.org</a> for the Debian GNU/Linux system, but may be used by others</p> <h2>SEE ALSO</h2>
<p><b>yotta</b>(1), <b>mbed-test-wrapper</b>(1), <b>mbedflsh</b>(1)</p>
