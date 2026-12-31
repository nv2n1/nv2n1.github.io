---

title: "idevicesyslog(1)"
name: "idevicesyslog"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicesyslog/"
description: "idevicesyslog – Relay syslog of a connected device."
---

<p>idevicesyslog – Relay syslog of a connected device.</p> <h2>SYNOPSIS</h2>
<pre><code>idevicesyslog [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Relay syslog of a connected device.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>target specific device by UDID</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device</dd> 
<dt><b>-x, --exit</b></dt> 
<dd>exit when device disconnects</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable communication debugging</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Prints version information.</dd> 
<dt><b>--no-colors</b></dt> 
<dd>disable colored output</dd> 
<dt><b>-o, --output FILE</b></dt> 
<dd>Write to FILE instead of stdout. This will disable writing colored output, but can be re-enabled with <b>--colors</b>. If FILE already exists, it will be overwritten without warning.</dd> 
<dt><b>--colors</b></dt> 
<dd>Force writing colored output, e.g. when using <b>--output</b>.</dd> 
<dt><b>--syslog-relay</b></dt> 
<dd>Use old syslog_relay service instead of os_trace_relay (iOS 9+).  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>pidlist</b></dt> 
<dd>Print a list with PID and name of all processes currently running on the device.</dd> 
<dt><b>archive PATH</b></dt> 
<dd>Request a logarchive from the device. It will be written in tar format to PATH. To pipe to another process use - as PATH. Below are some options to restrict the log message data. <p>In order to view the logarchive in a compatible log viewer, you can pipe the output data to <b>tar</b> and have it extract into a new directory:</p> <p><b>mkdir test.logarchive &amp;&amp; tools/idevicesyslog archive - |tar -C test.logarchive -xv</b></p> <p>This will also print the filenames while they are extracted.</p> </dd> 
<dt>Further options for <b>archive</b>:</dt> 
 
<dt><b>--start-time VALUE</b></dt> 
<dd>Start time of the log data as UNIX timestamp. Earlier messages will be dropped.</dd> 
<dt><b>--age-limit VALUE</b></dt> 
<dd>Maximum age of the log data, supposedly number of days.</dd> 
<dt><b>--size-limit VALUE</b></dt> 
<dd>Limit the size of the archive. The unit is currently unknown, so feel free to experiment.</dd> 
<dt>Keep in mind that the device usually only has a backlog of a few minutes so the options might not have the desired effect. This is not a bug.</dt> 

</dl> <h2>FILTER OPTIONS</h2>
<dl> 
<dt><b>-m, --match STRING</b></dt> 
<dd>only print messages that contain STRING</dd> 
<dt><b>-M, --unmatch STRING</b></dt> 
<dd>print messages that do not contain STRING</dd> 
<dt><b>-t, --trigger STRING</b></dt> 
<dd>start logging when matching STRING <p>When specified, logging will start as soon as a log messages is encountered that contains the given string. See also <b>-T, --untrigger</b>. Other filters are still applied but obviously filtered messages are only printed after logging has started.</p> </dd> 
<dt><b>-T, --untrigger STRING</b></dt> 
<dd>stop logging when matching STRING <p>When specified logging will halt as soon as a log message is encountered that contains the given string. See also <b>-t, --trigger</b>. Other filters are still applied but obviously filtered messages are only printed before logging stops.</p> <p>NOTE: If no <b>--trigger</b> is given, idevicesyslog will exit after a matching log message was encountered.</p> </dd> 
<dt><b>-p, --process PROCESS</b></dt> 
<dd>only print messages from matching process(es) <p>PROCESS is a string that can either be a numeric pid or a process name. It also supports multiple process names or pids in one string, separated by | (make sure to use quotes!).</p> </dd> 
<dt><b>-e, --exclude PROCESS</b></dt> 
<dd>print all messages except matching process(es) <p>PROCESS is a string that can either be a numeric pid or a process name. It also supports multiple process names or pids in one string, separated by | (make sure to use quotes!).</p> </dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>set a filter to exclude common noisy processes <p>Since the syslog can be quite noisy, this quick command line switch allows silencing a predefined set of commonly known processes. The list of processes that are silenced can be retrieved with <b>--quiet-list</b>.</p> </dd> 
<dt><b>--quiet-list</b></dt> 
<dd>prints the list of processes for <b>--quiet</b> and exits</dd> 
<dt><b>-k, --kernel</b></dt> 
<dd>only print kernel messages <p>This is actually equivalent to passing <b>--process kernel</b> with the exception that it can be used with <b>--quiet</b> to silence out the noisy process but still get all the kernel log messages.</p> </dd> 
<dt><b>-K, --no-kernel</b></dt> 
<dd>suppress kernel messages <p>This is equivalent to passing <b>--exclude kernel</b>.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>idevicesyslog -u 00008030-0000111ABC000DEF</b></dt> 
<dd>Relay syslog of device with UDID 00008030-0000111ABC000DEF.</dd> 
<dt><b>idevicesyslog -x</b></dt> 
<dd>Relay syslog of device and exit when the device is unplugged.</dd> 
<dt><b>idevicesyslog -m '####' -e 'identityservicesd' -K</b></dt> 
<dd>Only print log messages that contain the string #### and do NOT originate from identityservicesd or the kernel.</dd> 
<dt><b>idevicesyslog -p MyApp -p ReportCrash</b></dt> 
<dd>Only print log messages from the process named 'MyApp' and 'ReportCrash'.</dd> 
<dt><b>idevicesyslog -p 'MyApp|ReportCrash'</b></dt> 
<dd>Same as previous example with different syntax.</dd> 
<dt><b>idevicesyslog -e 'backboardd|CommCenter|mDNSResponder'</b></dt> 
<dd>Suppress log messages from backboardd, CommCenter, and mDNSResponder.</dd> 
<dt><b>idevicesyslog -q -k</b></dt> 
<dd>Suppress log messages from common noisy processes, but DO print kernel log messages.</dd> 
<dt><b>idevicesyslog -K</b></dt> 
<dd>Suppress log messages from kernel, but print everything else</dd> 
<dt><b>idevicesyslog -t 'backlight on' -T 'backlight off' -q</b></dt> 
<dd>Start logging when the device turns on backlight and stop logging when it turns backlight off, and suppress noisy processes  </dd>
</dl> <h2>AUTHORS</h2>
<p>Nikias Bassen, Martin Szulecki</p>
<p>Man page written to conform with Debian by Julien Lavergne.</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>
