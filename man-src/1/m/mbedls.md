---
title: "mbedls(1)"
name: "mbedls"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbedls/"
description: "mbedls – detect and list Mbed Enabled devices connected to the host computer"
---

<p><b>mbedls</b> - detect and list Mbed Enabled devices connected to the host computer</p> <h2>SYNOPSIS</h2>
<p>mbedls [--simple|--json] [--debug]</p><p>mbedls --list</p><p>mbedls --mock ID:NAME</p><p>mbedls --help</p><p>mbedls --version</p><h2>DESCRIPTION</h2>
<p><b>mbedls</b> detects and lists ARM Mbed Enabled devices connected to the host computer.</p>
<p>It provides the following information for all connected boards in a console (terminal) output:</p>
<dl> 
<dt>•</dt> 
<dd>Mbed OS platform name</dd> 
<dt>•</dt> 
<dd>mount point (MSD or disk)</dd> 
<dt>•</dt> 
<dd>serial port</dd>
</dl>
<p><b>mbedls</b> requires that an Mbed device be mounted before it shows up in the results. Many systems do not automatically mount USB devices. It is recommended that you use an automounter to manage this for you.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-s, --simple</dt> 
<dd>list attached targets without column headers and borders</dd> 
<dt>-j, --json</dt> 
<dd>list attached targets with detailed information in JSON format</dd> 
<dt>-J, --json-by-target-id</dt> 
<dd>map attached targets from their target ID to their detailed information in JSON format</dd> 
<dt>-p, --json-platforms</dt> 
<dd>list attached platform names in JSON format</dd> 
<dt>-P, --json-platforms-ext</dt> 
<dd>map attached platform names to the number of attached boards in JSON format</dd> 
<dt>-l, --list</dt> 
<dd>list all target IDs and their corresponding platform names understood by <b>mbedls</b></dd> 
<dt>-m, --mock <i>ID:NAME</i></dt> 
<dd>substitute or create a target ID to platform name mapping used when invoking <b>mbedls</b> in the current directory</dd> 
<dt>--skip-retarget</dt> 
<dd>skip parsing and interpretation of the re-target file, ./mbedls.json</dd> 
<dt>-u, --list-unmounted</dt> 
<dd>list mbeds, regardless of whether they are mounted or not</dd> 
<dt>-d, --debug</dt> 
<dd>outputs extra debug information useful when creating issues!</dd> 
<dt>--help</dt> 
<dd>print usage details and exit</dd> 
<dt>--version</dt> 
<dd>print package version and exit</dd>
</dl> <h2>RESULT FORMATS</h2>
<p>The <b>mbedls</b> command-line accepts a few arguments to change the format of the results. The default format is a table. You may pass --simple to simplify this table format, and --json to print the table as a JSON list of the rows.</p> <h3>Simple (no table formatting)</h3>
<dl> 
 
<dd> <pre>$ mbedls --simple
 K64F  K64F[0]  D:  COM18  0240000032044e4500257009997b00386781000097969900  0244
    </pre> </dd>
</dl> <h3>JSON</h3>
<dl> 
 
<dd> <pre>$ mbedls --json
[
    {
        &quot;daplink_auto_reset&quot;: &quot;0&quot;,
        &quot;daplink_automation_allowed&quot;: &quot;1&quot;,
        &quot;daplink_bootloader_crc&quot;: &quot;0xa65218eb&quot;,
        &quot;daplink_bootloader_version&quot;: &quot;0242&quot;,
        &quot;daplink_daplink_mode&quot;: &quot;Interface&quot;,
        &quot;daplink_git_sha&quot;: &quot;67f8727a030bcc585e982d899fb6382db56d673b&quot;,
        &quot;daplink_hic_id&quot;: &quot;97969900&quot;,
        &quot;daplink_interface_crc&quot;: &quot;0xe4422294&quot;,
        &quot;daplink_interface_version&quot;: &quot;0244&quot;,
        &quot;daplink_local_mods&quot;: &quot;0&quot;,
        &quot;daplink_overflow_detection&quot;: &quot;1&quot;,
        &quot;daplink_remount_count&quot;: &quot;0&quot;,
        &quot;daplink_unique_id&quot;: &quot;0240000032044e4500257009997b00386781000097969900&quot;,
        &quot;daplink_usb_interfaces&quot;: &quot;MSD, CDC, HID&quot;,
        &quot;daplink_version&quot;: &quot;0244&quot;,
        &quot;mount_point&quot;: &quot;D:&quot;,
        &quot;platform_name&quot;: &quot;K64F&quot;,
        &quot;platform_name_unique&quot;: &quot;K64F[0]&quot;,
        &quot;product_id&quot;: &quot;0204&quot;,
        &quot;serial_port&quot;: &quot;COM18&quot;,
        &quot;target_id&quot;: &quot;0240000032044e4500257009997b00386781000097969900&quot;,
        &quot;target_id_mbed_htm&quot;: &quot;0240000032044e4500257009997b00386781000097969900&quot;,
        &quot;target_id_usb_id&quot;: &quot;0240000032044e4500257009997b00386781000097969900&quot;,
        &quot;vendor_id&quot;: &quot;0d28&quot;
    }
]
    </pre> </dd>
</dl> <h2>MOCKING (RENAMING) PLATFORMS</h2>
<p>Override a platform’s name using the --mock parameter:</p>
<dl> 
 
<dd> <pre>$ mbedls --mock 0240:MY_NEW_PLATFORM
$ mbedls
+-----------------+----------------------+-------------+-------------+--------------------------------------------------+-----------------+
| platform_name   | platform_name_unique | mount_point | serial_port | target_id                                        | daplink_version |
+-----------------+----------------------+-------------+-------------+--------------------------------------------------+-----------------+
| MY_NEW_PLATFORM | MY_NEW_PLATFORM[0]   | D:          | COM18       | 0240000032044e4500257009997b00386781000097969900 | 0244            |
+-----------------+----------------------+-------------+-------------+--------------------------------------------------+-----------------+
    </pre> </dd>
</dl>
<p>The --mock parameter accepts a platform ID and a platform name, separated by the : character. The platform ID is the first 4 characters of the target_id. The platform name is the name you are temporarily assigning to this platform.</p>
<p>To remove a mocked platform, use the --mock parameter again. Continuing from the previous example, use -&lt;platform id&gt; as the value:</p>
<dl> 
 
<dd> <pre>$ mbedls --mock -0240
$ mbedls
+---------------+----------------------+-------------+-------------+--------------------------------------------------+-----------------+
| platform_name | platform_name_unique | mount_point | serial_port | target_id                                        | daplink_version |
+---------------+----------------------+-------------+-------------+--------------------------------------------------+-----------------+
| K64F          | K64F[0]              | D:          | COM18       | 0240000032044e4500257009997b00386781000097969900 | 0244            |
+---------------+----------------------+-------------+-------------+--------------------------------------------------+-----------------+
    </pre> </dd>
</dl>
<p>You can also remove all mocked platforms by supplying * as the target_id:</p>
<dl> 
 
<dd> <pre>$ mbedls --mock=&quot;-*&quot;
    </pre> </dd>
</dl>
<p><b>NOTE:</b> Due to a quirk in the parameter formatting, the command-line can interpret -* as another parameter instead of a value. It is necessary to use the complete --mock=&quot;-*&quot; syntax, so the command-line interprets each part of the command correctly.</p> <h2>RETARGETTING PLATFORMS</h2>
<p>It is possible to change the returned results for certain platforms depending on the current directory. This is especially useful when developing new platforms.</p>
<p>The command-line tool and Python API check the current directory for a file named mbedls.json. When it is present, it overrides the returned values. The format of the mbedls.json file is:</p>
<dl> 
 
<dd> <pre>{
    &quot;&lt;target_id&gt;&quot;: {
        &quot;&lt;key&gt;&quot;: &quot;&lt;value&gt;&quot;
    }
}
    </pre> </dd>
</dl>
<p>For example, to change the serial_port of the K64F with a target_id of 0240000032044e4500257009997b00386781000097969900, the mbedls.json file contains the following:</p>
<dl> 
 
<dd> <pre>{
    &quot;0240000032044e4500257009997b00386781000097969900&quot;: {
        &quot;serial_port&quot;: &quot;COM99&quot;
    }
}
    </pre> </dd>
</dl>
<p>This results in the following output from the command-line tool:</p>
<dl> 
 
<dd> <pre>$ mbedls
+---------------+----------------------+-------------+-------------+--------------------------------------------------+-----------------+
| platform_name | platform_name_unique | mount_point | serial_port | target_id                                        | daplink_version |
+---------------+----------------------+-------------+-------------+--------------------------------------------------+-----------------+
| K64F          | K64F[0]              | D:          | COM99       | 0240000032044e4500257009997b00386781000097969900 | 0244            |
+---------------+----------------------+-------------+-------------+--------------------------------------------------+-----------------+
    </pre> </dd>
</dl>
<p>Note how the serial_port value changed from COM18 to COM99. Deleting the mbedls.json or using the --skip-retarget parameter removes these changes.</p> <h2>FILES</h2>
<dl> 
<dt><i>mbedls.json</i></dt> 
<dd>Per-user re-target file</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Upstream bug tracker: https://github.com/ARMmbed/mbed-ls/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2015 ARM Limited</p> <h2>AUTHOR</h2>
<p>This manual page is based on the mbedls documentation. It was created by Nick Morrott <a href="mailto:nickm@debian.org">nickm@debian.org</a> for the Debian GNU/Linux system, but may be used by others</p> <h2>SEE ALSO</h2>
<p><b>yotta</b>(1), <b>valinor</b>(1)</p>
