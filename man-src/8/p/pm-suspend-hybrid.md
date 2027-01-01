---
title: "pm-suspend-hybrid(8)"
name: "pm-suspend-hybrid"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pm-suspend-hybrid/"
description: "pm-action – Suspend or Hibernate your computer"
---

<p>pm-action – Suspend or Hibernate your computer</p> <h2>SYNOPSIS</h2>
<p>pm-hibernate [--help]</p><p>pm-suspend [--quirk-*] [--help]</p><p>pm-suspend-hybrid [--quirk-*] [--help]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pm-action</b>, <b>pm-hibernate</b>, <b>pm-suspend</b> and <b>pm-suspend-hybrid</b> commands. This manual page was originally written for the Debian(TM) distribution and has been adopted by the pm-utils project.</p>
<p>These commands can be used to put the machine in a sleep state. The precise way how this is done can be influenced by installing executables and configuration snippets. For some options external programs are needed.</p>
<p>These commands will usually be called by <b>UPower</b> or <b>hald</b> when triggered to do so by a program in a desktop session such as <b>gnome-power-manager</b>. Calling them from the command line is also possible, but it is not guaranteed that all programs in your desktop session keep working as expected.</p>
<p><b>pm-suspend</b></p>
<p>During suspend most devices are shutdown, and system state is saved in RAM. The system still requires power in this state. Most modern systems require 3 to 5 seconds to enter and leave suspend, and most laptops can stay in suspend mode for 1 to 3 days before exhausting their battery.</p>
<p><b>pm-hibernate</b></p>
<p>During hibernate the system is fully powered off, and system state is saved to disk. The system does not require power, and can stay in hibernate mode indefinitely. Most modern systems require 15 to 45 seconds to enter and leave hibernate, and entering and leaving hibernate takes longer when you have more memory.</p>
<p><b>pm-suspend-hybrid</b></p>
<p>Hybrid-suspend is the process where the system does everything it needs to hibernate, but suspends instead of shutting down. This means that your computer can wake up quicker than for normal hibernation if you do not run out of power, and you can resume even if you run out of power. s2both(8) is an hybrid-suspend implementation.</p> <h2>OPTIONS</h2>
<p>On some hardware putting the video card in the suspend state and recovering from it needs some special quirk handling. With the --quirk-* options of the <b>pm-suspend</b> and <b>pm-suspend-hybrid</b> commands you can select which quirks should be used.</p>
<p>If <b>pm-suspend</b>, <b>pm-hibernate</b>, or <b>pm-suspend-hybrid</b> are invoked without any commandline parameters, they will try to grab the correct quirks from the internal quirk database.</p>
<p><b>--quirk-dpms-on</b></p>
<p>This option forces the video hardware to turn on the screen during resume. Most video adapters turn on the screen themselves, but if you get a blank screen on resume that can be turned back on by moving the mouse or typing then this option may be useful.</p>
<p><b>--quirk-dpms-suspend</b></p>
<p>This option forces the video hardware to turn off the screen when suspending. Most video adapters seem to do this correctly, but some do not, which wastes lots of power. If your screen is still on after successfully suspending you may need to use this option.</p>
<p><b>--quirk-radeon-off</b></p>
<p>This option forces Radeon hardware to turn off the display during suspend and turn it back on during resume. You only need to do this on some old ThinkPads of the '30 series (T30, X31, R32,... ) with Radeon video hardware.</p>
<p><b>--quirk-s3-bios</b></p>
<p>This option calls the video BIOS during S3 resume. Unfortunately, it is not always allowed to call the video BIOS at this point, so sometimes adding this option can actually break resume on some systems.</p>
<p><b>--quirk-s3-mode</b></p>
<p>This option initializes the video card into a VGA text mode, and then uses the BIOS to set the video mode. On some systems S3 BIOS only initializes the video BIOS to text mode, and so both S3 BIOS and S3 MODE are needed.</p>
<p><b>--quirk-vbe-post</b></p>
<p>This option will attempt to reinitialize the video card when resuming from suspend, using the same code the system BIOS uses at boot in order to initialize the video hardware. Not all video cards need this, and using this option on systems where it is not needed can cause a system to lock up when resuming.</p>
<p><b>--quirk-vbemode-restore</b></p>
<p>This option will save and restore the current VESA mode which may be necessary to avoid X screen corruption. Using this feature on Intel graphics hardware is probably a bad idea.</p>
<p><b>--quirk-vbestate-restore</b></p>
<p>This option saves and restores some low level hardware state which may be invalid after suspend.</p>
<p><b>--quirk-vga-mode-3</b></p>
<p>This option will try to force the video card into a standard text mode on resume.</p>
<p><b>--quirk-save-pci</b></p>
<p>Save the PCI config space for the VGA card.</p>
<p><b>--store-quirks-as-lkw</b></p>
<p>Save the quirks the video adaptor required by <b>pm-suspend</b> or <b>pm-suspend-hybrid</b> as an .quirkdb file that is specific to this system. The file will be saved in /var/cache/pm-utils/last_known_working.quirkdb. This parameter will only save the actual quirks that were used to successfully suspend/resume a system, and will be specific to the exact configuration of that system, including the video hardware, video driver, and whether or not kernel modesetting was used. If the system configuration changes, like after a kernel upgrade, this file will be overwritten.</p> <h2>FILES</h2>
<p>/etc/pm/config.d</p>
<p>The files in this directory are evaluated in C sort order. These files can be provided by individual packages outside of pm-utils. If a global configuration variable is set, the value set to will be appended to the previous value. If any other variable is set, it will be ignored. The syntax is simply: VAR_NAME=value. See the CONFIGURATION VARIABLES section for valid variables defined by pm-utils. External packages can define others, see their respective documentation for more information.</p>
<p>/etc/pm/sleep.d, /usr/lib/pm-utils/sleep.d</p>
<p>Programs in these directories (called hooks) are combined and executed in C sort order before suspend and hibernate with as argument 'suspend' or 'hibernate'. Afterwards they are called in reverse order with argument 'resume' and 'thaw' respectively. If both directories contain a similar named file, the one in /etc/pm/sleep.d will get preference. It is possible to disable a hook in the distribution directory by putting a non-executable file in /etc/pm/sleep.d, or by adding it to the HOOK_BLACKLIST configuration variable.</p>
<p>/var/log/pm-suspend.log</p>
<p>The log file shows what was done on the last suspend/hibernate and resume/thaw.</p> <h2>SLEEP HOOK ORDERING CONVENTION</h2>
<p>00 - 49</p>
<p>User and most package supplied hooks. If a hook assumes that all of the usual services and userspace infrastructure is still running, it should be here.</p>
<p>50 - 74</p>
<p>Service handling hooks. Hooks that start or stop a service belong in this range. At or before 50, hooks can assume that all services are still enabled.</p>
<p>75 - 89</p>
<p>Module and non-core hardware handling. If a hook needs to load/unload a module, or if it needs to place non-video hardware that would otherwise break suspend or hibernate into a safe state, it belongs in this range. At or before 75, hooks can assume all modules are still loaded.</p>
<p>90 - 99</p>
<p>Reserved for critical suspend hooks.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>Configuration variables defined by pm-utils. These can be set in any file in /etc/pm/config.d/.</p>
<p><b>SLEEP_MODULE [=kernel]</b></p>
<p>The default suspend backend to use. Valid values are:</p><p><i>kernel</i></p>
<p>The built-in kernel suspend/resume support. Use this if nothing else is supported on your system. The kernel backend is always used if nothing else is available.</p>
<p><i>uswsusp</i></p>
<p>If your system has support for the userspace suspend programs (s2ram/s2disk/s2both), then use this.</p>
<p><i>tuxonice</i></p>
<p>If your system has support for tuxonice/suspend2, use this.</p>
 <p><b>HIBERNATE_RESUME_POST_VIDEO [=no]</b></p>
<p>If video should be posted after hibernate, just like after suspend. You should not normally need to set this.</p>
<p><b>SUSPEND_MODULES</b></p>
<p>Space separated list of modules to unload before suspend.</p>
<p><b>HOOK_BLACKLIST</b></p>
<p>Space separated list of hooks that should be disabled.</p>
<p><b>ADD_PARAMETERS</b></p>
<p>Space separated list of command line parameters that should be added. If special quirks are needed for your system, you can add them here.</p>
<p><b>DROP_PARAMETERS</b></p>
<p>Space separated list of command line parameters that should be ignored. If particular quirks are causing problems for your system, you can add them here. If you want to remove all parameters use <i>all</i>.</p>
<p><b>HIBERNATE_MODE</b></p>
<p>Default method to power down the system when hibernating. If not set, the system will use the kernel default as a default value. Check /sys/power/disk for valid values. The default value will be surrounded by [square brackets].</p>
<p><b>NEED_CLOCK_SYNC</b></p>
<p>If your system clock drifts across a suspend/resume or hibernate/thaw cycle, you should set this to true. This will cause pm-utils to synchronize the system clock whenever going through a sleep/wake cycle at the expense of making suspend/resume take longer.</p>
<p><b>PM_HIBERNATE_DELAY [=900]</b></p>
<p>If you are using kernel suspend/resume and invoke <b>pm-suspend-hybrid</b>, this environment variable controls how many seconds the system will wait after going into suspend before waking back up and hibernating. By default, this is set to 900 seconds (15 minutes).</p> <h2>RETURN VALUES</h2>
<p>Return values less than 128 mean that pm-action failed before trying to put the system in the requested power saving state. A return value of 128 means that pm-action tried to put the machine in the requested power state but failed. A return value greater than 128 means pm-action encountered an error and also failed to enter the requested power saving state.</p> <h2>DEBUGGING</h2>
<p>Debugging suspend/resume can be a tricky process, and is covered in more detail in /usr/share/doc/pm-utils/README.debugging.</p> <h2>BUGS</h2>
<p>The upstream BTS can be found at <b>https://bugs.freedesktop.org/</b>. Select 'pm-utils' as product.</p> <h2>SEE ALSO</h2>
<p><b>s2ram</b>(8), <b>s2disk</b>(8), <b>s2both</b>(8), <b><a href="/docs/linux/man/1-pm-is-supported/">pm-is-supported</a></b>(1), <b><a href="/docs/linux/man/8-pm-powersave/">pm-powersave</a></b>(8), <b>vbetool</b>(8), <b><a href="/docs/linux/man/8-radeontool/">radeontool</a></b>(8)</p> <h2>AUTHOR</h2>
<p><b>Tim Dijkstra</b> &lt;tim@famdijkstra.org&gt;</p>
<p>Manpage author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Tim Dijkstra <br/>
</p>
<p>This manual page was originally written for the Debian(TM) system, and has been adopted by the pm-utils project.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
