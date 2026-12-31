---
title: "puppet-device(8)"
name: "puppet-device"
section: "8"
letter: "p"
url: "/docs/linux/man/8-puppet-device/"
description: "puppet-device – Manage remote network devices"
---

<p><b>puppet-device</b> - Manage remote network devices</p> <h2>SYNOPSIS</h2>
<p>Retrieves catalogs from the Puppet master and applies them to remote devices.</p><p>This subcommand can be run manually; or periodically using cron, a scheduled task, or a similar tool.</p><h2>USAGE</h2>
<p>puppet device [-h|--help] [-v|--verbose] [-d|--debug] [-l|--logdest syslog|<i>file</i>|console] [--detailed-exitcodes] [--deviceconfig <i>file</i>] [-w|--waitforcert <i>seconds</i>] [--libdir <i>directory</i>] [-a|--apply <i>file</i>] [-f|--facts] [-r|--resource <i>type</i> [name]] [-t|--target <i>device</i>] [--user=<i>user</i>] [-V|--version]</p> <h2>DESCRIPTION</h2>
<p>Devices require a proxy Puppet agent to request certificates, collect facts, retrieve and apply catalogs, and store reports.</p> <h2>USAGE NOTES</h2>
<p>Devices managed by the puppet-device subcommand on a Puppet agent are configured in device.conf, which is located at $confdir/device.conf by default, and is configurable with the $deviceconfig setting.</p>
<p>The device.conf file is an INI-like file, with one section per device:</p>
<p>[<i>DEVICE_CERTNAME</i>] type <i>TYPE</i> url <i>URL</i> debug</p>
<p>The section name specifies the certname of the device.</p>
<p>The values for the type and url properties are specific to each type of device.</p>
<p>The optional debug property specifies transport-level debugging, and is limited to telnet and ssh transports.</p>
<p>See https://puppet.com/docs/puppet/latest/config_file_device.html for details.</p> <h2>OPTIONS</h2>
<p>Note that any setting that's valid in the configuration file is also a valid long argument. For example, 'server' is a valid configuration parameter, so you can specify '--server <i>servername</i>' as an argument.</p>
<dl> 
<dt>--help, -h</dt> 
<dd>Print this help message</dd> 
<dt>--verbose, -v</dt> 
<dd>Turn on verbose reporting.</dd> 
<dt>--debug, -d</dt> 
<dd>Enable full debugging.</dd> 
<dt>--logdest, -l</dt> 
<dd>Where to send log messages. Choose between 'syslog' (the POSIX syslog service), 'console', or the path to a log file. If debugging or verbosity is enabled, this defaults to 'console'. Otherwise, it defaults to 'syslog'. Multiple destinations can be set using a comma separated list (eg: <b>/path/file1,console,/path/file2</b>)&quot;</dd>
<dd>A path ending with '.json' will receive structured output in JSON format. The log file will not have an ending ']' automatically written to it due to the appending nature of logging. It must be appended manually to make the content valid JSON.</dd></dl>
<dl> 
<dt>--detailed-exitcodes</dt> 
<dd>Provide transaction information via exit codes. If this is enabled, an exit code of '1' means at least one device had a compile failure, an exit code of '2' means at least one device had resource changes, and an exit code of '4' means at least one device had resource failures. Exit codes of '3', '5', '6', or '7' means that a bitwise combination of the preceding exit codes happened.</dd> 
<dt>--deviceconfig</dt> 
<dd>Path to the device config file for puppet device. Default: $confdir/device.conf</dd> 
<dt>--waitforcert, -w</dt> 
<dd>This option only matters for targets that do not yet have certificates and it is enabled by default, with a value of 120 (seconds). This causes +puppet device+ to poll the server every 2 minutes and ask it to sign a certificate request. This is useful for the initial setup of a target. You can turn off waiting for certificates by specifying a time of 0.</dd> 
<dt>--libdir</dt> 
<dd>Override the per-device libdir with a local directory. Specifying a libdir also disables pluginsync. This is useful for testing.</dd>
<dd>A path ending with '.jsonl' will receive structured output in JSON Lines format.</dd></dl>
<dl> 
<dt>--apply</dt> 
<dd>Apply a manifest against a remote target. Target must be specified.</dd> 
<dt>--facts</dt> 
<dd>Displays the facts of a remote target. Target must be specified.</dd> 
<dt>--resource</dt> 
<dd>Displays a resource state as Puppet code, roughly equivalent to <b>puppet resource</b>. Can be filtered by title. Requires --target be specified.</dd> 
<dt>--target</dt> 
<dd>Target a specific device/certificate in the device.conf. Doing so will perform a device run against only that device/certificate.</dd> 
<dt>--to_yaml</dt> 
<dd>Output found resources in yaml format, suitable to use with Hiera and create_resources.</dd> 
<dt>--user</dt> 
<dd>The user to run as.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  $ puppet device --target remotehost --verbose</pre> <h2>AUTHOR</h2>
<p>Brice Figureau</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2018 Puppet Inc., LLC Licensed under the Apache 2.0 License</p>
