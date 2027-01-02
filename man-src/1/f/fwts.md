---
title: "fwts(1)"
name: "fwts"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fwts/"
description: "fwts – a firmware test suite to identify firmware bugs."
---

<p>fwts – a firmware test suite to identify firmware bugs.</p>
 <h2>SYNOPSIS</h2>
<pre><code>fwts [options] [test(s)]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>fwts</b> firmware test suite. The tool <b>fwts</b> is comprised of over 150 tests that are designed to examine and test different aspects of PC firmware. Many of these tests need superuser access to extract tables and interact with the firmware and ACPI, so running <b>fwts</b> using sudo is required. <br/> Running <b>fwts</b> with no options will run through all the batch tests that require no user interaction. However, one can select just specific tests to run if required.</p>
<p>By default <b>fwts</b> outputs the test results into the log file <b>results.log</b> however a different log file name can be specified and if required, output to stderr or stdout can be selected.</p>
<p>Note that there are a variety of tests, including tests that can potentially hang a machine (such as a suspend/hibernate/resume).</p>
 <h2>OPTIONS</h2>
<p>fwts options are as follows:</p>
<dl> 
<dt><b>-</b></dt> 
<dd>output results to stdout.</dd> 
<dt><b>--acpica</b></dt> 
<dd>enable ACPICA execution mode options. These can be specified as a comma separated list of one or more options. Available options are: serialized (serialized execution of AML), slack (run in less pedantic mode), ignore-errors (ignore ACPICA exception errors), disable-auto-repair (disable ACPICA from automatically fixing broken ACPICA controls). Note that the slack mode will turn on implicit returns of zero on control methods to attempt to allow buggy AML to work on non-Windows systems.</dd> 
<dt><b>--acpica-debug</b></dt> 
<dd>enable ACPICA debug warning and error messages when invoking the ACPICA subsystem. This is mainly for fwts developers to help track down any ACPICA interfacing issues with fwts.</dd> 
<dt><b>--acpicompliance</b></dt> 
<dd>run only those tests that specifically check for compliance with the ACPI specifications. This may be a subset of the ACPI tests.</dd> 
<dt><b>--acpitests</b></dt> 
<dd>run all general ACPI tests.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>run all the tests.</dd> 
<dt><b>--arch=name</b></dt> 
<dd>specify the target architecture whose firmware is being tested. This allows fwts to run on one architecture (the host) but perform tests for a different architecture (the target). Known architecture strings are: x86, x86_32, or x86_64 for Intel; ia64 for Itanium; arm64 or aarch64 for ARMv8. Unless this option is specified, the target is assumed to be the same as the host.</dd> 
<dt><b>-b, --batch</b></dt> 
<dd>run the non-interactive batch tests. Batch tests require no user interaction.</dd> 
<dt><b>--batch-experimental</b></dt> 
<dd>run only batch experimental tests.</dd> 
<dt><b>--clog</b></dt> 
<dd>specify a coreboot logfile dump.</dd> 
<dt><b>--disassemble-aml</b></dt> 
<dd>disassemble AML (ACPI machine language) byte code. This attempts to disassemble AML in DSDT and SSDT tables and generates DSDT.dsl and SSDTx.dsl sources.</dd> 
<dt><b>-d, --dump</b></dt> 
<dd>extracts firmware data and dumps it into log files. This generates: <br/> acpidump.log - containing a hex dump of the ACPI tables (which can be read using acpixtract). <br/> dmesg.log - containing the current kernel log messages. <br/> dmidecode.log - containing the output from dmidecode. <br/> lspci.log - containing the output from lspci -vv -nn <br/> cpuinfo.log - containing the output from cat /proc/cpuinfo <br/> README.txt - containing a timestamp and kernel version information.</dd> 
<dt><b>--dump-acpi-from-sysfs</b></dt> 
<dd>specify dumping acpi table log default from sysfs.</dd> 
<dt><b>--dumpfile=acpidump.log</b></dt> 
<dd>load ACPI tables from output generated from acpidump or from sudo fwts --dump. The latter is preferred as fwts --dump is able to dump more tables than acpidump. This allows one to dump tables from one machine and processes them with fwts on another machine.</dd> 
<dt><b>--ebbr</b></dt> 
<dd>run ARM EBBR tests.</dd> 
<dt><b>--uefi-get-var-multiple</b></dt> 
<dd>specifies the number of times to get a variable in the uefirtvariable get variable stress test.</dd> 
<dt><b>--uefi-set-var-multiple</b></dt> 
<dd>specifies the number of times to set a variable in the uefirtvariable set variable stress test.</dd> 
<dt><b>--uefi-query-var-multiple</b></dt> 
<dd>specifies the number of times to query a variable in the uefirtvariable query variable stress test.</dd> 
<dt><b>--uefitests</b></dt> 
<dd>run all general UEFI tests.</dd> 
<dt><b>--filter-error-discard</b></dt> 
<dd>specifies the errors that one wants to silently ignore. One supplies a comma separated list of fwts error message labels that one wants fwts to not report as errors. fwts will run the test but if there is a test failure and the label matches the one supplied in this list fwts will then just ignore this error. This cannot be used with --filter-error-keep.</dd> 
<dt><b>--filter-error-keep</b></dt> 
<dd>specifies the errors that one wants to keep, all other errors are silently ignored. One supplies a comma separated list of fwts error message labels that one wants fwts report as errors, other test failures will be not reported and silently ignored. This cannot be used with --filter-error-discard.</dd> 
<dt><b>-f, --force-clean</b></dt> 
<dd>creates a new results log file, rather than just appending to any existing one (default).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>outputs the internal help page.</dd> 
<dt><b>-i, --interactive</b></dt> 
<dd>run the interactive tests. These tests require user interaction.</dd> 
<dt><b>--ifv</b></dt> 
<dd>run tests in firmware-vendor modes.</dd> 
<dt><b>--interactive-experimental</b></dt> 
<dd>run only interactive experimental tests.</dd> 
<dt><b>-j, --json-data-path</b></dt> 
<dd>specifies the path to the fwts json data files. These files contain json formatted configuration tables, for example klog scanning patterns.</dd> 
<dt><b>-k, --klog=file</b></dt> 
<dd>read the kernel log from the specified file rather than from the kernel log ring buffer. This allows one to run the kernel log scanning tests such as klog against pre-gathered log data.</dd> 
<dt><b>--log-fields</b></dt> 
<dd>show the available log filtering fields. Specifying these fields with --log-filter to select which fields one wants to log.</dd> 
<dt><b>--log-filter</b></dt> 
<dd>specify which particular types of log data to be output into the log file. Each line of log data is tagged with a special marker depending on what type of log information is being output. The available types can be see by using --log-fields. Specify the desired log types with comma separated list. To disable a field, prefix the name with ~, for example: <br/> --log-filter=RES,SUM logs just the results and summary lines. <br/> --log-filter=ALL,~INF logs all lines except for the information lines.</dd> 
<dt><b>--log-format</b></dt> 
<dd>specify the information in each log line. The following specifiers are available: <br/> %date - date <br/> %time - time <br/> %field - log-filter fields <br/> %owner - name of the test routine <br/> %level - test failure level <br/> %line - log line <br/> e.g. --log-format=&quot;%date %time [%field] (%owner): &quot;</dd> 
<dt><b>--log-level [critical|high|medium|low|info|all]</b></dt> 
<dd>specify the test failure level to log. Test failure levels equal to and higher than the specified are logged and recorded as failures. The default is 'all' (which is identical to 'info'). For example, a log level of 'medium' will just log test failures of level 'medium', 'high' and 'critical', where as a log level of 'critical' will just log 'critical' level failures.</dd> 
<dt><b>--log-type</b></dt> 
<dd>specify the log type. Currently plaintext, json and xml log types are available and the default is plaintext.</dd> 
<dt><b>--lspci=path</b></dt> 
<dd>specify the full path and filename to the lspci binary.</dd> 
<dt><b>-P, --power-states</b></dt> 
<dd>run S3 and S4 power state tests (s3, s4 tests)</dd> 
<dt><b>--results-no-separators</b></dt> 
<dd>no pretty printing of horizontal separators in the results log file.</dd> 
<dt><b>-r, --results-output=filename</b></dt> 
<dd>specify the results output log file. One can also specify stdout and stderr to redirect to these output streams.</dd> 
<dt><b>-R, --rsdp=physaddr</b></dt> 
<dd>specify the physical address of ACPI RSDP. This is useful on some systems where it cannot be automatically detected.</dd> 
<dt><b>--pm-method=method</b></dt> 
<dd>specify the power method to use to enter S3 or S4 (or autodetection will be used). The following specifiers are available: <br/> logind - the default method, where available (requires dbus and logind). <br/> pm-utils - the previous default method, now deprecated. <br/> sysfs - the fallback, used when logind is not available. <br/> e.g. --pm-method=sysfs</dd> 
<dt><b>--s3-delay-delta=N</b></dt> 
<dd>time to be added onto delay between each S3 iteration.</dd> 
<dt><b>--s3-device-check</b></dt> 
<dd>check differences between device configurations over a S3 cycle. Note this adds 15 seconds delay after each s3 resume to allow wifi to re-associate.</dd> 
<dt><b>--s3-device-check-delay</b></dt> 
<dd>specify the time to wait while devices re-configure (e.g. wifi to re-associate, ethernet to connect..) before a device configuration check is run. The default is 15 seconds. If this option is used the device checking is assumed so one does not also need to use the --s3-device-check flag.</dd> 
<dt><b>--s3-hybrid</b></dt> 
<dd>enables fwts to run Hybrid Sleep.</dd> 
<dt><b>--s3-min-delay=N</b></dt> 
<dd>minimum time between S3 iterations.</dd> 
<dt><b>--s3-max-delay=N</b></dt> 
<dd>maximum time between S3 iterations.</dd> 
<dt><b>--s3-multiple=N</b></dt> 
<dd>specify the number of multiple S3 suspend/resume tests to run. The default is 2 tests.</dd> 
<dt><b>--s3-resume-hook=hookscript</b></dt> 
<dd>specifies a script or program to run after each S3 resume. The hookscript must return 0 to indicate success, or non-zero to indicate failure. Failures will abort subsequent S3 test iterations.</dd> 
<dt><b>--s3-quirks=--quirk[,--quirk]</b></dt> 
<dd>specify a comma separated list of quirk arguments to pass to pm-suspend, for example: --s3-quirks=--quirk-s3-bios,--quirk-save-pci</dd> 
<dt><b>--s3-sleep-delay=N</b></dt> 
<dd>sleep N seconds from the start of the suspend to the wakeup time. Note that this time MUST be longer than the time it takes to suspend the machine otherwise the wakeup timer will fire during the suspend state. The default is 30 seconds.</dd> 
<dt><b>--s3-suspend-time=N</b></dt> 
<dd>specify the maximum allowed suspend time in seconds. If suspend takes longer than this then an error is logged.</dd> 
<dt><b>--s3-resume-time=N</b></dt> 
<dd>specify the maximum allowed resume time in seconds. If resume takes longer than this then an error is logged.</dd> 
<dt><b>--s3power-sleep-delay=N</b></dt> 
<dd>specify the suspend duration in seconds. The higher the value the more accurate the s3power test result. Durations less than 10 minutes are not recommended.</dd> 
<dt><b>--s4-delay-delta=N</b></dt> 
<dd>time to be added onto delay between each S4 iteration.</dd> 
<dt><b>--s4-device-check</b></dt> 
<dd>check differences between device configurations over a S4 cycle. Note this adds 15 seconds delay after each s3 resume to allow wifi to re-associate.</dd> 
<dt><b>--s4-device-check-delay</b></dt> 
<dd>specify the time to wait while devices re-configure (e.g. wifi to re-associate, ethernet to connect..) before a device configuration check is run. The default is 15 seconds. If this option is used the device checking is assumed so one does not also need to use the --s4-device-check flag.</dd> 
<dt><b>--s4-min-delay=N</b></dt> 
<dd>minimum time between S4 iterations.</dd> 
<dt><b>--s4-max-delay=N</b></dt> 
<dd>maximum time between S4 iterations.</dd> 
<dt><b>--s4-multiple=N</b></dt> 
<dd>specify the number of multiple S4 hibernate/resume tests to run. The default is 2 tests.</dd> 
<dt><b>--s4-quirks=--quirk[,--quirk]</b></dt> 
<dd>specify a comma separated list of quirk arguments to pass to pm-hibernate, for example: --s4-quirks=--quirk-save-pci</dd> 
<dt><b>--s4-sleep-delay=N</b></dt> 
<dd>sleep N seconds from the start of the hibernate to the wakeup time. Note that this time MUST be longer than the time it takes to hibernate the machine otherwise the wakeup timer will fire during the hibernate state. The default is currently 90 seconds.</dd> 
<dt><b>--sbbr</b></dt> 
<dd>run ARM SBBR tests</dd> 
<dt><b>-p, --show-progress</b></dt> 
<dd>show the progress of the tests being run. Each test will identified as it is being run. For long tests, a percentage of completion time will be displayed. As of fwts 0.19.06 this is enabled by default and can be disabled with --quiet (or -q).</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>run quietly with no output to stdout.</dd> 
<dt><b>-D, --show-progress-dialog</b></dt> 
<dd>output the progress of tests being run in a form that can be piped into the dialog tool with the --gauge option.</dd> 
<dt><b>-s, --show-tests</b></dt> 
<dd>show the names of available tests. By default will show all tests. Use the --batch, --interactive, --batch-experimental, --interactive-experimental, --utils options to show these specific tests.</dd> 
<dt><b>--show-tests-full</b></dt> 
<dd>show all the available tests listed by minor test description. By default will show all tests. Use the --batch, --interactive, --batch-experimental, --interactive-experimental options to show these specific tests.</dd> 
<dt><b>--show-tests-categories</b></dt> 
<dd>show all the available tests and the categories they belong to.</dd> 
<dt><b>--skip-test=test[,test..]</b></dt> 
<dd>specify tests to skip over and not run. List must be comma separated.</dd> 
<dt><b>--stdout-summary</b></dt> 
<dd>output SUCCESS or FAILED to stdout at end of tests.</dd> 
<dt><b>-t, --table-path=path</b></dt> 
<dd>specify the path containing ACPI tables. These tables need to be named in the format: tablename.dat, for example DSDT.dat, for example, as extracted using acpidump or fwts --dump and then acpixtract.</dd> 
<dt><b>-u, --utils</b></dt> 
<dd>run utilities. Designed to dump system information, such as annotated ACPI tables, CMOS memory, Int 15 E820 memory map, firmware ROM data.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>output version number and build date of the <b>fwts</b> tool.</dd> 
<dt><b>-w, --width=N</b></dt> 
<dd>specify the width in characters of the output logfile. The default is 130.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Run all the batch tests and append the results into the default log results.log:</p>
<p>sudo fwts</p>
<p>Run all the interactive tests and start a clean results log called interactive.log:</p>
<p>sudo fwts -i -f -r interactive.log
</p>
<p>Run all the tests, interactive and batch:</p>
<p>sudo fwts -i -b</p>
<p>Run just the battery and cpufreq tests:</p>
<p>sudo fwts battery cpufreq</p>
<p>Run all the batch tests and define a new log format using just the date and line number:</p>
<p>sudo fwts --log-format=&quot;%date %line: &quot;</p>
<p>Run all the interactive tests and log just the results, info and summary data:</p>
<p>sudo fwts -i --log-filter=RES,INF,SUM</p>
<p>Dump all the interesting firmware information into log files for analysis later:</p>
<p>sudo fwts --dump</p>
<p>View kernel and ACPI driver version and BIOS information:</p>
<p>sudo fwts -w 80 -r stdout version bios_info --log-filter=INF --log-format=&quot;&quot;</p>
<p>Show the batch and batch experimental tests:</p>
<p>fwts --show-tests --batch --batch-experimental</p>
<p>Run multiple S3 tests with delay between each test ranging from 1 second to 10 seconds with a delay delta per test of 0.2 seconds</p>
<p>sudo fwts s3 --s3-multiple=100 --s3-min-delay=1 --s3-max-delay=10 --s3-delay-delta=0.2</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-iasl/">iasl</a></b>(1), <b><a href="/docs/linux/man/1-acpixtract/">acpixtract</a></b>(1), <b><a href="/docs/linux/man/1-acpidump/">acpidump</a></b>(1), <b><a href="/docs/linux/man/1-dtc/">dtc</a></b>(1), <b><a href="/docs/linux/man/8-dmidecode/">dmidecode</a></b>(8), <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8)</p> <h2>AUTHOR</h2>
<p>fwts was originally written by Colin King with much of the original test code derived from the Intel Linux Firmware test kit. Many thanks also for contributions from (in alphabetical order): AceLan Kao, Al Korv, Al Stone, Alberto Milone, Alex Hung, Anthony Wong, Armin Wolf, Björn Esser, Chris Goldsworthy, Chris Van Hoof, David Ward, Deb McLemore, Erico Nunes, Fan Wu, Fu Wei, G Edhaya Chandran, Gergo Koteles, Haibo Xu, Hector Cao, Heinrich Schuchardt, Heyi Guo, Ivan Hu, Jeffrey Hugo, Jeremy Kerr, Jiri Vohanka, Kamal Mostafa, Keng-Yu Lin, Mahesh Bireddy, Mario Limonciello, Matt Fleming, Miao Wang, Monty Zhao, Naresh Bhat, Paul Menzel, Phidias Chiang, Pradeep Gaddam, Prarit Bhargava, Rajat Goyal, Ricardo Neri, Robert Hooker, Rudolf Marek, Sakar Arora, Seth Forshee, Sunil V L, Weizhao Ouyang, Yang Kun, Yi Li and Zhang Rui.</p>
<p>This manual page was written by Colin King for the Ubuntu project (but may be used by others).</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
