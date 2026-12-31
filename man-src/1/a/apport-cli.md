---

title: "apport-cli(1)"
name: "apport-cli"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apport-cli/"
description: "apport-cli, apport-gtk, apport-kde – Apport user interfaces for reporting problems"
---

<p>apport-cli, apport-gtk, apport-kde – Apport user interfaces for reporting problems</p>
 <h2>SYNOPSIS</h2>
<p>apport-cli</p><p>apport-cli [ --save file ] symptom | pid | package | program path | .apport/.crash file</p><p>apport-cli -f</p><p>apport-cli -f -p package -P pid</p><p>apport-cli -u report-number</p><p>Same options/arguments for apport-gtk and apport-kde.</p><h2>DESCRIPTION</h2>
<p><b>apport</b> automatically collects data from crashed processes and compiles a problem report in <i>/var/crash/. This is a command line frontend for reporting</i> those crashes to the developers. It can also be used to report bugs about packages or running processes.</p>
<p>If symptom scripts are available, it can also be given the name of a symptom, or be called with just <b>-f</b> to display a list of known symptoms.</p>
<p>When being called without any options, it processes the pending crash reports and offers to report them one by one. You can also display the entire report to see what is sent to the software developers.</p>
<p>When being called with exactly one argument and no option, <b>apport-cli</b> uses some heuristics to find out &quot;what you mean&quot; and reports a bug against the given symptom name, package name, program path, or PID. If the argument is a <b>.crash</b> or <b>.apport</b> file, it uploads the stored problem report to the bug tracking system.</p>
<p>For desktop systems with a graphical user interface, you should consider installing the GTK or KDE user interface (apport-gtk or apport-kde). They accept the very same options and arguments. <b>apport-cli</b> is mainly intended to be used on servers.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, --file-bug</b></dt> 
<dd>Report a (non-crash) problem. If neither <b>--package,</b> <b>--symptom,</b> or <b>--pid</b> are specified, then it displays a list of available symptoms. If none are available, it aborts with an error. <p>This will automatically attach information about your operating system and the package version etc. to the bug report, so that the developers have some important context.</p>  </dd> 
<dt><b>-s <i>symptom</i>, <b>--symptom</b>=<i>symptom</i></b></dt> 
<dd>When being used in <b>--file-bug</b> mode, specify the symptom to report the problem about.  </dd> 
<dt><b>-p <i>package</i>, <b>--package</b>=<i>package</i></b></dt> 
<dd>When being used in <b>--file-bug</b> mode, specify the package to report the problem against.  </dd> 
<dt><b>-P <i>pid</i>, <b>--pid</b>=<i>pid</i></b></dt> 
<dd>When being used in <b>--file-bug</b> mode, specify the PID (process ID) of a running program to report the problem against. This can be determined with e. g. <b>ps -ux.</b>  </dd> 
<dt><b>-c <i>report</i>, <b>--crash-file</b>=<i>report</i></b></dt> 
<dd>Upload a previously processed stored report in an arbitrary file location. This is useful for copying a crash report to a machine with internet connection and reporting it from there. Files must end in <b>.crash</b> or <b>.apport.</b>  </dd> 
<dt><b>-u <i>report-number</i>, <b>--update-report </b><i>report-number</i></b></dt> 
<dd>Run apport information collection on an already existing problem report. The affected package is taken from the report by default, but you can explicitly specify one with --package to collect information for a different package (this is useful if the report is assigned to the wrong package).  </dd> 
<dt><b>--save <i>filename</i></b></dt> 
<dd>In --file-bug mode, save the collected information into a file instead of reporting it. This file can then be reported with --crash-file later on.  </dd> 
<dt><b>-w, <b>--window</b></b></dt> 
<dd>Point and click at the application window against which you wish to report the bug. Apport will automatically find the package name and generate a report for you. This option can be specially useful in situations when you do not know the name of the package, or if the application window has stopped responding and you cannot report the problem from the &quot;Help&quot; menu of the application. <p>This option is not supported on Wayland. Users running Wayland should use another option such as <b>-P</b> to specify the application.</p>  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>APPORT_IGNORE_OBSOLETE_PACKAGES</b></dt> 
<dd>Apport refuses to create bug reports if the package or any dependency is not current. If this environment variable is set, this check is waived. Experts who will thoroughly check the situation before filing a bug report can define this in their <b>~/.bashrc</b> or temporarily when calling the apport frontend (-cli, -gtk, or -kde).  </dd> 
<dt><b>APPORT_LAUNCHPAD_INSTANCE</b></dt> 
<dd>Use the given Launchpad instance instead of <i>production</i>. The supported instances are defined by python-launchpadlib. For example: <i>production</i> (for https://launchpad.net/), <i>qastaging</i> (for https://qastaging.launchpad.net/), or <i>staging</i> (for https://staging.launchpad.net/).  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/share/apport/symptoms/*.py</b></dt> 
<dd>Symptom scripts. These ask a set of interactive questions to determine the package which is responsible for a particular problem. (For some problems like sound or storage device related bugs there are many places where things can go wrong, and it's not immediately obvious for a bug reporter where the problem is.)  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>apport</b> and the accompanying tools are developed by Martin Pitt &lt;martin.pitt@ubuntu.com&gt;.</p>
