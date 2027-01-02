---
title: "checkrestart(8)"
name: "checkrestart"
section: "8"
letter: "c"
url: "/docs/linux/man/8-checkrestart/"
description: "checkrestart – list processes that need to be restarted after an upgrade"
---

<p>checkrestart – list processes that need to be restarted after an upgrade</p>
 <h2>SYNOPSIS</h2>
<pre><code>checkrestart [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>checkrestart</b> finds processes that are using files that have been deleted.</p>
<p>This is particularly important after security upgrades because many debian packages do not restart processes after an upgrade: files that were used by processes started before the upgrade will remain in memory until the process is restarted: the processes is likely to be vulnerable until it is restarted.</p>

<p>Consequently, checkrestart is sometimes used as an audit tool to find services that need to be restarted after security upgrades. Administrators should not, however, rely on its output alone (see <b>BUGS</b> below).</p>

<p>checkrestart needs to run as root in order to obtain a complete list of deleted files that are in use. If run as a non-root user the output will be incomplete: programs started by other users are likely to be omitted.</p>

<p>checkrestart will also warn you if other packages have indicated that a reboot is required.</p>

 <h2>OUTPUT</h2>
<p>checkrestart will output:</p>
<ul> <li>Whether any packages have indicated that the system needs rebooting, and if so, which packages have done so. This relies on the packages adding themselves to <b>/run/reboot-required.pkgs</b> and creating <b>/run/reboot-required</b>.  </li> <li>The number of processes that need restarting.  </li> <li>Which processes are using deleted files. Processes are grouped by the systemd unit that started them or the debian package that provided them. The <b>--exclude</b> option can be used to exclude processes from the results.  </li> <li>If the <b>-f</b> option was given then the deleted files used by each process will also be listed. The <b>--exclude</b> option can be used to ignore the use of individual files.  </li> <li>Which commands to run to restart packages. These will be commands to restart systemd units or initscripts. If the system has departed from the Debian default and is not running systemd with the <b><a href="/docs/linux/man/7-cgroups/">cgroups</a></b>(7) feature then the commands should be considered 'suggestions' only: it is not possible to reliably determine which initscript started any given process (the <b>--exclude</b> option can be used to control such suggestions). Where commands are potentially disruptive (e.g., restarting <b>systemd-logind</b> may result in users being immediately logged out) they can be marked with a `<b>CAUTION</b>' note - the <b>--exclude</b> option can control which commands this applies to.  </li>
</ul>
<p>If the <b>-m</b> option is given then the output is tab-separated and machine-readable (see the description of that option below). If the <b>-t</b> option is given then the output is restricted to one line.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the program help and exit.  </dd> 
<dt><b>-f</b>, <b>--show-files</b></dt> 
<dd>List the deleted files and which program is using them. The list excludes anything excluded by the <b>--exclude</b>) option. Without this only the name of the program using the deleted files is reported.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Generate detailed output. This turns on the <b>-f</b> option and also indicates why any exclusions were made.  </dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Include debugging details in output. This is intended for investigating bugs and turns on the <b>-v</b> option.  </dd> 
<dt><b>-t</b>, <b>--terse</b></dt> 
<dd>Generate just one line of output: this is suitable for monitoring tools such as Nagios (see <b>EXIT STATUS</b>).  </dd> 
<dt><b>-m</b>, <b>--machine</b></dt> 
<dd>Generate machine readable output. Each line is a tab-separated list.</dd>
<dd>First the output shows what needs to be restarted in the form: <br/> `<i>TYPE</i> <i>source</i> <i>pid</i> <i>program</i> <i>exe</i> <b>[</b><i>cmdline</i><b>]</b> <i>deleted</i> <i>type</i>'  </dd> 
 
<dd>Here the <i>exe</i> is what is actually running. For scripts this will be the interpreter, but if it can be determined, the name of the script will be reported as the <i>programme</i> and the <i>cmdline</i> as reported by <b>/proc/</b><i>pid</i><b>/cmdline</b> will be shown. This can be manipulated by the programme itself, unlike the <i>exe</i> which is from <b>/proc/</b><i>pid</i><b>/exe</b>. <i>type</i> will be <b>Program</b> or <b>Script</b>. The <i>deleted</i> field is usually blank but will be <b>Deleted</b> if the <i>exe</i> itself is deleted (this does not work for scripts). The <i>source</i> indicates which systemd unit or Debian package is responsible for the <i>programme</i>.   </dd> 
 
<dd>The <i>TYPE</i> is one of:</dd></dl> <dl> 
<dt><b>SYSTEMD</b>,</dt> 
<dd>if the <i>program</i> was started by the systemd unit named in <i>source</i>. Restarting that unit will restart the program. These lines will only be produced if systemd is being used and version 2 of the <b><a href="/docs/linux/man/7-cgroups/">cgroups</a></b>(7) feature is in use (this is the default in Debian).  </dd>
<dd>For example, <br/> `<b>SYSTEMD foo.service 614 /usr/bin/foo /usr/bin/python3 ['python' 'foo'] Script</b>' <br/> means that restarting the <b>foo.service</b> unit will restart the python script <b>foo</b> with pid 614.  </dd></dl>
<dl> 
<dt><b>PACKAGE_SYSTEMD</b>,</dt> 
<dd>if <i>program</i> is part of the package named in <i>source</i> and the package also ships a systemd unit: restarting that unit may restart the programe, but this is only a suggestion - it is not guaranteed that it will work. You can control which units are suggested using the <b>-x</b> option. These lines will only be produced if <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) is in use without version 2 of the <b><a href="/docs/linux/man/7-cgroups/">cgroups</a></b>(7) feature.  </dd>
<dd>For example, `<b>PACKAGE_SYSTEMD gdm3 206 /usr/libexec/gdm-session-worker ...</b>' means that the <b>gdm3</b> package provides <b>gdm-session-worker</b> and some unit in that package that may restart that programme.  </dd></dl>
<dl> 
<dt><b>SERVICE</b>,</dt> 
<dd>if <i>program</i> is part of a package named in <i>source</i> that ships an initscript. Restarting the initscript may therefore restart the program, but this is not known for sure (there is no way to tell which initscipt started a program). You will only see these lines if you do not run systemd. These lines are produced if you run systemd without cgroups version 2: if systemd is in use you will then get <b>PACKAGE_SYSTEMD</b> in preference to <b>SERVICE</b> lines when packages provide both units and initscripts. If systemd is not in use you will only get <b>SERVICE</b> lines.  </dd> 
<dt><b>OTHER</b>,</dt> 
<dd>if <i>program</i> is in none of the above categories. These programs, whether or not they are from packages, still need restarting but the user will need to do so by hand. These lines can be produced whether systemd is in use or not. A <i>program</i> not in any package is treated as if it was in a package named `<b>Unpackaged:</b> <i>program</i>', the part after the colon being the name, not the path, of the <i>program</i>. (If <b>-p</b> is in use then unpackaged programs are excluded).</dd>
<dd>For example, `<b>OTHER emacs-gtk 206706 /usr/bin/emacs-gtk</b>...' could be emitted if <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1) is using deleted files.</dd><dd>The next set of lines show the commands that will restart <i>program</i>s in the <b>SYSTEMD</b> lines, and which may restart <i>program</i>s in the <b>PACKAGE_SYSTEMD</b> or <b>SERVICE</b> lines. These look like:</dd></dl> <dl> 
<dt><b>SYSTEMD_COMMAND systemctl restart</b> <i>unit</i></dt> 
<dd>produced by any <b>SYSTEMD</b> lines  </dd> 
<dt><b>SYSTEMD_COMMAND systemctl restart</b> <i>unit</i> <b># suggested - from package</b> <i>package</i></dt> 
<dd>produced by any <b>PACKAGE_SYSTEMD</b> lines: the comment shows which package contains the suggested unit. If a package provides multiple units they will all be listed on separate lines. You can use the '<b>--dont-suggest-unit</b>' option to remove these lines.  </dd> 
<dt><b>SERVICE_COMMAND service restart</b> <i>initscript</i> <b># suggested - from package</b> <i>package</i></dt> 
<dd>which relate to <b>SERVICE</b> lines: the comment shows which package contains the suggested initscript. If a package provides multiple initscripts they will all be listed on separate lines. You can use the `<b>--dont-suggest-initscript</b>' option to remove these lines.   </dd> 
<dt><b># CAUTION: ...</b></dt> 
<dd>Lines prefixed by a this comment are potentially disruptive: The command does need to be run, but doing to may cause issues (such as terminating your whole gnome session): see the `<b>--dangerous-unit</b>' and `<b>--dangerous-initscript</b>' options.  </dd>
<dd>If the <b>-f</b> option is also present the output will include a line for each deleted files, these are tab-separated lines that look like: `<b>file</b> <i>path</i> <i>pid</i> <i>exe</i> <b>[</b><i>cmdline</i><b>]</b> <i>deleted</i> <i>type</i>' showing the path to the file and then details of the process using it (fields are explained above).  </dd> 
 
<dd>If the <b>-v</b> option is also present there will include lines explaining anything excluded. These are also tab separated and are similar to the fields used above.  </dd></dl>
<dl> 
<dt><b>-x</b>, <b>--exclude</b> [<i>TYPE</i><b>:</b>]<i>REGEXP</i></dt> 
<dd>Exclude all things of the given <i>TYPE</i> that match <i>REGEXP</i>. This option can be used multiple times to make multiple exclusions, and anything added is combined with entries from the various configuration files (see the <b>CONFIGURATION FILES</b> section below) and from any files loaded with <b>-b</b>. You may need to insert single quotes around the whole argument if it contains characters such as <b>$</b> that your shell treats specially. (e.g., `<b>checkrestart -x 'file:(\.sh$|foo)</b>') The word <i>TYPE</i> can be one of the following:</dd>
</dl> 
<dl> 
<dt><b>package</b>, which excludes programs from the debian package whose name matches <i>REGEXP</i>.</dt> 
<dd>For example, to exclude <b>/usr/bin/sshd</b> you can use: `<b>-x package:^openssh-server\$</b>'. Programs not from any package are treated as if they were provided by a package called `<b>Unpackaged:</b> <i>program</i>', so you can ignore them in the same way as packaged programs (for example,`<b>-x package:^Unpackaged:\sfoo</b>' will ignore a locally installed <b>/opt/foo</b>).  </dd> 
<dt><b>unit</b>, which excudes all programs started by the systemd unit whose name matches <i>REGEXP</i>.</dt> 
<dd>For example, under systemd, you can exclude <b>/usr/sbin/exim4</b> using <b>-x unit:^exim4\.service$ </b>. This will work even if the package only provided an initscript (systemd will generate a virtual unit using <b>systemd-sysv-generator</b>(1)).  </dd>
<dd>This option requires that version 2 of the cgroups feature is in use (which is the default in Debian). It has no effect if <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) is not being used.  </dd></dl>
<dl> 
<dt><b>program</b>, which excludes all programs whose path matches <i>REGEXP</i>.</dt> 
<dd>For example, use `<b>-x program:^/usr/local/bin/</b>' to exclude a whole directory.  </dd> 
<dt><b>pid</b>,</dt> 
<dd>which excludes the process with a process id (pid) matching <i>REGEXP</i>. For example, <b>-x pid:^1\$</b> excludes the init. Note that <i>REGEXP</i> is still a regular expression so use of <b>^</b> and <b>$</b> are recommended to avoid excluding too much.  </dd> 
<dt><b>file</b>, which excludes processes using deleted files that match <i>REGEXP</i>.</dt> 
<dd>For example, `<b>-x file:libz\.so\..+</b>' will exclude everything using (any version of) the libz library. If no <i>TYPE</i> is specified then it is the same as using <b>file</b>.  </dd> 
<dt><b>dangerous-unit</b></dt> 
<dd>which does not exclude anything from being reported as using deleted files, but instead marks any commands involving that unit with a <b>CAUTION</b> warning. This is intended to be used when restarting a unit is potentially disruptive. For example, restarting gdm3.service will terminate the entire gnome session. It still needs to be done to ensure gnome stops using deleted files, but the user will want to pick their moment.   </dd> 
<dt><b>dangerous-initscript</b></dt> 
<dd>which does not exclude anything from being reported as using deleted files, but instead marks any commands involving that initscript with a <b>CAUTION</b> warning. This is intended to be used when restarting an initscript is potentially disruptive. For example, restarting gdm3 will terminate the entire gnome session. It still needs to be done to ensure gnome stops using deleted files, but the user will want to pick their moment.   </dd> 
<dt><b>suggested-unit</b>,</dt> 
<dd>which does not exclude anything from being reported as using deleted files, but instead stops <b>checkrestart</b> from suggesting that a systemd service matching <i>REGEXP</i> can restart any programme. This is only relevant to systems running systemd and not using cgroups version 2. On such systems, if a process is found to be started by a unit then that unit will always be suggested as the way to restart the process. But when a process is not started by a service, <b>checkrestart</b> looks in the package providing the unit and suggests all units as possible ways to restart the process. For example, /usr/libexec/gdm-session-worker from the gdm3 package is started by gnome but does not appear in the cgroup created by the gdm3.service. However, gdm3.service will still be suggested as a way to restart this process. Setting <b>-x done-suggest:^gdm3.service\$</b> will prevent that suggestion being made.  </dd> 
<dt><b>suggested-initscript</b>,</dt> 
<dd>which does not exclude anything from being reported as using deleted files, but instead stops <b>checkrestart</b> from suggesting that an initscript matching <i>REGEXP</i> can restart a programme. If systemd is not being used, or a process was not found in a systemd cgroup, then <b>checkrestart</b> suggests that all initscripts from the relevant package can restart the process unless their path matches a <b>suggested-initscript</b> <i>REGEXP</i>. For example, the default settings include <b>-x 'initscript:\.sh$'</b> so that <b>/etc/init.d/hwclock.sh</b> will never be (incorrectly) suggested as a way to restart <b>/sbin/getty</b> even though both are from the <b>util-linux</b> package.</dd>
<dd>This is mostly useful for non-systemd systems since on systemd, the cgroups mechanism will be used to find exactly which unit started each process.</dd></dl> 
<dl> 
<dt><b>-i</b> <i>REGEXP</i>, <b>--exclude-package</b> <i>REGEXP</i></dt> 
<dd>Is the same as <b>-x package:<i>REGEXP</i></b>  </dd> 
<dt><b>--exclude-unit</b> <i>REGEXP</i></dt> 
<dd>Is the same as <b>-x unit:<i>REGEXP</i></b>  </dd> 
<dt><b>--exclude-program</b> <i>REGEXP</i></dt> 
<dd>Is the same as <b>-x program:<i>REGEXP</i></b>  </dd> 
<dt><b>-e</b> <i>PID</i>, <b>--exclude-pid</b> <i>REGEXP</i></dt> 
<dd>Is the same as <b>-x pid:<i>REGEXP</i></b>  </dd> 
<dt><b>--exclude-file</b> <i>REGEXP</i></dt> 
<dd>Is the same as <b>-x file:<i>REGEXP</i></b>  </dd> 
<dt><b>--dont-suggest-unit</b> <i>REGEXP</i></dt> 
<dd>Is the same as <b>-x suggested:<i>REGEXP</i></b>  </dd> 
<dt><b>--dangerous-unit</b> <i>REGEXP</i></dt> 
<dd>Is the same as <b>-x dangerous-unit:<i>REGEXP</i></b>  </dd> 
<dt><b>--dangerous-initscript</b> <i>REGEXP</i></dt> 
<dd>Is the same as <b>-x dangerous-initscript:<i>REGEXP</i></b>    </dd> 
<dt><b>--dont-suggest-initscript</b> <i>REGEXP</i></dt> 
<dd>Is the same as <b>-x initscript:<i>REGEXP</i></b>  </dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Prevents the <b>exclude.conf</b> and <b>local-exclude.conf</b> files from being read and removes the effect of all <b>--exclude*</b> and <b>-b</b> arguments given earlier on the command line. This means nothing will be excluded. This can then be followed by further uses of those arguments to rebuild the 'exclusion' settings exactly how you want them. It does not reset anything added through the <b>--dont-suggest-*</b> or <b>--dangerous-*</b> options, or prevent the <b>suggestions.conf</b> or <b>local-suggestions.conf</b> files from being read (see the <b>CONFIGURATION FILES</b> section below).  </dd> 
<dt><b>-p</b>, <b>--package</b></dt> 
<dd>Only report things that belong to a package. This applies to files, programmes, initscripts and units: anything not from Debian packages is ignored. (If you want to exclude an individual package, see the <b>-x</b> option.)   </dd> 
<dt><b>-n</b>, <b>--no-lsof</b></dt> 
<dd>Do not use <b><a href="/docs/linux/man/8-lsof/">lsof</a></b>(8) to find deleted files. lsof may be slow if there are a large number of open files, and this option will cause <b>checkrestart</b> to use an alternative mechanism for finding deleted files. If <b><a href="/docs/linux/man/8-lsof/">lsof</a></b>(8) is not installed the alternative mechanism with be used automatically.  </dd> 
<dt><b>-b</b> <i>FILE</i>, <b>--blocklistfile</b> <i>FILE</i></dt> 
<dd>Any deleted files matching patterns (Python regular expressions) in <i>file</i> will be ignored. Lines in <i>file</i> that are blank or start with '#' are skipped. This option can be used multiple times.  </dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>If they exist, the files <b>/etc/checkrestart/local-exclude.conf</b>, <b>/etc/checkrestart/exclude.conf</b>, <b>/etc/checkrestart/local-suggestions.conf</b>, and <b>/etc/checkrestart/suggestions.conf</b> files are read to provide defaults for the <b>-x</b> option. Blank lines and lines starting with a <b>#</b> are ignored, and any other line is passed to the <b>-x</b> option.</p>

<p>The idea is that Debian provides defaults for <b>--exclude-*</b> in <b>exclude.conf</b>, defaults for (for and <b>--dont-suggest-*</b> and <b>--dangerous-*</b> in <b>suggestions.conf</b>, and you can add your own via the two <b>local-*.conf</b> files.</p>

<p>However you can actually put anything understood by <b>-x</b> into either file: The only difference is that the <b>-a</b> option prevents the two <b>exclude.conf</b> files from being read, but does not affect the two <b>suggestions.conf</b> files at all.</p>

<p>The <b>-b</b> option also allows you to add another file with the same syntax, and again this can contain anything understood by <b>-x</b>.</p>

 <h2>EXIT STATUS</h2>
<p>The program will exit with error status 1 when there are deleted open files, 0 when there are none (after filtering out anything excluded through the <b>--exclude</b> options), and 3 if rheee are errors. This provides compatibility with automated monitoring tools such as Nagios (for which you may wish to use the <b>-t</b> option to get a single line of output).</p>

 <h2>EXAMPLES</h2>
<p>Running as a normal user <br/> <b>$ checkrestart</b> <br/> WARNING: This program should be run as root: information will be incomplete <br/> 1 non-ignored program(s) or unit(s) need restarting (see checkrestart(8))</p>
<p> <br/> The following are using deleted files but there is no suggested way to restart them: <br/> emacs-gtk: <br/> Program /usr/bin/emacs-gtk (PID: 655075, CMDLINE: 'emacs -nw')</p>
<p>Running as root: <br/> <b># checkrestart</b> <br/> 3 non-ignored program(s) or unit(s) need restarting (see checkrestart(8))</p>
<p> <br/> The following systemd units started programmes that are using deleted files: <br/> cron.service: <br/> Program /usr/sbin/cron (PID: 626, CMDLINE: '/usr/sbin/cron -f') <br/> dbus.service: <br/> Program /usr/bin/dbus-daemon (PID: 627, CMDLINE: '/usr/bin/dbus-daemon --system --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only')</p>
<p> <br/> The following are using deleted files but there is no suggested way to restart them: <br/> emacs-gtk: <br/> Program /usr/bin/emacs-gtk (PID: 655075, CMDLINE: 'emacs -nw')</p>

<p> <br/> Systemd commands: <br/> systemctl restart cron.service <br/> # CAUTION: systemctl restart dbus.service</p>

<p>Excluding things from the results, and listing files with <b>-f</b></p>
<p> <br/> # checkrestart -x 'unit:^dbus.service$' \ <br/> -x 'program:^/usr/bin/(emacs|vim)' \ <br/> --dangerous-unit '^(ana)?cron.service$' \ <br/> --show-files <b></b> <br/> <b> 1 non-ignored program(s) or unit(s) need restarting (see checkrestart(8))</b></p>
<p> <br/> The following systemd units started programmes that are using deleted files: <br/> cron.service: <br/> Program /usr/sbin/cron (PID: 626, CMDLINE: '/usr/sbin/cron -f') <br/> /lib/x86_64-linux-gnu/ld-2.31.so</p>
<p> <br/> Systemd commands: <br/> # CAUTION: systemctl restart cron.service</p>

 <h2>BUGS</h2>
<p><b>checkrestart</b> will not detect if a script was itself deleted.</p>
<p><b>checkrestart</b> will be generate false positives if non-deleted files or programs have names ending in `<b>(deleted)</b>'.</p>
<p><b>checkrestart</b> may report the wrong name, if a program is actually a script. Common scripts will be detected.</p>
<p><b>checkrestart</b> will believe whatever a process writes into <b>/proc/pid/cmdline</b>, so may report the wrong program name. (See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)).</p>
<p><b>checkrestart</b> can only report that processes using deleted files, and assumes that these always indicate that a restart is needed: it cannot tell whether deleted files are expected or whether they should be flagged (other than what you tell it via the various <b>-x</b> options).</p>

<p>If you find a bug, please provide the following information when submitting a bug report against the <b>checkrestart</b> package (using <b>reportbug</b>(1)):</p>

<ul> <li>The output from <b>checkrestart --debug</b> (include any other options that trigger the bug)  </li> <li>The output from running the following command as root: <b>lsof | grep -E 'delete|DEL|path inode'</b>  </li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt><b>needrestart</b>(8)</dt> 
<dd>is a similar tool to <b>checkrestart</b>. It runs when new versions of debian packages are installed, whereas <b>checkrestart</b> can run at any time. The two can be used together, and may give different results - although if <b>needrestart</b> finds something that <b>checkrestart</b> does not then that is a bug in <b>checkrestart:</b> please report such instances using <b>reportbug</b>(1).  </dd>
<dd><b>needrestart</b> is also intended to do the restarting automatically, whereas <b>checkrestart</b> is for reporting and will leave taking action to the humans.  </dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/8-lsof/">lsof</a></b>(8),</dt> 
<dd>is a generic tool for investigating which files are in use. <b>checkrestart</b> uses this (unless the <b>-n</b> option is given)  </dd> 
<dt><b><a href="/docs/linux/man/1-pmap/">pmap</a></b>(1),</dt> 
<dd>is another tool for inspecting which files are loaded. The <b>-n</b> option uses this.  </dd> 
<dt><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5),</dt> 
<dd>is a pseudo filesystem that contains information about running processes.  </dd> 
<dt><b><a href="/docs/linux/man/7-cgroups/">cgroups</a></b>(7),</dt> 
<dd>explains the control groups mechanism used by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) to keep related processes together. <b>checkrestart</b> assumes version 2 is in use if systemd is running.  </dd> 
<dt><b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1),</dt> 
<dd>is the generic tool to restart services under <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1).  </dd> 
<dt><b>service</b>(1)</dt> 
<dd>is the generic tool to restart services if <b>systemd</b> is not in use.   </dd>
</dl> <h2>AUTHOR</h2>
<p><b>checkrestart</b> was written by Matt Zimmerman for the Debian GNU/Linux distribution. It was later improved by Javier Fernandez-Sanguino with contributions from many different users and developers of the Debian GNU/Linux distribution.</p>
 <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2001 Matt Zimmerman &lt;mdz@debian.org&gt; <br/> Copyright (C) 2007-2020 Javier Fernandez-Sanguino &lt;jfs@debian.org&gt; <br/> Copyright (C) 2013-2020 Axel Beckert <br/> Copyright (C) 2022 Richard Lewis</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>On Debian systems, a copy of the GNU General Public License version 2 can be found in /usr/share/common-licenses/GPL-2.</p>
