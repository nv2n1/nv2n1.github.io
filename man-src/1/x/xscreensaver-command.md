---

title: "xscreensaver-command(1)"
name: "xscreensaver-command"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xscreensaver-command/"
description: "xscreensaver-command – control a running xscreensaver process"
---

<p>xscreensaver-command – control a running xscreensaver process</p> <h2>SYNOPSIS</h2>
<pre><code>xscreensaver-command [--display host:display.screen] [--help | --quiet | --verbose | --activate | --deactivate | --cycle | --next | --prev | --select n | --lock | --suspend | --exit | --restart | --time | --watch | --version]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xscreensaver-command</i> program controls a running <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) daemon.</p> <h2>OPTIONS</h2>
<p><i>xscreensaver-command</i> accepts the following command-line options:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Prints a brief summary of command-line options.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Only print output if an error occurs.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Opposite of --quiet. Default.</dd> 
<dt><b>--activate</b></dt> 
<dd>Tell xscreensaver to turn on immediately (that is, blank the screen, as if the user had been idle for long enough.) The screensaver will deactivate as soon as there is any user activity, as usual.</dd> 
<dt><b>--deactivate</b></dt> 
<dd>This tells xscreensaver to pretend that there has just been user activity. This means that if the screensaver is active (the screen is blanked), then this command will cause the screen to un-blank as if there had been keyboard or mouse activity. If the screen is locked, then the password dialog will pop up first, as usual. If the screen is not blanked, then this simulated user activity will re-start the countdown (so, issuing the <i>--deactivate</i> command periodically is <i>one</i> way to prevent the screen from blanking.)</dd> 
<dt><b>--cycle</b></dt> 
<dd>If the screensaver is active (the screen is blanked), then stop the current graphics demo and run a new one (chosen randomly.)</dd> 
<dt><b>--next</b></dt> 
<dd>This is like either <i>--activate</i> or <i>--cycle</i>, depending on which is more appropriate, except that the graphics hack that will be run is the next one in the list, instead of a randomly-chosen one. In other words, repeatedly executing --next will cause the xscreensaver process to invoke each graphics demo sequentially. (Though using the <i>--settings</i> option is probably an easier way to accomplish that.)</dd> 
<dt><b>--prev</b></dt> 
<dd>This is like <i>--next</i>, but cycles in the other direction.</dd> 
<dt><b>--select<i> </i><i>number</i><i></i></b></dt> 
<dd>Like <i>--activate</i>, but runs the <i>N</i>th element in the list of hacks. By knowing what is in the <i>programs</i> list, and in what order, you can use this to activate the screensaver with a particular graphics demo. (The first element in the list is numbered 1, not 0.)</dd> 
<dt><b>--lock</b></dt> 
<dd>Tells the running xscreensaver process to lock the screen immediately. This is like <i>--activate</i>, but forces locking as well, even if locking is not the default (that is, even if xscreensaver's <i>lock</i> resource is false, and even if the <i>lockTimeout</i> resource is non-zero.) <p>Note that locking doesn't work unless the <i>xscreensaver</i> process is running as you. See <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) for details.</p> </dd> 
<dt><b>--suspend</b></dt> 
<dd>Like <i>--activate</i>, but ignores <i>lockTimeout</i> and immediately powers off the screen without fading out. This is intended to be run just after your laptop's lid is closed, and just before the CPU halts, to lock things down quickly.</dd> 
<dt><b>--exit</b></dt> 
<dd>Causes the xscreensaver process to exit gracefully. This does nothing if the display is currently locked. <b>Warning:</b> never use <i>kill -9</i> with <i>xscreensaver</i>. That can leave things in an inconsistent state, and you may need to log out to repair the damage.</dd> 
<dt><b>--restart</b></dt> 
<dd>Causes the screensaver process to exit and then restart with the same command line arguments as last time. You shouldn't really need to do this, since xscreensaver notices when the <i>.xscreensaver</i> file has changed and re-reads it as needed.</dd> 
<dt><b>--time</b></dt> 
<dd>Prints the time at which the screensaver last activated or deactivated (roughly, how long the user has been idle or non-idle: but not quite, since it only tells you when the screen became blanked or un-blanked.)</dd> 
<dt><b>--watch</b></dt> 
<dd>Prints a line each time the screensaver changes state: when the screen blanks, locks, unblanks, or when the running hack is changed. This option never returns; it is intended for use by shell scripts that want to react to the screensaver in some way. An example of its output would be: <pre>	BLANK Fri Nov  5 01:57:22 1999
	RUN 34
	RUN 79
	RUN 16
	LOCK Fri Nov  5 01:57:22 1999
	RUN 76
	RUN 12
	UNBLANK Fri Nov  5 02:05:59 1999

    </pre> The above shows the screensaver activating, running three different hacks, then locking (perhaps because the lock-timeout went off) then unblanking (because the user became active, and typed the correct password.) The hack numbers are their index in the `programs' list (starting with 1, not 0, as for the <i>--select</i> command.) <p>For example, suppose you want to run a program that turns down the volume on your machine when the screen blanks, and turns it back up when the screen un-blanks. You could do that by running a Perl program like the following in the background. The following program tracks the output of the <i>--watch</i> command and reacts accordingly:</p> <pre>	#!/usr/bin/perl
	my $blanked = 0;
	open (my $in, &quot;xscreensaver-command -watch |&quot;) || die;
	while (&lt;$in&gt;) {
	  if (m/^(BLANK|LOCK)/) {
	    if (!$blanked) {
	      system (&quot;sound-off&quot;);
	      $blanked = 1;
	    }
	  } elsif (m/^UNBLANK/) {
	    system (&quot;sound-on&quot;);
	    $blanked = 0;
	  }
	}

    </pre> Note that LOCK might come either with or without a preceding BLANK (depending on whether the lock-timeout is non-zero), so the above program keeps track of both of them.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the version of xscreensaver that is currently running on the display: that is, the actual version number of the running xscreensaver background process, rather than the version number of xscreensaver-command. (To see the version number of <i>xscreensaver-command</i> itself, use the <i>--help</i> option.)</dd>
</dl> <h2>STOPPING GRAPHICS</h2>
<p>If xscreensaver is running, but you want it to stop running screen hacks (e.g., if you are logged in remotely, and you want the console to remain locked but just be black, with no graphics processes running) you can accomplish that by simply powering down the monitor remotely. In a minute or so, xscreensaver will notice that the monitor is off, and will stop running screen hacks. You can power off the monitor like so:</p>
<pre>	xset dpms force off

</pre>
<p>See the <b><a href="/docs/linux/man/1-xset/">xset</a></b>(1) manual for more info.</p>
<p>You can also use <b>xscreensaver-settings</b>(1) to make the monitor power down after a few hours, meaning that xscreensaver will run graphics until it has been idle for the length of time you specified; and after that, the monitor will power off, and screen hacks will stop being run.</p> <h2>DIAGNOSTICS</h2>
<p>If an error occurs while communicating with the <i>xscreensaver</i> daemon, or if the daemon reports an error, a diagnostic message will be printed to stderr, and <i>xscreensaver-command</i> will exit with a non-zero value. If the command is accepted, an indication of this will be printed to stdout, and the exit value will be zero.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the host and display number of the screen whose saver is to be manipulated.</dd> 
<dt><b>PATH</b></dt> 
<dd>to find the executable to restart (for the <i>--restart</i> command). Note that this variable is consulted in the environment of the <i>xscreensaver</i> process, not the <i>xscreensaver-command</i> process.</dd>
</dl> <h2>UPGRADES</h2>
<p>The latest version of <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) and related tools can always be found at https://www.jwz.org/xscreensaver/</p> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xscreensaver-settings</b>(1), <b><a href="/docs/linux/man/1-xset/">xset</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1992-2022 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;.</p>
<p>Please let me know if you find any bugs or make any improvements.</p>
