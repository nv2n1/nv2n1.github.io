---

title: "apport-collect(1)"
name: "apport-collect"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apport-collect/"
description: "apport-bug, apport-collect – file a bug report using Apport, or update an existing report"
---

<p>apport-bug, apport-collect – file a bug report using Apport, or update an existing report</p>
 <h2>SYNOPSIS</h2>
<p>apport-bug</p><p>apport-bug symptom | pid | package | program path | .apport/.crash file</p><p>apport-collect report-number</p><h2>DESCRIPTION</h2>
<p><b>apport-bug</b> reports problems to your distribution's bug tracking system, using Apport to collect a lot of local information about your system to help the developers to fix the problem and avoid unnecessary question/answer turnarounds.</p>
<p>You should always start with running <b>apport-bug</b> without arguments, which will present a list of known symptoms. This will generate the most useful bug reports.</p>
<p>If there is no matching symptom, you need to determine the affected program or package yourself. You can provide a package name or program name to <b>apport-bug,</b> e. g.:</p>
 <pre>apport-bug firefox
apport-bug /usr/bin/unzip</pre> <p>In order to add more information to the bug report that could help the developers to fix the problem, you can also specify a process ID instead:</p>
 <pre>$ pidof gnome-terminal
5139
$ apport-bug 5139</pre> <p>As a special case, to report a bug against the Linux kernel, you do not need to use the full package name (such as linux-image-2.6.28-4-generic); you can just use</p>
 <pre>apport-bug linux</pre> <p>to report a bug against the currently running kernel.</p>
<p>Finally, you can use this program to report a previously stored crash or bug report:</p>
 <pre>apport-bug /var/crash/_bin_bash.1000.crash
apport-bug /tmp/apport.firefox.332G9t.apport</pre> <p>Bug reports can be written to a file by using the <b>--save</b> option or by using <b>apport-cli.</b></p>
<p><b>apport-bug</b> detects whether KDE or Gnome is running and calls <b>apport-gtk</b> or <b>apport-kde</b> accordingly. If neither is available, or the session does not run under X11, it calls <b>apport-cli</b> for a command-line client.</p>
 <h2>UPDATING EXISTING REPORTS</h2>
<p><b>apport-collect</b> collects the same information as apport-bug, but adds it to an already reported problem you have submitted. This is useful if the report was not originally filed through Apport, and the developers ask you to attach information from your system.</p>
 <h2>OPTIONS</h2>
<p>Please see the <b><a href="/docs/linux/man/1-apport-cli/">apport-cli</a>(1)</b> manpage for possible options.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>APPORT_IGNORE_OBSOLETE_PACKAGES</b></dt> 
<dd>Apport refuses to create bug reports if the package or any dependency is not current. If this environment variable is set, this check is waived. Experts who will thoroughly check the situation before filing a bug report can define this in their <b>~/.bashrc</b> or temporarily on the command line when calling <b>apport-bug.</b>  </dd> 
<dt><b>APPORT_LAUNCHPAD_INSTANCE</b></dt> 
<dd>Use the given Launchpad instance instead of <i>production</i>. The supported instances are defined by python-launchpadlib. For example: <i>production</i> (for https://launchpad.net/), <i>qastaging</i> (for https://qastaging.launchpad.net/), or <i>staging</i> (for https://staging.launchpad.net/).  </dd>
</dl> <h2>FILES</h2>
<p>apport crash files are written in to <b>/var/crash</b> by default, named uniquely per binary name and user id. They are not deleted after being sent to the bug tracker (but from cron when they get older than 7 days). You can extract the core file (if any) and other information using <b>apport-unpack.</b></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-apport-cli/">apport-cli</a></b>(1), <b><a href="/docs/linux/man/1-apport-unpack/">apport-unpack</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p><b>apport</b> and the accompanying tools are developed by Martin Pitt &lt;martin.pitt@ubuntu.com&gt;.</p>
