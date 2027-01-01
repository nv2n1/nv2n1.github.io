---
title: "qmi-firmware-update(1)"
name: "qmi-firmware-update"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmi-firmware-update/"
description: "qmi-firmware-update – Update firmware in QMI devices"
---

<p>qmi-firmware-update – Update firmware in QMI devices</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>qmi-firmware-update [OPTION???] FILE1 FILE2... - Update firmware in QMI devices</dd>
</dl> <h3>Generic device selection options:</h3>
<dl> 
<dt><b>-s</b>, <b>--busnum-devnum</b>=<i>[BUS</i>:]DEV</dt> 
<dd>Select device by bus and device number (in decimal).</dd> 
<dt><b>-d</b>, <b>--vid-pid</b>=<i>VID[</i>:PID]</dt> 
<dd>Select device by device vendor and product id (in hexadecimal).</dd> 
<dt><b>-w</b>, <b>--cdc-wdm</b>=<i>[PATH]</i></dt> 
<dd>Select device by QMI/MBIM cdc-wdm device path (e.g. <i>/dev/cdc-wdm0</i>).</dd> 
<dt><b>-t</b>, <b>--tty</b>=<i>[PATH]</i></dt> 
<dd>Select device by serial device path (e.g. <i>/dev/ttyUSB2</i>).</dd>
</dl> <h3>Update options (normal mode):</h3>
<dl> 
<dt><b>-u</b>, <b>--update</b></dt> 
<dd>Launch firmware update process.</dd> 
<dt><b>-f</b>, <b>--firmware-version</b>=<i>[VERSION]</i></dt> 
<dd>Firmware version (e.g. '05.05.58.00').</dd> 
<dt><b>-c</b>, <b>--config-version</b>=<i>[VERSION]</i></dt> 
<dd>Config version (e.g. '005.025_002').</dd> 
<dt><b>-C</b>, <b>--carrier</b>=<i>[CARRIER]</i></dt> 
<dd>Carrier name (e.g. 'Generic').</dd> 
<dt><b>--ignore-version-errors</b></dt> 
<dd>Run update operation even with version string errors.</dd> 
<dt><b>--override-download</b></dt> 
<dd>Download images even if module says it already has them.</dd> 
<dt><b>--modem-storage-index</b>=<i>[INDEX]</i></dt> 
<dd>Index storage for the modem image.</dd> 
<dt><b>--skip-validation</b></dt> 
<dd>Don't wait to validate the running firmware after update.</dd>
</dl> <h3>Reset options (normal mode):</h3>
<dl> 
<dt><b>-b</b>, <b>--reset</b></dt> 
<dd>Reset device into download mode.</dd>
</dl> <h3>Update options (download mode):</h3>
<dl> 
<dt><b>-U</b>, <b>--update-download</b></dt> 
<dd>Launch firmware update process while in download (boot &amp; hold) mode.</dd>
</dl> <h3>Verify options:</h3>
<dl> 
<dt><b>-z</b>, <b>--verify</b></dt> 
<dd>Analyze and verify firmware images.</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-p</b>, <b>--device-open-proxy</b></dt> 
<dd>Request to use the 'qmi-proxy' proxy.</dd> 
<dt><b>--device-open-qmi</b></dt> 
<dd>Open a cdc-wdm device explicitly in QMI mode</dd> 
<dt><b>--device-open-mbim</b></dt> 
<dd>Open a cdc-wdm device explicitly in MBIM mode</dd> 
<dt><b>--device-open-auto</b></dt> 
<dd>Open a cdc-wdm device in either QMI or MBIM mode (default)</dd> 
<dt><b>--ignore-mm-runtime-check</b></dt> 
<dd>Ignore ModemManager runtime check</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Run action with verbose messages in standard output, including the debug ones.</dd> 
<dt><b>-S</b>, <b>--silent</b></dt> 
<dd>Run action with no messages in standard output; not even the error ones.</dd> 
<dt><b>-L</b>, <b>--verbose-log</b>=<i>[PATH]</i></dt> 
<dd>Write verbose messages to an output file.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help.</dd> 
<dt><b>-H</b>, <b>--help-examples</b></dt> 
<dd>Show help examples.</dd> 
<dt>***************************************************************************</dt> 
<dd>Warning!</dd>
<dd>***************************************************************************</dd> 
 
<dd>Use this program with caution. The authors take *no* responsibility if any device gets broken as a result of using this program.</dd> 
 
<dd>Please report issues to the libqmi mailing list at:</dd> 
 
<dd>libqmi-devel@lists.freedesktop.org</dd></dl>
<p>qmi-firmware-update 1.38.0</p>
<dl> 
 
<dd>Copyright (C) 2016-2022 Aleksander Morgado Copyright (C) 2022 VMware, Inc. Copyright (C) 2016-2019 Bj??rn Mork Copyright (C) 2016-2018 Zodiac Inflight Innovations</dd>
</dl>
<p>License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl-2.0.html&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>qmi-firmware-update</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>qmi-firmware-update</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info qmi-firmware-update</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
