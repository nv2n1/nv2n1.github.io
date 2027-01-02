---
title: "shellia(7)"
name: "shellia"
section: "7"
letter: "s"
url: "/docs/linux/man/7-shellia/"
description: "shellia is a library that allows one to run shell scripts interactive. The word interactive is the most characteristic adjective for shellia and the shortest abbreviation found for interactive is ia. Such a short..."
---

<p>shellia - library for interactive shell scripts</p> <h2>SYNOPSIS</h2>
<pre><code>. /usr/share/shellia/ia[.interactive|.check|.debug|]</code></pre><h2>NAME</h2>
<p><b>shellia</b> is a library that allows one to run <b>shell</b> scripts interactive. The word interactive is the most characteristic adjective for <b>shellia</b> and the shortest abbreviation found for interactive is <b>ia</b>. Such a short abbreviation is needed, because most commands brought by <b>shellia</b> start with this short prefix <b>ia</b>. <b>shellia</b> is composed from <b>shell</b> and <b>ia</b>.</p>
<p>See also <b>PREFIX</b> in shellia(3).</p> <h2>DESCRIPTION</h2>
<p><b>shellia</b> is a library that allows one to run shell scripts silently or interactive and helps to check errors of commands that are combined in <b>steps</b>.</p>
<p>This makes it easy to familiarize oneself with a shell script that uses <b>shellia</b> and find unexpected behaviour in the shell script. Also when running the shell script silently <b>shellia</b> can check it <b>step</b> by <b>step</b>.</p>
<p>Shell scripts often become large with many subfunctions, calling many commands. This leads to the following problems, where <b>shellia</b> can help:</p> <ul> <li>It is not easy to run only parts of the script, to learn about an existing script, to find an error in a script, to change the order of parts of the script for testing or to rerun only a part of the script that failed.</li> <li>It is not easy to find out, from which part of the script errors, warnings or messages that appear on stdout or stderr are created. And it is often not clear if output of a shell script is ok and can be ignored.</li> <li>Often commands are started in a shell script without checking for Errors because this would make the scripts too complex.</li> <li>Many programs can only enable debug at start time. This can result in much debug output, also if only specific debug output is needed.</li>
</ul><p>The shellia library can help with the following features.</p> <ul> <li>run a script or parts of a script interactively</li> <li>check each command for unexpected output or returncode</li> <li>jump to interactive mode if an error occurs or exit the script</li> <li>helps to structure large scripts</li> <li>in interactive mode shellia can toggled the debug output level</li>
</ul><h2>NOTES</h2>
<p>When building a <i>./script.using.shellia</i> the following hints may be helpful:</p> <h3>Do not use a single command as a step</h3>
<p>It is important to find the right size of a <b>step</b> to be uses in <b>shellia</b>. The idea of a <b>step</b> is not to check the execution of a single command. Instead a single command can be part of a function, that is called by a <b>step</b>.</p> <h3>Input and Output of a step</h3>
<p>Each <b>step</b> should be interactively runable by an end user of the script. This means the end user should be able to handle input and output of a <b>step</b>. This often means a <b>step</b> should not read stdin or send stdout to another <b>step</b>. For example a backup script could have one <b>step</b> to backup /home and another <b>step</b> to backup /usr. But a <b>step</b> that reads data from work disk and another <b>step</b> that writes backup data to a backup disk should better be combined in a single <b>step</b>.</p> <h3>Reasonable size of interactive steps</h3>
<p>If the user of the script can not imagine what an interactive <b>step</b> does, this <b>step</b> may be to detailed and to small. If to many errors may happen in the interactive <b>step</b>, the <b>step</b> may be to large. For example, if you need to mount an external disk, this should be a separate interactive <b>step</b>. Because this can give errors, if the disk is not readable. And this errors can again lead to follow up errors.</p> <h3>When to use check option -c and -C</h3>
<p>Both options will check the output and the exit code of a <b>step</b>. All output has to be allowed with extended regular expressions in <b>check-mode</b>. To be able to control the exit code in the same way, the line <i>exit=&lt;exit code&gt;</i> (with <i>&lt;exit code&gt;</i> replace by the exit code), will be added, if the exit code is nonzero.</p>
<p>With option <b>-c</b>, per default every output to <b>stdout</b> and <b>stderr</b> is seen as one output and is displayed as an error. The developer can change this with <b>ia_stdout</b> and <b>ia_ignore</b>. This means with <b>-c</b> every output is checked, also output that would normally go to <b>stdout</b>. This makes it easy to find changed output from a command used, e.g. when upgrading to a new operating system version.</p>
<p>With option <b>-C</b>, per default every output to <b>stdout</b> is unchanged and all output to <b>stderr</b> is seen as an error. The developer can ignore error output with <b>ia_ignore</b>. This means the developer has not to handle <b>stdout</b>, which can be good and bad.</p>
<p>If a <b>step</b> calls a program, that produces <i>stdout</i> and <i>stderr</i> output, and it is most important to retain the order of the output, option <b>-c</b> should be used. With option <b>-c</b> the output of both streams would be combined by <b>shellia</b> to one stream. If it is important to know if output is from <i>stdout</i> or from <i>stderr</i> to decide if it is an error, option <b>-C</b> should be used.</p> <h3>Use --quiet, --silent or similar if available</h3>
<p>If commands are used with check option <b>-c</b> or <b>-C</b>, less <b>ia_stdout</b> or <b>ia_stderr</b> lines have to written, if the commands create less output.</p> <h2>EXAMPLE</h2>
<p>For example imagine a backup script, that writes to an external disk, that should then contain an encrypted and bootable backup.</p>
<p>This script may call the following <b>steps</b>, that are itself functions in the script.</p>
<p>The main part of the script could look like this:</p> 
<pre>eval &quot;$ia_init&quot;
ia_add &quot;opencrypt &lt;-i&gt;&quot;
ia_add &quot;mountbkup &lt;-i&gt;&quot;
ia_add &quot;synccopy&quot;
ia_add &quot;lvcopyvms &lt;-i&gt;
ia_add &quot;fixcrypttab&quot;
ia_add &quot;fixfstab&quot;
ia_add &quot;prepare_chroot&quot;
ia_add &quot;fixinitrd&quot;
ia_add &quot;run_grub&quot;
ia_add &quot;clean_chroot&quot;
ia_add &quot;umountbkup &lt;-i&gt;&quot;
ia_add &quot;closecrypt &lt;-i&gt;&quot;
ia -C
</pre>
<h2>SEE ALSO</h2>
<p>shellia(1), shellia(3)</p> <h2>Author</h2>
<p>bernd.schumacher@hpe.com</p>
<p>License: GNU General Public License, version 3</p> <h2>Copyright</h2>
<p>Bernd Schumacher &lt;bernd.schumacher@hpe.com&gt; (2007-2020)</p>
