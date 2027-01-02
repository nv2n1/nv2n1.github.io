---
title: "laptop-mode.conf(8)"
name: "laptop-mode-conf"
section: "8"
letter: "l"
url: "/docs/linux/man/8-laptop-mode-conf/"
description: "/etc/laptop-mode/laptop-mode.conf – Configuration file for laptop-mode-tools."
---

<p><i>/etc/laptop-mode/laptop-mode.conf</i> - Configuration file for laptop-mode-tools.</p> <h2>DESCRIPTION</h2>
<p>This manual page documents the options that can be set in the <i>/etc/laptop-mode/laptop-mode.conf</i> configuration file and in the modular configuration files in the <i>/etc/laptop-mode/conf.d</i> directory. For a description of what laptop mode does, see the laptop_mode(8) manual page.</p>
 <h2>SETTINGS</h2>
<p>The syntax of options is <b>OPTION=value</b>. There are some groups of options that specify values depending on power state and laptop mode is enabled. These use the prefix &quot;LM_&quot; to indicate that a value is used only when laptop mode is enabled, &quot;NOLM_&quot; to indicate the opposite, &quot;AC_&quot; to indicate that a value is used only when the system is running on AC power, and &quot;BATT_&quot; to indicate that a value is used only when the system is running on batteries. Settings are prefixed with a combination of an optional LM_/NOLM_ prefix and an optional AC_/BATT_. For instance, the combination LM_AC_ means &quot;when the system is in laptop mode and on AC power&quot;. (Note that this situation happens only if <b>ENABLE_LAPTOP_MODE_ALWAYS</b> is enabled!) If one of the prefixes (either LM_/NOLM_ or AC_/BATT_) is missing, then the value is used independently of the state of laptop mode or AC power, respectively. Options that start with &quot;CONTROL_&quot; are boolean settings that determine whether laptop mode tools is allowed to control a certain aspect of your system. Boolean settings always expect &quot;0&quot; to indicate the false (negative/no/disabled) value, and &quot;1&quot; to indicate the true (positive/yes/enabled) value.</p>

<p>The following sections list the settings that are available in laptop-mode.conf and in the modular configuration files.</p>
<p><b>Note:</b> Many settings were moved from the main configuration file to the modular configuration files. The settings here are split out by modular configuration file, but in installations upgraded from version 1.36 or earlier they may appear in both. In such cases, the configuration settings in the main configuration file override those in the modular configuration files. To avoid confusion, it is advised to move the settings from the main configuration files to the modular configuration files when this situation is detected.</p>
 <h3><i>/etc/laptop-mode/conf.d/board-specific/</i></h3>
<p>The board-specific settings framework is for users and distributors who would like to ship their local customized settings on top of the default settings shipped upstream.</p>
<p>Add local customized settings under this folder to override the system defaults.</p>

 <h3><i>/etc/laptop-mode/laptop-mode.conf</i></h3>
<p>This is the main configuration file. It contains the settings for enabling and disabling, plus the core features: the Linux kernel laptop mode feature and related settings.</p>

<dl> 
<dt><b>ENABLE_LAPTOP_MODE_TOOLS</b></dt> 
<dd>This module determines if laptop-mode-tools should be run or not. Default is 1 Set it to 0 if you would like to completely disable laptop-mode-tools  </dd> 
<dt><b>VERBOSE_OUTPUT</b></dt> 
<dd>Set this to 1 if you want to see a lot of output when you start/stop laptop mode, and to 0 if you don't want this. Useful for debugging purposes.  </dd> 
<dt><b>LOG_TO_SYSLOG</b></dt> 
<dd>Set this to 1 if you want to log messages to syslog when you start/stop laptop mode, and to 0 if you don't want this. Useful for debugging purposes.  </dd> 
<dt><b>DEBUG</b></dt> 
<dd>Set this to 1 if you would like to execute the entire laptop-mode program in debug mode. WARNING: This will create a lot of text output. If you are debugging an individual module, perhaps you would want to enable each module specific debug mode (available in module conf files)   </dd> 
<dt><b>ENABLE_AUTO_MODULES</b></dt> 
<dd>Set this to 1 to enable all laptop mode tools modules that are termed safe to be enabled and are marked auto. With this option alone, you can enable all auto modules. In case you need to fine-control the behavior of individual modules, you can modify them accordingly. Default is 1   </dd> 
<dt><b>ENABLE_LAPTOP_MODE_ON_BATTERY</b></dt> 
 
<dt><b>ENABLE_LAPTOP_MODE_ON_AC</b></dt> 
<dd>These options determine whether laptop mode will be activated when the computer is on battery or on AC power, respectively. Note that if the system service laptop-mode is not started, then laptop mode will never be started, even if this option is enabled. <p>The ENABLE_LAPTOP_MODE_ON_AC setting is useful when you want to run on a headless machine, in low-power mode, for eg. a Jukebox.</p>  </dd> 
<dt><b>ENABLE_LAPTOP_MODE_WHEN_LID_CLOSED</b></dt> 
<dd>When this option is enabled, laptop mode will be activated when the laptop's lid is closed, even if the system is not working on batteries. Note that if the system service laptop-mode is not started, then laptop mode will never be started, even if this option is enabled. This feature is only supported on ACPI.  </dd> 
<dt><b>MINIMUM_BATTERY_CHARGE_PERCENT</b></dt> 
<dd>The minimum number of battery minutes, charge (in mAh) or charge (in mWh) that you want to have available while your laptop is in laptop mode. When the number of minutes/mAhs/mWhs goes below this value, the data loss sensitive features are automatically disabled. Note that some batteries do not report a discharge rate, which means that MINIMUM_BATTERY_MINUTES has no effect for these batteries. These options are only supported on ACPI.  </dd> 
<dt><b>DISABLE_LAPTOP_MODE_ON_CRITICAL_BATTERY_LEVEL</b></dt> 
<dd>If this option is enabled, the data loss sensitive features of laptop mode are disabled when the battery reports its state as &quot;critical&quot;. This option is only supported on ACPI.  </dd> 
<dt><b>DISABLE_BATTERY_ALARM_CHECK</b></dt> 
<dd>If this option is enabled, the alarm values are ignored from the battery. This is helpful if you have a broken battery which is reporting false alarms.  </dd> 
<dt><b>HD</b></dt> 
<dd>The hard drives which laptop mode should operate upon. If you have multiple hard drives, you should list them all in this option, separated by spaces, for example: &quot;/dev/hda /dev/hdb&quot;.  </dd> 
<dt><b>PARTITIONS</b></dt> 
<dd>This option specifies the partitions or mount points that laptop mode should operate upon. Separate the partitions or mount points by spaces. You can include the entry &quot;auto&quot; to stand for the partitions on the hard drives specified in the HD option.  </dd> 
<dt><b>LM_BATT_MAX_LOST_WORK_SECONDS</b></dt> 
 
<dt><b>LM_AC_MAX_LOST_WORK_SECONDS</b></dt> 
<dd>The maximum number of seconds worth of data that you can lose when power runs out or when the computer crashes. This is the maximum number of seconds that laptop mode will keep modified data in memory without being written to disk. (Note that the NOLM value is missing: modifying this value when laptop mode is disabled is extremely useless, as it won't save you any power, and will only lose you work.)  </dd> 
<dt><b>CONTROL_READAHEAD</b></dt> 
<dd>When this option is enabled, laptop mode tools controls the readahead on the filesystems it works upon.  </dd> 
<dt><b>LM_READAHEAD</b></dt> 
 
<dt><b>NOLM_READAHEAD</b></dt> 
<dd>The number of kilobytes to &quot;read ahead&quot; on your hard disks. Reading ahead means that whenever some data is read from disk, the data which is most likely to be accessed next is read as well, ahead of time. This then saves a hard disk spinup when the data is actually needed, because the data is then already in memory. Don't set this value too high, because the readahead applies to all files that are read!  </dd> 
<dt><b>CONTROL_NOATIME</b></dt> 
<dd>When this option is enabled, laptop mode tools places the &quot;noatime&quot; option in the mount options of your filesystems when laptop mode is active. This option has the effect of disabling access time logging on files, which may save some disk activity. If you use programs that depend on access times (e.g., mutt), then you should disable this option, or enable the <b>USE_RELATIME</b> option.  </dd> 
<dt><b>USE_RELATIME</b></dt> 
<dd>When this option is enabled together with the <b>CONTROL_NOATIME</b> option, laptop mode tools will use the relatime option instead of the noatime option. This option works for more applications, and still causes relatively low levels of disk writes. Note that this functionality is only available in recent kernel versions, and laptop mode tools will ignore this setting for kernels before 2.6.23.  </dd> 
<dt><b>CONTROL_HD_IDLE_TIMEOUT</b></dt> 
<dd>When this option is enabled, laptop mode tools adjusts your hard drives' idle timeouts, i.e., the time of inactivity before they spin down.  </dd> 
<dt><b>LM_AC_HD_IDLE_TIMEOUT_SECONDS</b></dt> 
 
<dt><b>LM_BATT_HD_IDLE_TIMEOUT_SECONDS</b></dt> 
 
<dt><b>NOLM_HD_IDLE_TIMEOUT_SECONDS</b></dt> 
<dd>These settings control the idle timeout for your hard drives. The values are specified in seconds. Values up to 20 minutes can be represented accurately by the hardware, anything above that is rounded down to half-hour precision. Use the value 0 to disable idle timeout.  </dd> 
<dt><b>CONTROL_HD_POWERMGMT</b></dt> 
<dd>When this option is enabled, laptop mode tools adjusts your hard drives' power management settings.  </dd> 
<dt><b>BATT_HD_POWERMGMT</b></dt> 
 
<dt><b>LM_AC_HD_POWERMGMT</b></dt> 
 
<dt><b>NOLM_AC_HD_POWERMGMT</b></dt> 
<dd>These values specify the power management level for your hard drives. The legal values for these options can be found in the <a href="/docs/linux/man/8-hdparm/">hdparm</a>(8) manual page, in the documentation of the <b>-B</b> option.  </dd> 
<dt><b>CONTROL_HD_WRITECACHE</b></dt> 
<dd>When this option is enabled, laptop mode tools controls your hard drives' write cache settings.  </dd> 
<dt><b>NOLM_AC_HD_WRITECACHE</b></dt> 
 
<dt><b>NOLM_BATT_HD_WRITECACHE</b></dt> 
 
<dt><b>LM_HD_WRITECACHE</b></dt> 
<dd>These options specify whether the write caches should be enabled for your hard drives.  </dd> 
<dt><b>CONTROL_SYSLOG_CONF</b> (deprecated)</dt> 
<dd>When this option is enabled, laptop mode tools controls <i>/etc/syslog.conf</i> as a symlink. This option is deprecated. Use the configuration-file-control module instead, which is configured in the <i>/etc/laptop-mode/conf.d/configuration-file-control.conf</i> module configuration file.  </dd>
</dl> <h3>Advanced laptop-mode.conf options</h3>
<p>These options normally do not need to be modified from their default values. Do not tweak these settings unless you know what you are doing.</p>

<dl> 
<dt><b>ASSUME_SCSI_IS_SATA</b></dt> 
<dd>This option, enabled by default, tells laptop mode tools to assume that a device /dev/sdX is a SATA device, and that it should be controlled using hdparm. If your /dev/sdX drives are really SCSI drives, disable this option.  </dd> 
<dt><b>ACPI_WITHOUT_AC_EVENTS</b></dt> 
<dd>Enable this option if you have a laptop with a buggy ACPI implementation that doesn't send out AC adapter events. Enabling this option will make laptop mode check the AC adapter state whenever the battery state changes, which achieves just about the same effect as responding to AC adapter events.  </dd> 
<dt><b>CONTROL_MOUNT_OPTIONS</b></dt> 
<dd>When this option is enabled, laptop mode tools is allowed to control the mount options for your filesystems. Disabling this will break <b>CONTROL_NOATIME</b>, but it will most probably also break laptop mode itself, as changes to the mount options are crucial for achieving spun-down hard drives.  </dd> 
<dt><b>LM_DIRTY_RATIO</b></dt> 
 
<dt><b>NOLM_DIRTY_RATIO</b></dt> 
<dd>This option specifies the percentage of system memory that is allowed to contain unwritten modified data when laptop mode is active.  </dd> 
<dt><b>LM_DIRTY_BACKGROUND_RATIO</b></dt> 
 
<dt><b>NOLM_DIRTY_BACKGROUND_RATIO</b></dt> 
<dd>This option specifies the percentage of system memory that is allowed to contain unwritten modified data after the DIRTY_RATIO barrier has been crossed. The effect of this option is that when more than DIRTY_RATIO percent of memory contains modified data, the system will synchronously write back data until only DIRTY_BACKGROUND_RATIO percent of memory contains modified data.  </dd> 
<dt><b>DEF_UPDATE</b></dt> 
 
<dt><b>DEF_XFS_AGE_BUFFER</b></dt> 
 
<dt><b>DEF_XFS_SYNC_INTERVAL</b></dt> 
 
<dt><b>DEF_XFS_BUFD_INTERVAL</b></dt> 
 
<dt><b>DEF_MAX_AGE</b></dt> 
<dd>These options contain the default (non-laptop-mode) values for some kernel options that are modified when laptop mode is active. You do not normally need to change these, they represent the normal kernel defaults.  </dd> 
<dt><b>XFS_HZ</b></dt> 
<dd>This option specifies the number of units in a second that is utilized by a 2.4 kernel. If you run a 2.4 kernel with an XFS filesystem on non-Intel hardware, you need to change this option to reflect the kernel &quot;ticks per second&quot; value, which is the kernel variable HZ. Unfortunately this is not exposed anywhere, so you'll have to specify it manually.  </dd> 
<dt><b>LM_SECONDS_BEFORE_SYNC</b> </dt> 
<dd>The number of seconds that laptop mode waits after the disk goes idle before it starts a full sync. This should always be less than your hard disk idle timeout, because otherwise you'll have a sync directly after your drive spins down. Two seconds is usually a good value for this option.  </dd> 
<dt><b>XFS_HZ</b> </dt> 
<dd>This option expresses the unit of the XFS tuning parameters. The default is 100. This option is only useful for 2.4 kernels that have a value for HZ that is not 100. In the 2.6 kernel series, the XFS interfaces were modified to always use USER_HZ (which is currently always 100), so for these kernels you do not need to modify this value. Also, on 2.4 kernels the value of HZ is 100 for the most common architectures, so you need only change this value if you use a less common architecture.   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/ethernet.conf</i></h3>
<p>The ethernet module allows you to control the behavior of your ethernet devices during AC and battery states.</p>

<dl> 
<dt><b>CONTROL_ETHERNET</b></dt> 
<dd>Enable this to control various aspects of power savings in the ethernet devices.  </dd> 
<dt><b>BATT_THROTTLE_ETHERNET=1</b></dt> 
 
<dt><b>LM_AC_THROTTLE_ETHERNET=0</b></dt> 
 
<dt><b>NOLM_AC_THROTTLE_ETHERNET=0</b></dt> 
<dd>These options specify the power states in which you would like to control the ethernet device  </dd> 
<dt><b>THROTTLE_SPEED</b></dt> 
<dd>Here, you can specify the throttling speed for your ethernet device. The default is &quot;slowest&quot;. Valid values are &quot;slowest&quot;, &quot;fastest&quot; or the speed of your ethernet device, like 1000. To know the exact speed of your ethernet device, you can use the ethtool tool.  </dd> 
<dt><b>DISABLE_WAKEUP_ON_LAN</b></dt> 
<dd>This setting controls the option to enable/disable the WoL (Wake On LAN) feature. It permanently disables the WOL feature on the ethernet device. Default is 1. Set it to 0 to enable the WOL feature.  </dd> 
<dt><b>ETHERNET_DEVICES</b></dt> 
<dd>Specify the list of ethernet devices to control. Defaults to eth0  </dd> 
<dt><b>DISABLE_ETHERNET_ON_BATTERY</b></dt> 
<dd>Set this to 1 if you want to completely disable your ethernet device when running on battery, and when no carrier is detected on the interface (e.g., no active cable is plugged in). Default is 0  </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/cpuhotplug.conf</i></h3>
<p>The cpuhotplug module allows you to switch off the CPU cores when running on battery</p>

<dl> 
<dt><b>CONTROL_CPU_HOTPLUG</b></dt> 
<dd>When this option is enabled, Laptop Mode Tools can hotplug your CPU, thus switching it offline, and conserving some power. NOTE: This module is NOT enabled by default  </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/cpufreq.conf</i></h3>
<p>The cpufreq module allows you to control the Linux kernel's CPU frequency scaling settings.</p>

<dl> 
<dt><b>CONTROL_CPU_FREQUENCY</b></dt> 
<dd>When this option is enabled, laptop mode tools controls your CPU's frequency scaling bounds and the scaling governor. This option is currently only supported on 2.6 kernels.  </dd> 
<dt><b>BATT_CPU_MAXFREQ</b></dt> 
 
<dt><b>BATT_CPU_INFREQ</b></dt> 
 
<dt><b>BATT_CPU_GOVERNOR</b></dt> 
 
<dt><b>BATT_CPU_IGNORE_NICE_LOAD</b></dt> 
 
<dt><b>LM_AC_CPU_MAXFREQ</b></dt> 
 
<dt><b>LM_AC_CPU_MINFREQ</b></dt> 
 
<dt><b>LM_AC_CPU_GOVERNOR</b></dt> 
 
<dt><b>LM_AC_CPU_IGNORE_NICE_LOAD</b></dt> 
 
<dt><b>NOLM_AC_CPU_MAXFREQ</b></dt> 
 
<dt><b>NOLM_AC_CPU_MINFREQ</b></dt> 
 
<dt><b>NOLM_AC_CPU_GOVERNOR</b></dt> 
 
<dt><b>NOLM_AC_CPU_IGNORE_NICE_LOAD</b></dt> 
<dd>These options specify the CPU frequency bounds and scaling governor in the various power states. You can change the <b>MAXFREQ</b> and <b>MINFREQ</b> values to any value listed in <br/> <i>/sys/devices/system/cpu/cpu0/cpufreq/scaling_available_frequencies</i>. <br/> <br/> In addition, you can use &quot;fastest&quot; and &quot;slowest&quot;. The GOVERNOR option controls the setting for <i>/sys/devices/system/cpu/cpufreq/scaling_governor</i>. The available options are dependent on the installed kernel. The most common ones are &quot;conservative&quot;, &quot;performance&quot; and &quot;ondemand&quot;. The <b>IGNORE_NICE_LOAD</b> option controls a setting that is available for the &quot;conservative&quot; and &quot;ondemand&quot; governors. Set this option to 1 if you want the frequency scaling governor to not increase the CPU frequency for the sake of low-priority (&quot;nice&quot;) background processes.  </dd> 
<dt><b>CONTROL_CPU_THROTTLING</b></dt> 
<dd>When this option is enabled, laptop mode tools controls your CPU's throttling level. It is only useful if your CPU doesn't support frequency scaling. This option is only supported on some ACPI hardware.  </dd> 
<dt><b>BATT_CPU_THROTTLING</b></dt> 
 
<dt><b>LM_AC_CPU_THROTTLING</b></dt> 
 
<dt><b>NOLM_AC_CPU_THROTTLING</b></dt> 
<dd>These options specify the throttling level for the CPU in the various power states. You can change it to any level listed in <i>/proc/acpi/processor/CPU0/throttling</i> (use only the number!). In addition, you can use &quot;maximum&quot; (which is the slowest option), &quot;minimum&quot; (full speed) and &quot;medium&quot; (about halfway).   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/sched-smt-power-savings.conf</i></h3>
<p>The sched-smt-power-savings module controls the behavior of the process scheduler on SMT boxes, when running in battery mode.</p>

<dl> 
<dt><b>CONTROL_SCHED_SMT_POWER_SAVINGS</b></dt> 
<dd>Set this to 1 to enable power savings in the process scheduler for SMT processors.   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/dpms-standby.conf</i></h3>
<p>The dpms-standby module allows you to control the DPMS standby timeouts for X displays.</p>

<dl> 
<dt><b>CONTROL_DPMS_STANDBY</b></dt> 
<dd>When this option is enabled, laptop mode will control the DPMS standby timeout for all X displays on the machine that users have logged on to. In short, this allows laptop mode to control the time after which your screen is blanked. <p>There is one limitation to this feature: the settings are not automatically applied to new X logons. This can be fixed by configuring the display manager. For the gdm display manager, configure a PostLogin directory (usually <i>/etc/gdm/PostLogin</i> or <i>/etc/X11/gdm/PostLogin</i>), and in that directory create a shell script called Default. In that file, include the command:</p>  </dd> 
 
<dd>( sleep 60 ; /usr/sbin/laptop_mode force ) &amp; <p>Similar configurations are possible for other window managers. Please consult your window manager documentation for more information.</p>  </dd> 
<dt><b>BATT_DPMS_STANDBY</b></dt> 
 
<dt><b>LM_AC_DPMS_STANDBY</b></dt> 
 
<dt><b>NOLM_AC_DPMS_STANDBY</b></dt> 
<dd>These options specify the display standby timeouts for the X displays, in seconds.     </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/terminal-blanking.conf</i></h3>
<p>The terminal-blanking module allows you to control the terminal blanking timeouts for the Linux text console.</p>

<dl> 
<dt><b>CONTROL_TERMINAL</b></dt> 
<dd>When this option is enabled, laptop mode will control the terminal blanking settings for Linux's virtual consoles.  </dd> 
<dt><b>TERMINALS</b></dt> 
<dd>This option should contain a space-separated list of console device files that should be affected by the terminal blanking settings. Only one console device file needs to be included, because the settings are shared between all virtual consoles. By default this setting is set to <i>/dev/tty1</i>.  </dd> 
<dt><b>BATT_TERMINAL_BLANK_MINUTES</b></dt> 
 
<dt><b>LM_AC_TERMINAL_BLANK_MINUTES</b></dt> 
 
<dt><b>NOLM_AC_TERMINAL_BLANK_MINUTES</b></dt> 
 
<dt><b>BATT_TERMINAL_POWERDOWN_MINUTES</b></dt> 
 
<dt><b>LM_AC_TERMINAL_POWERDOWN_MINUTES</b></dt> 
 
<dt><b>NOLM_AC_TERMINAL_POWERDOWN_MINUTES</b></dt> 
<dd>These options specify the terminal blanking and powerdown timeouts, in minutes. The allowed ranges are 1-60 minutes, or 0 to disable blanking or powerdown. The values are cumulative: the powerdown value is counted from the moment of screen blanking, not from the start of inactivity.     </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/lcd-brightness.conf</i></h3>
<p>The lcd-brightness module allows you to control the brightness of your LCD screen.</p>

<dl> 
<dt><b>CONTROL_BRIGHTNESS</b></dt> 
<dd>When this option is enabled, laptop mode will adjust your LCD screen's brightness settings, if possible. You must configure the following settings for this to work.  </dd> 
<dt><b>BATT_BRIGHTNESS_COMMAND</b></dt> 
 
<dt><b>LM_AC_BRIGHTNESS_COMMAND</b></dt> 
 
<dt><b>NOLM_AC_BRIGHTNESS_COMMAND</b></dt> 
 
<dt><b>BRIGHTNESS_OUTPUT</b></dt> 
<dd>The <b>BRIGHTNESS_COMMAND</b> settings specify commands that should be executed in order to set the brightness of your LCD. The <b>BRIGHTNESS_OUTPUT</b> setting specifies where the output of the command will be written. For instance, if your LCD's brightness is adjusted by writing a numeric value 3 to a file called <i>/proc/brightness</i>, you should set the command to &quot;echo 3&quot; and the output file to &quot;/proc/brightness&quot;. If your LCD's brightness is adjusted using a utility like &quot;toshset&quot;, you should include the entire toshset command line as the command, and set the output file to &quot;/dev/null&quot;.   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/kbd-backlight.conf</i></h3>
<p>The kbd-backlight module allows you to control the brightness of your LCD screen.</p>

<dl> 
<dt><b>CONTROL_KBDLIGHT</b></dt> 
<dd>When this option is enabled, laptop mode will adjust your keyboard backlight brightness settings, if possible. You must configure the following settings for this to work.  </dd> 
<dt><b>BATT_KBDLIGHT_COMMAND</b></dt> 
 
<dt><b>LM_AC_KBDLIGHT_COMMAND</b></dt> 
 
<dt><b>NOLM_AC_KBDLIGHT_COMMAND</b></dt> 
 
<dt><b>KBD_BRIGHTNESS_OUTPUT</b></dt> 
<dd>The <b>KBDLIGHT_COMMAND</b> settings specify commands that should be executed in order to set the brightness of your keyboard backlight. The <b>KBD_BRIGHTNESS_OUTPUT</b> setting specifies where the output of the command will be written. For instance, if your keyboard's backlight brightness is adjusted by writing a numeric value 3 to a file called <i>/proc/brightness</i>, you should set the command to &quot;echo 3&quot; and the output file to &quot;/proc/brightness&quot;. If your LCD's brightness is adjusted using a utility like &quot;toshset&quot;, you should include the entire toshset command line as the command, and set the output file to &quot;/dev/null&quot;.    </dd> 
<dt><b>CONTROL_VGASWITCHEROO</b></dt> 
<dd>When this option is enabled, laptop mode will use the vgaswitcheroo interface to disable the unused hybrid graphics card. For this module to work, you need to ensure you have debugfs enabled/mounted  </dd> 
<dt><b>BATT_ENABLE_VGASWITCHEROO</b></dt> 
 
<dt><b>LM_AC_ENABLE_VGASWITCHEROO</b></dt> 
 
<dt><b>NOLM_AC_ENABLE_VGASWITCHEROO</b></dt> 
 
<dt><b>VGASWITCHEROO_FILE</b></dt> 
<dd>The above settings specify under what modes should vgaswitcheroo interface be used to enable/disable hybrid graphics. The <b>VGASWITCHEROO_FILE</b> setting specifies the vgaswitcheroo interface to talk to the Linux kernel for hybrid graphics power savings  </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/auto-hibernate.conf</i></h3>
<p>The auto-hibernate module allows you to automatically hibernate your computer when the battery goes critical or when the battery level goes below a certain threshold.</p>

<dl> 
<dt><b>ENABLE_AUTO_HIBERNATION</b></dt> 
<dd>When this option is enabled, laptop mode will automatically hibernate your computer when the battery level reaches a certain configurable threshold. This feature is only available when ACPI is enabled.  </dd> 
<dt><b>HIBERNATE_COMMAND</b></dt> 
<dd>This option specifies the command that laptop mode should execute when auto-hibernation is triggered. Normally, this is set to something like &quot;/usr/sbin/hibernate&quot;.  </dd> 
<dt><b>AUTO_HIBERNATION_BATTERY_CHARGE_PERCENT</b></dt> 
<dd>The battery level threshold for auto-hibernation, as a percentage of total battery design capacity.  </dd> 
<dt><b>AUTO_HIBERNATION_ON_CRITICAL_BATTERY_LEVEL</b></dt> 
<dd>When this option is enabled, auto-hibernation will kick in when the battery reports its state as &quot;critical&quot;.  </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/battery-level-polling.conf</i></h3>
<p>Some battery hardware does not send out proper level change events, or too infrequent ones. For such hardware, laptop mode tools will not detect that the battery has reached a critical level. The battery-level-polling module allows you to use the auto-hibernate module and the other battery level dependent features of laptop mode tools even when your battery does not send out frequent ACPI to indicate a change in level.</p>

<dl> 
<dt><b>CONTROL_BATTERY_LEVEL_POLLING</b></dt> 
<dd>When this option is enabled, laptop mode tools will automatically poll the battery level every once in a while to see if the levels have changed, and to see if actions should be taken as a consequence.  </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/start-stop-programs.conf</i></h3>
<p>The start-stop-programs module allows you to start or stop programs when the computer switches to a different power state.</p>

<dl> 
<dt><b>CONTROL_START_STOP</b></dt> 
<dd>If this option is enabled, laptop mode tools will automatically start and stop daemons or other programs for you. The actual configuration of which daemons are to be stopped/started is done by placing links to the daemons' init scripts in the following directories:</dd> 
<dt> <i>/etc/laptop-mode/batt-start</i></dt> 
 
<dt> <i>/etc/laptop-mode/batt-stop</i></dt> 
 
<dt> <i>/etc/laptop-mode/lm-ac-start</i></dt> 
 
<dt> <i>/etc/laptop-mode/lm-ac-stop</i></dt> 
 
<dt> <i>/etc/laptop-mode/nolm-ac-start</i></dt> 
 
<dt> <i>/etc/laptop-mode/nolm-ac-stop</i></dt> 
<dd>As you have probably guessed, the directories of the form &quot;X-stop-daemons&quot; should contain init scripts of daemons that you want stopped in mode X, while the directories of the form &quot;X-start-daemons&quot; should contain init scripts of daemons that you want started in mode X. Of course, it is possible to put in your own handling of modes as well: the only requirement on the scripts in the directories is that they handle the &quot;start&quot; and &quot;stop&quot; commands, like init scripts usually do. <p>The ordering of the script handling is as follows. When a mode is entered, the actions of the previous mode are undone, in reverse order. This means that if the previous mode had done &quot;daemon1 stop&quot;, &quot;daemon2 stop&quot; and &quot;daemon3 start&quot;, then the undoing actions will be &quot;daemon3 stop&quot;, &quot;daemon2 start&quot;, &quot;daemon1 start&quot;. After that, the stop-scripts for the new mode are called, and then the start-scripts are called. Please note that there is no detection of commonalities between modes at this point, i.e., if the mode you're coming from and the mode you're going to both specify that a daemon &quot;X&quot; should be stopped, then the daemon will be un-stopped (that is, started) while leaving the previous mode, and then stopped again.</p>   </dd> 
<dt><b>BATT_STOP</b></dt> 
 
<dt><b>BATT_START</b></dt> 
 
<dt><b>LM_AC_STOP</b></dt> 
 
<dt><b>LM_AC_START</b></dt> 
 
<dt><b>NOLM_AC_STOP</b></dt> 
 
<dt><b>NOLM_AC_START</b></dt> 
<dd>These options allow you to stop services (through their init scripts) in certain power states. Specify a space-separated list of service names in these options. These services are started/stopped together with the files from the directories mentioned above.     </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/ac97-powersave.conf</i></h3>
<p>The ac97-powersave module allows you to enable the Intel AC97 integrated audio power saving mode.</p>

<dl> 
<dt><b>CONTROL_AC97_POWER</b></dt> 
<dd>If this option is enabled, laptop mode tools will automatically enable the AC97 power saving settings. The power saving settings are always enabled, not only on battery power. Note: On some machines it has been reported that the AC97 power savings triggers the annoying click sound during power state transitions   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/nmi-watchdog.conf</i></h3>
<p>The nmi-watchdog module allows you to enable the NMI Watchdog timer power savings. Enabling this module lowers down one hw-pmu counter.</p>

<dl> 
<dt><b>CONTROL_NMI_WATCHDOG</b></dt> 
<dd>If this option is enabled, laptop mode tools will automatically disable the NMI Watchdog timer when on battery. This module is part of auto modules. Thus enabling auto modules setting will activate this module automatically.  </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/nouveau.conf</i></h3>
<p>The nouveau module allows you to enable the power savings for nvidia cards with the nouveau device driver. Enabling this module should lower down power consumption.</p>

<dl> 
<dt><b>CONTROL_NOUVEAU</b></dt> 
<dd>If this option is enabled, laptop mode tools will automatically apply the power savings values when on battery. This module is part of auto modules. Thus enabling auto modules setting will activate this module automatically. <p>Please ensure that your nvidia card's power saving functionality are available through the nouveau driver. Also ensure to set the correct path for your device in &quot;<i>/sys/kernel/debug/dri/N/pstate</i>&quot; where N is the number enumerated for the device</p>  </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/pci-aspm.conf</i></h3>
<p>The pcie-aspm module allows you to enable the PCI Express (PCIe) Active State Power Management (ASPM).</p>

<dl> 
<dt><b>CONTROL_PCI_ASPM</b></dt> 
<dd>If this option is enabled, laptop mode tools will enable PCI ASPM powersave mode when on battery. This module is part of auto modules. Thus enabling auto modules setting will activate this module automatically. PCIe ASPM may require that the pcie_aspm=force kernel option is enabled.  </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/usb-autosuspend.conf</i></h3>
<p>This option has been superseded by the new runtime-pm.conf settings</p>
 <h3><i>/etc/laptop-mode/conf.d/runtime-pm.conf</i></h3>
<p>The runtime-pm module allows you to enable the Runtime Power Management framework for the Linux kernel.</p>

<dl> 
<dt><b>CONTROL_RUNTIME_AUTOSUSPEND</b></dt> 
<dd>If this option is enabled, laptop mode tools will automatically enable the USB autosuspend feature for all devices. The USB autosuspend feature will always be enabled, not only on battery power.  </dd> 
<dt><b>AUTOSUSPEND_RUNTIME_DEVID_BLACKLIST</b></dt> 
<dd>Here, you can specify the list of USB IDs that should not use autosuspend. Use lsusb to find out the IDs of your USB devices. Example: AUTOSUSPEND_RUNTIME_DEVID_BLACKLIST=&quot;046d:c025 0123:abcd&quot;  </dd> 
<dt><b>AUTOSUSPEND_RUNTIME_DEVTYPE_BLACKLIST</b></dt> 
<dd>Here, you can specify the list of device driver that should not use autosuspend. The driver type is given by &quot;DRIVER=...&quot; in a device's uevent file Example: AUTOSUSPEND_RUNTIME_DEVTYPE_BLACKLIST=&quot;usbhid usb-storage usbmouse&quot;  </dd> 
<dt><b>AUTOSUSPEND_USE_WHITELIST</b></dt> 
<dd>Set this to use opt-in/whitelist instead of opt-out/blacklist for deciding which devices should be autosuspended. AUTOSUSPEND_USE_WHITELIST=0 means AUTOSUSPEND_*_BLACKLIST will be used. AUTOSUSPEND_USE_WHITELIST=1 means AUTOSUSPEND_*_WHITELIST will be used.  </dd> 
<dt><b>AUTOSUSPEND_RUNTIME_DEVID_WHITELIST</b></dt> 
<dd>The list of Device IDs that should use autosuspend. Use system commands or look into sysfs to find out the IDs of your devices. Example: AUTOSUSPEND_DEVID_WHITELIST=&quot;046d:c025 0123:abcd&quot;  </dd> 
<dt><b>AUTOSUSPEND_RUNTIME_DEVTYPE_WHITELIST</b></dt> 
<dd>The list of device driver types that should use autosuspend. The driver type is given by &quot;DRIVER=...&quot; in a device's uevent file. Example: AUTOSUSPEND_DEVTYPE_WHITELIST=&quot;usbhid usb-storage usbmouse&quot;  </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/intel-hda-powersave.conf</i></h3>
<p>The intel-hda-powersave module allows you to enable the Intel HDA integrated audio power saving mode.</p>

<dl> 
<dt><b>CONTROL_INTEL_HDA_POWER</b></dt> 
<dd>If this option is enabled, laptop mode tools will automatically enable the Intel HDA power saving settings. The power saving settings are always enabled, not only on battery power.     </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/configuration-file-control.conf</i></h3>
<p>The configuration-file-control module allows you to switch between different configuration files when the computer is in different power states.</p>
<p>The primary use for this feature is for controlling the configuration files of syslog daemons. Syslog daemons have a tendency to sync their log files when entries are written to them. This causes disks to spin up, which is not very nice when you're trying to save power. The <i>syslog.conf</i> configuration file can be tweaked so that syslogd will <i>not</i> sync a given file, by prepending the log file name with a dash, like this:</p>

<dl> 
 
<dd>mail.* -/var/log/mail/mail.log  </dd>
</dl>
<p><b>Note:</b> This feature will NOT work if <b>CONTROL_SYSLOG_CONF</b> is set in laptop-mode.conf. To start using this feature, remove the <b>CONTROL_SYSLOG_CONF</b> section in laptop-mode.conf, and then restart the laptop-mode-tools service. The new config files have different names than the old ones, and settings are NOT migrated. You will have to do this manually.</p>

<dl> 
<dt><b>CONTROL_CONFIG_FILES</b></dt> 
<dd>If this option is enabled, laptop mode tools will use the following options to switch configuration files depending on the power state.  </dd> 
<dt><b>CONFIG_FILES</b></dt> 
<dd>This option should contain a space-separated list of configuration files that should be switched around depending on the power state.</dd> 
 
<dd>For each configuration file, the specific configuration files will be named as follows:  </dd> 
 
<dd><i>&lt;conffile&gt;-nolm-ac</i>  </dd> 
 
<dd><i>&lt;conffile&gt;-lm-ac</i>  </dd> 
 
<dd><i>&lt;conffile&gt;-batt</i>  </dd> 
 
<dd>The first file will be used when the system is on AC power and laptop mode is not active. The second file will be used when the system is on AC power and laptop mode is active. The third file will be used when the system is on battery power.  </dd> 
 
<dd>When the laptop mode tools service is enabled, it will replace the configuration files with a symlink to one of the three state-based configuration files. The original configuration file will be saved as &lt;config file&gt;.lmbackup, and it will be restored when the laptop mode tools service is disabled.  </dd> 
 
<dd>When you add files to this list, make sure to also add the appropriate programs and services to the configuration settings below.  </dd> 
 
<dd>You can create the alternate configuration files yourself. If you don't, they will be created by laptop mode tools the next time it is restarted. To force the files to be created, run the laptop-mode service init script with the &quot;restart&quot; parameter.  </dd> 
<dt><b>CONFIG_FILE_SIGNAL_PROGRAMS</b></dt> 
<dd>This option should contain a space-separated list of programs that should be signalled after the config files have been switched around. This only works for programs that respond to the SIGHUP signal by reloading their configuration files.  </dd> 
<dt><b>CONFIG_FILE_RELOAD_SERVICES</b></dt> 
<dd>This option should contain a space-separated list of services which should be reloaded after the config files have been switched around.   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/wireless-power.conf</i></h3>
<p>The wireless-power module allows you to alter the power management settings for wireless network adapters that support the iwconfig &quot;power&quot; option. This module is not usable for Intel network adapters that use the iwlwifi or ipw drivers, they are supported by separate modules described below.</p>

<dl> 
<dt><b>CONTROL_WIRELESS_POWER_SAVING</b></dt> 
<dd>If this option is enabled, laptop mode tools will set the wireless power saving mode settings based on the power state.  </dd> 
<dt><b>WIRELESS_AC_POWER_SAVING</b></dt> 
 
<dt><b>WIRELESS_BATT_POWER_SAVING</b></dt> 
<dd>These settings define the power saving modes on AC and on battery. The allowed values are 0 (to disable power saving mode) and 1 (to enable power saving mode).   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/wireless-ipw-power.conf</i></h3>
<p>The wireless-ipw-power module allows you to alter the power management settings for Intel PRO/Wireless 3945, 2100 and 2200 wireless network adapters. This module is intended for use with the ipw3945, ipw2100, ipw2200 drivers, not with the iwlwifi drivers.</p>

<dl> 
<dt><b>CONTROL_IPW_POWER</b></dt> 
<dd>If this option is enabled, laptop mode tools will set the wireless power management settings based on the power state.  </dd> 
<dt><b>IPW3945_AC_POWER</b></dt> 
 
<dt><b>IPW3945_BATT_POWER</b></dt> 
<dd>These settings define the power management levels for the ipw3945 driver. The defaults are 6 for AC, and 7 for battery mode. The allowed values are 1 (highest power) to 5 (lowest power), 6 (AC mode, full power) and 7 (battery mode, lowest power).  </dd> 
<dt><b>IPW2100_AC_POWER</b></dt> 
 
<dt><b>IPW2100_BATT_POWER</b></dt> 
<dd>These settings define the power management levels for the ipw2100 driver. The defaults are 0 for AC mode and 5 for battery mode.     </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/wireless-iwl-power.conf</i></h3>
<p>The wireless-iwl-power module allows you to alter the power management settings for Intel PRO/Wireless 3945 and Intel WiFi Link 4965 wireless network adapters. This module is intended for use with the iwlwifi drivers, not with the old ipw drivers.</p>

<dl> 
<dt><b>CONTROL_IWL_POWER</b></dt> 
<dd>If this option is enabled, laptop mode tools will set the wireless power management settings based on the power state.  </dd> 
<dt><b>IWL_AC_POWER</b></dt> 
 
<dt><b>IWL_BATT_POWER</b></dt> 
<dd>These settings define the power management levels on AC and on battery. The defaults are 0 for AC, and 3 for battery mode. The allowed values are 0 (highest power) to 5 (lowest power), 6 (AC mode, full power) and 7 (battery mode, lowest power).   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/exec-commands.conf</i></h3>
<p>There can be many odd machines and many power savings settings, that laptop-mode-tools currently does not cover. If you run into a similar power saving problem, where you do not have a laptop-mode-tools module for it, you can use the exec-commands module to trigger the command during power state changes. Please do contribute back the power saving item as a module to the upstream developers.</p>

<dl> 
<dt><b>CONTROL_EXEC_COMMANDS</b></dt> 
<dd>Set this to 0 to disable execution of custom commands during power state changes. Default is auto.  </dd> 
<dt><b>BATT_EXEC_COMMAND_0=</b></dt> 
 
<dt><b>BATT_EXEC_COMMAND_1=</b></dt> 
 
<dt><b>LM_AC_EXEC_COMMAND_0=</b></dt> 
 
<dt><b>LM_AC_EXEC_COMMAND_1=</b></dt> 
 
<dt><b>NOLM_AC_EXEC_COMMAND_0=</b></dt> 
 
<dt><b>NOLM_AC_EXEC_COMMAND_1=</b></dt> 
<dd>Here you can specify your custom command that will need to be executed. The numbers can grow up to 9. The command needs to be specified in double quotes   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/eee-superhe.conf</i></h3>
<p>The eee-superhe module allows you to control the CPU frequency scalling on the EEE PC. It requires the eeepc_laptop kernel module to be loaded.</p>

<dl> 
<dt><b>CONTROL_SUPERHE</b></dt> 
<dd>It this option is enabled, laptop mode tools will automatically control the FSB speed on the EEE PC.  </dd> 
<dt><b>BATT_SUPERHE</b></dt> 
 
<dt><b>LM_AC_SUPERHE</b></dt> 
 
<dt><b>NOLM_AC_SUPERHE</b></dt> 
<dd>These settings define the power management levels on AC and on battery. The defaults are 0 for LM_AC and NOLM_AC, and 2 for battery mode.   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/hal-polling.conf</i></h3>
<p>The hal-polling module allows you to control the polling of CD/DVD drives by HAL. The polling is needed for some drives to detect inserted CDs, but it uses a considerable amount of power. Enable this module to disable the polling, but only if our drive doesn't need it, or if you are willing to mount CDs manually in exchange for the power saving.</p>

<dl> 
<dt><b>CONTROL_HAL_POLLING</b></dt> 
<dd>If this option is enabled, laptop mode tools will control the HAL polling behaviour.  </dd> 
<dt><b>BATT_DISABLE_HAL_POLLING</b></dt> 
 
<dt><b>AC_DISABLE_HAL_POLLING</b></dt> 
<dd>These settings define the polling behaviour on AC and on battery. To disable polling, set the options to 1, to enable, set them to 0.  </dd> 
<dt><b>HAL_POLLING_DEVICES</b></dt> 
<dd>This setting defines for which devices the polling behaviour will be altered. It should contain a space separated list of devices.   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/bluetooth.conf</i></h3>
<p>The bluetooth module allows you to enable/disable bluetooth depending on the power state.</p>

<dl> 
<dt><b>CONTROL_BLUETOOTH</b></dt> 
<dd>If this option is enabled, laptop mode tools will enable/disable bluetooth when the power state changes.  </dd> 
<dt><b>BATT_ENABLE_BLUETOOTH</b></dt> 
 
<dt><b>AC_ENABLE_BLUETOOTH</b></dt> 
<dd>These settings define whether bluetooth is enabled on AC and on battery. To disable bluetooth, set the options to 0, to enable, set them to 1.  </dd> 
<dt><b>BLUETOOTH_INTERFACES</b></dt> 
<dd>This setting defines the interfaces the bluetooth module will control. It should contain a space separated list of interfaces. (Note that you probably have only one bluetooth interface, and it will probably be named &quot;hci0&quot;.)   </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/intel-sata-powermgmt.conf</i></h3>
<p>The intel-sata-powermgmt module allows you to enable the power saving mode for Intel AHCI compliant SATA controllers. This power saving mode is also known as Aggressive Link Power Management (ALPM).</p>

<dl> 
<dt><b>CONTROL_INTEL_SATA_POWER</b></dt> 
<dd>If this option is enabled, laptop mode tools will automatically enable the Intel SATA controller power saving settings. The power saving settings are always enabled, not only on battery power.  </dd> 
<dt><b>BATT_ACTIVATE_SATA_POWER=1</b></dt> 
 
<dt><b>LM_AC_ACTIVATE_SATA_POWER=0</b></dt> 
 
<dt><b>NOLM_AC_ACTIVATE_SATA_POWER=0</b></dt> 
<dd>These settings control the behavior of the SATA devices under AC and battery power states    </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/sched-mc-power-savings.conf</i></h3>
<p>The sched-mc-power-savings module allows you to tune the Linux kernel process scheduler to optimize for power usage on multi-core and multi-processor computers.</p>

<dl> 
<dt><b>CONTROL_SCHED_MC_POWER_SAVINGS</b></dt> 
<dd>If this option is enabled, laptop mode tools will automatically configure the kernel process scheduler to optimize for power usage on multi-core and multi-processor computers. The optimizations will only be enabled in battery mode.    </dd>
</dl> <h3><i>/etc/laptop-mode/conf.d/video-out.conf</i></h3>
<p>The video-out module allows you to selectively disable video outputs depending on the power status. This works only for video hardware that supports xrandr.</p>

<dl> 
<dt><b>CONTROL_VIDEO_OUTPUTS</b></dt> 
<dd>If this option is enabled, laptop mode tools will automatically disable the configured video outputs.  </dd> 
<dt><b>BATT_DISABLE_VIDEO_OUTPUTS</b></dt> 
 
<dt><b>LM_AC_DISABLE_VIDEO_OUTPUTS</b></dt> 
 
<dt><b>NOLM_AC_DISABLE_VIDEO_OUTPUTS</b></dt> 
<dd>These settings define which video outputs are to be disabled in which power state. The format is a space-separated list of outputs. The allowed names of the outputs depend on what the video hardware supports, they can be found by running the &quot;xrandr&quot; command.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>laptop_mode(8).</p>
<p>lm-profiler(8).</p>
<p><a href="/docs/linux/man/8-hdparm/">hdparm</a>(8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Bart Samwel (bart@samwel.tk). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
