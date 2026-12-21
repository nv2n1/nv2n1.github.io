---
title: "rtcwake(8)"
name: "rtcwake"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rtcwake/"
description: "rtcwake – enter a system sleep state until specified wakeup time"
---

<p>rtcwake – enter a system sleep state until specified wakeup time</p> <h2>SYNOPSIS</h2>
<pre><code>rtcwake [options] [-d device] [-m
    standby_mode] {-s seconds|-t time_t}</code></pre><h2>DESCRIPTION</h2>
<p>This program is used to enter a system sleep state and to automatically wake from it at a specified time.</p>
<p>This uses cross-platform Linux interfaces to enter a system sleep state, and leave it no later than a specified time. It uses any RTC framework driver that supports standard driver model wakeup flags.</p>
<p>This is normally used like the old <b>apmsleep</b> utility, to wake from a suspend state like ACPI S1 (standby) or S3 (suspend-to-RAM). Most platforms can implement those without analogues of BIOS, APM, or ACPI.</p>
<p>On some systems, this can also be used like <b>nvram-wakeup</b>, waking from states like ACPI S4 (suspend to disk). Not all systems have persistent media that are appropriate for such suspend modes.</p>
<p>Note that alarm functionality depends on hardware; not every RTC is able to set up an alarm up to 24 hours in the future.</p>
<p>The suspend setup may be interrupted by active hardware; for example wireless USB input devices that continue to send events for some fraction of a second after the return key is pressed. <b>rtcwake</b> tries to avoid this problem and it waits to the terminal to settle down before entering a system sleep.</p> <h2>OPTIONS</h2>
<p><b>-A</b>, <b>--adjfile</b> <i>file</i></p>
<p>Specify an alternative path to the adjust file.</p>
<p><b>-a</b>, <b>--auto</b></p>
<p>Read the clock mode (whether the hardware clock is set to UTC or local time) from the <i>adjtime</i> file, where <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8) stores that information. This is the default.</p>
<p><b>--date</b> <i>timestamp</i></p>
<p>Set the wakeup time to the value of this timestamp. The format of <i>timestamp</i> can be any of the following:</p> <pre> YYYYMMDDhhmmss
 &quot;YYYY-MM-DD hh:mm:ss&quot;
 &quot;YYYY-MM-DD hh:mm&quot;      (seconds is 00)
 YYYY-MM-DD              (time is 00:00:00)
 hh:mm:ss                (date is today)
 hh:mm                   (date is today, seconds is 00)
 +number[smhd]           (seconds/minutes/hours/days after now)
 tomorrow                (time is 00:00:00)</pre> <p>Examples of the <b>+</b><i>number</i>[<b>smhd</b>] format are: <b>+5m</b>, <b>+6h</b>, <b>+2d</b>. The unit specifier may be longer: <b>+5min</b>, <b>+6hours</b>, <b>+2days</b>.</p> <p><b>-d</b>, <b>--device</b> <i>device</i></p>
<p>Use the specified <i>device</i> instead of <b>rtc0</b> as realtime clock. This option is only relevant if your system has more than one RTC. You may specify <b>rtc1</b>, <b>rtc2</b>, ... here.</p>
<p><b>-l</b>, <b>--local</b></p>
<p>Assume that the hardware clock is set to local time, regardless of the contents of the <i>adjtime</i> file.</p>
<p><b>--list-modes</b></p>
<p>List available <b>--mode</b> option arguments.</p>
<p><b>-m</b>, <b>--mode</b> <i>mode</i></p>
<p>Go into the given standby state. Valid values for <i>mode</i> are:</p><p><b>standby</b></p>
<p>ACPI state S1. This state offers minimal, though real, power savings, while providing a very low-latency transition back to a working system. This is the default mode.</p>
<p><b>freeze</b></p>
<p>The processes are frozen, all the devices are suspended and all the processors idled. This state is a general state that does not need any platform-specific support, but it saves less power than Suspend-to-RAM, because the system is still in a running state. (Available since Linux 3.9.)</p>
<p><b>mem</b></p>
<p>ACPI state S3 (Suspend-to-RAM). This state offers significant power savings as everything in the system is put into a low-power state, except for memory, which is placed in self-refresh mode to retain its contents.</p>
<p><b>disk</b></p>
<p>ACPI state S4 (Suspend-to-disk). This state offers the greatest power savings, and can be used even in the absence of low-level platform support for power management. This state operates similarly to Suspend-to-RAM, but includes a final step of writing memory contents to disk.</p>
<p><b>off</b></p>
<p>ACPI state S5 (Poweroff). This is done by calling '/sbin/shutdown'. Not officially supported by ACPI, but it usually works.</p>
<p><b>no</b></p>
<p>Don’t suspend, only set the RTC wakeup time.</p>
<p><b>on</b></p>
<p>Don’t suspend, but read the RTC device until an alarm time appears. This mode is useful for debugging.</p>
<p><b>disable</b></p>
<p>Disable a previously set alarm.</p>
<p><b>show</b></p>
<p>Print alarm information in format: &quot;alarm: off|on &lt;time&gt;&quot;. The time is in <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) output format, e.g., &quot;alarm: on Tue Nov 16 04:48:45 2010&quot;.</p> <p><b>-n</b>, <b>--dry-run</b></p>
<p>This option does everything apart from actually setting up the alarm, suspending the system, or waiting for the alarm.</p>
<p><b>-s</b>, <b>--seconds</b> <i>seconds</i></p>
<p>Set the wakeup time to <i>seconds</i> in the future from now.</p>
<p><b>-t</b>, <b>--time</b> <i>time_t</i></p>
<p>Set the wakeup time to the absolute time <i>time_t</i>. <i>time_t</i> is the time in seconds since 1970-01-01, 00:00 UTC. Use the <b><a href="/docs/linux/man/1-date/">date</a></b>(1) tool to convert between human-readable time and <i>time_t</i>.</p>
<p><b>-u</b>, <b>--utc</b></p>
<p>Assume that the hardware clock is set to UTC (Universal Time Coordinated), regardless of the contents of the <i>adjtime</i> file.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>NOTES</h2>
<p>Some PC systems can’t currently exit sleep states such as <b>mem</b> using only the kernel code accessed by this driver. They need help from userspace code to make the framebuffer work again.</p> <h2>FILES</h2>
<p><i>/etc/adjtime</i></p> <h2>HISTORY</h2>
<p>The program was posted several times on LKML and other lists before appearing in kernel commit message for Linux 2.6 in the GIT commit 87ac84f42a7a580d0dd72ae31d6a5eb4bfe04c6d.</p> <h2>AUTHORS</h2>
<p>The program was written by <i>David Brownell</i> &lt;dbrownell@users.sourceforge.net&gt; and improved by <i>Bernhard Walle</i> &lt;bwalle@suse.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>This is free software. You may redistribute copies of it under the terms of the <i>GNU General Public License</i> &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-adjtime_config/">adjtime_config</a></b>(5), <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8), <b><a href="/docs/linux/man/1-date/">date</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>rtcwake</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
