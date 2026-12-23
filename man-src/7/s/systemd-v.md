---
title: "systemd.v(7)"
name: "systemd-v"
section: "7"
letter: "s"
url: "/docs/linux/man/7-systemd-v/"
description: "systemd.v – Directory with Versioned Resources"
---

<p>systemd.v – Directory with Versioned Resources</p> <h2>DESCRIPTION</h2>
<p>In various places systemd components accept paths whose trailing components have the &quot;.v/&quot; suffix, pointing to a directory. These components will then automatically look for suitable files inside the directory, do a version comparison and open the newest file found (by version). Available since version v256. Specifically, two expressions are supported:</p>

<p>•When looking for files with a suffix <i>.SUFFIX</i>, and a path ...<i>PATH</i>/<i>NAME</i><i>.SUFFIX</i>.v/ is specified, then all files ...<i>PATH</i>/<i>NAME</i><i>.SUFFIX</i>.v/<i>NAME</i>_*<i>.SUFFIX</i> are enumerated, filtered, sorted and the newest file used. The primary sorting key is the <i>variable part</i>, here indicated by the wildcard &quot;*&quot;.</p>

<p>•When a path ...<i>PATH</i>.v/<i>NAME</i>___<i>.SUFFIX</i> is specified (i.e. the penultimate component of the path ends in &quot;.v&quot; and the final component contains a triple underscore), then all files ...<i>PATH</i>.v/<i>NAME</i>_*<i>.SUFFIX</i> are enumerated, filtered, sorted and the newest file used (again, by the <i>variable part</i>, here indicated by the wildcard &quot;*&quot;).</p>
<p>To illustrate this in an example, consider a directory /var/lib/machines/mymachine.raw.v/, which is populated with three files:</p>

<p>•mymachine_7.5.13.raw</p>

<p>•mymachine_7.5.14.raw</p>

<p>•mymachine_7.6.0.raw</p>
<p>Invoke a tool such as <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1) with a command line like the following:</p>
 <pre># systemd-nspawn --image=/var/lib/machines/mymachine.raw.v --boot</pre> <p>Then this would automatically be resolved to the equivalent of:</p>
 <pre># systemd-nspawn --image=/var/lib/machines/mymachine.raw.v/mymachine_7.6.0.raw --boot</pre> <p>Much of systemd's functionality that expects a path to a disk image or OS directory hierarchy support the &quot;.v/&quot; versioned directory mechanism, for example <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b>systemd-dissect</b>(1) or the <i>RootDirectory=</i>/<i>RootImage=</i> settings of service files (see <b>systemd.exec</b>(5)).</p>
<p>Use the <b><a href="/docs/linux/man/1-systemd-vpick/">systemd-vpick</a></b>(1) tool to resolve &quot;.v/&quot; paths from the command line, for example for usage in shell scripts.</p> <h2>FILTERING AND SORTING</h2>
<p>The variable part of the filenames in the &quot;.v/&quot; directories are filtered and compared primarily with a version comparison, implementing <b>UAPI.10 Version Format Specification</b>[1]. However, additional rules apply:</p>

<p>•If the variable part is suffixed by one or two integer values (&quot;tries left&quot; and &quot;tries done&quot;) in the formats +<i>LEFT</i> or +<i>LEFT</i>-<i>DONE</i>, then these indicate usage attempt counters. The idea is that each time before a file is attempted to be used, its &quot;tries left&quot; counter is decreased, and the &quot;tries done&quot; counter increased (simply by renaming the file). When the file is successfully used (which for example could mean for an OS image: successfully booted) the counters are removed from the file name, indicating that the file has been validated to work correctly. This mechanism mirrors the boot assessment counters defined by <b>Automatic Boot Assessment</b>[2]. Any filenames with no boot counters or with a non-zero &quot;tries left&quot; counter are sorted before filenames with a zero &quot;tries left&quot; counter.</p>

<p>•Preceding the use counters (if they are specified), an optional CPU architecture identifier may be specified in the filename (separated from the version with an underscore), as defined in the architecture vocabulary of the <i>ConditionArchitecture=</i> unit file setting, as documented in <b>systemd.unit</b>(5). Files whose name indicates an architecture not supported locally are filtered and not considered for the version comparison.</p>

<p>•The rest of the variable part is the version string.</p>
<p>Or in other words, the files in the &quot;.v/&quot; directories should follow one of these naming structures:</p>

<p>•<i>NAME</i>_<i>VERSION</i><i>.SUFFIX</i></p>

<p>•<i>NAME</i>_<i>VERSION</i>_<i>ARCHITECTURE</i><i>.SUFFIX</i></p>

<p>•<i>NAME</i>_<i>VERSION</i>+<i>LEFT</i><i>.SUFFIX</i></p>

<p>•<i>NAME</i>_<i>VERSION</i>+<i>LEFT</i>-<i>DONE</i><i>.SUFFIX</i></p>

<p>•<i>NAME</i>_<i>VERSION</i>_<i>ARCHITECTURE</i>+<i>LEFT</i><i>.SUFFIX</i></p>

<p>•<i>NAME</i>_<i>VERSION</i>_<i>ARCHITECTURE</i>+<i>LEFT</i>-<i>DONE</i><i>.SUFFIX</i></p> <h2>EXAMPLE</h2>
<p>Here's a more comprehensive example, further extending the one described above. Consider a directory /var/lib/machines/mymachine.raw.v/, which is populated with the following files:</p>

<p>•mymachine_7.5.13.raw</p>

<p>•mymachine_7.5.14_x86-64.raw</p>

<p>•mymachine_7.6.0_arm64.raw</p>

<p>•mymachine_7.7.0_x86-64+0-5.raw</p>
<p>Now invoke the following command on an x86-64 machine:</p>
 <pre>$ systemd-vpick --suffix=.raw /var/lib/machines/mymachine.raw.v/</pre> <p>This would resolve the specified path to /var/lib/machines/mymachine.raw.v/mymachine_7.5.14_x86-64.raw. Explanation: even though mymachine_7.7.0_x86-64+0-5.raw has the newest version, it is not preferred because its tries left counter is zero. And even though mymachine_7.6.0_arm64.raw has the second newest version it is also not considered in this case, because we operate on an x86_64 system and the image is intended for arm64 CPUs. Finally, the mymachine_7.5.13.raw image is not considered because it is older than mymachine_7.5.14_x86-64.raw.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemd-vpick/">systemd-vpick</a></b>(1), <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b>systemd-dissect</b>(1), <b>systemd.exec</b>(5), <b>systemd-sysupdate</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.10 Version Format Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/version_format_specification/</p>
<dl> 
<dt> 2.</dt> 
<dd>Automatic Boot Assessment</dd>
</dl>
<p>https://systemd.io/AUTOMATIC_BOOT_ASSESSMENT/</p>
