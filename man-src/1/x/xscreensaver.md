---

title: "xscreensaver(1)"
name: "xscreensaver"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xscreensaver/"
description: "xscreensaver – extensible screen saver and screen locking framework"
---

<p>xscreensaver – extensible screen saver and screen locking framework</p> <h2>SYNOPSIS</h2>
<pre><code>xscreensaver [--display host:display.screen] [--verbose] [--version] [--no-splash] [--log filename]</code></pre><h2>DESCRIPTION</h2>
<p>XScreenSaver waits until the user is idle, and then runs graphics demos chosen at random. It can also lock your screen, and provides configuration and control of display power management.</p>
<p>XScreenSaver is also available on macOS, iOS and Android.</p> <h2>GETTING STARTED</h2>
<p>XScreenSaver is a daemon that runs in the background. You configure it with the <b>xscreensaver-settings</b>(1) program.</p>
<pre>	xscreensaver &amp;
	xscreensaver-settings

</pre> <h2>HOW IT WORKS</h2>
<p>When it is time to activate the screensaver, a full-screen black window is created that covers each monitor. A sub-process is launched for each one running a graphics demo, pointed at the appropriate window. Because of this, any program which can draw on a provided window can be used as a screensaver. The various graphics demos are, in fact, just standalone programs that do that.</p>
<p>When the user becomes active again, the screensaver windows are unmapped, and the running subprocesses are killed.</p>
<p>The display modes are run at a low process priority, and spend most of their time sleeping/idle by default, so they should not consume significant system resources.</p> <h2>COMMAND-LINE OPTIONS</h2>
<dl> 
<dt><b>--display<i> </i><i>host:display.screen</i><i></i></b></dt> 
<dd>The X display to use. For displays with multiple screens, XScreenSaver will manage all screens on the display simultaneously.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print diagnostics to stderr.</dd> 
<dt><b>--version<i></i></b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>--log<i> </i><i>filename</i><i></i></b></dt> 
<dd>Append all diagnostic output to the given file. This also implies <i>--verbose</i>. Use this when reporting bugs.</dd> 
<dt><b>--no-splash</b></dt> 
<dd>Don't display the splash screen at startup.</dd>
</dl> <h2>POWER MANAGEMENT</h2>
<p>The <b>xscreensaver-settings</b>(1) program is where you configure if and when your monitor should power off. It saves the settings in your <i>~/.xscreensaver</i> file. Do not use <b><a href="/docs/linux/man/1-xset/">xset</a></b>(1) to manually change the power management settings, that won't work.</p>
<p>When the monitor is powered down, the display hacks will stop running (though it may take a minute or two for XScreenSaver to notice).</p> <h2>LAPTOP LIDS</h2>
<p>If your system uses <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or <b>elogind</b>(8), then closing the lid of your laptop will cause the screen to lock immediately.</p>
<p>If not, then the screen might not lock until a few seconds <i>after</i> you re-open the lid. Which is less than ideal. So if you do not have <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), you might want to get in the habit of manually locking your screen <i>before</i> closing the lid (<i>xscreensaver-command --lock</i>).</p> <h2>PLAYING VIDEOS</h2>
<p>Likewise, if you have <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or <b>elogind</b>(8), then all of the popular video players and web browsers will prevent XScreenSaver from blanking the screen while video is playing.</p>
<p>Both of these features require that <b>xscreensaver-systemd</b>(6) be able connect to D-Bus.</p> <h2>INSTALLATION</h2>
<p>Each desktop environment has its own system for launching long-running daemons like XScreenSaver, and since many of them come bundled with their own (buggy, insecure, inferior) screen-locking frameworks, it is also necessary to disable those other frameworks before XScreenSaver can work.</p> <h3>INSTALLING XSCREENSAVER ON GNOME OR UNITY</h3>
<p>For many years, GNOME included XScreenSaver as-is, and everything just worked. Not any more!</p> <dl> 
<dt><b>1: Fully uninstall the other screen saver packages:</b></dt> 
<dd> <pre>	sudo apt remove gnome-screensaver
	sudo apt remove mate-screensaver
	sudo apt remove cinnamon-screensaver
	sudo apt remove light-locker
or
	sudo rpm -e gnome-screensaver
	sudo rpm -e mate-screensaver
	sudo rpm -e cinnamon-screensaver
	sudo rpm -e light-locker

    </pre> Be careful that it doesn't try to uninstall all of GNOME.</dd> 
<dt><b>2: Turn off GNOME's built-in blanking.</b></dt> 
<dd>Set all of the following settings to &quot;<i>Never</i>&quot; or &quot;<i>Off</i>&quot;, as these are all controlled by <b>xscreensaver-settings</b>(1) now: <p>&quot;<i>Settings / Privacy / Screen Lock / Blank Screen Delay</i>&quot; <br/> &quot;<i>Settings / Privacy / Screen Lock / Automatic Screen Lock</i>&quot; <br/> &quot;<i>Settings / Power / Blank Screen</i>&quot; <br/> &quot;<i>Settings / Power / Automatic Suspend</i>&quot;</p> </dd> 
<dt><b>3: Launch XScreenSaver at login.</b></dt> 
<dd>Launch &quot;<i>Tweaks</i>&quot;, select &quot;<i>Startup Applications</i>&quot;, click the plus sign, and select &quot;<i>XScreenSaver</i>&quot; (not &quot;<i>XScreenSaver Settings</i>&quot;) from the (very long) menu. <p>Or, see the &quot;<i>LAUNCHING XSCREENSAVER FROM SYSTEMD</i>&quot; section below. That works too.</p> </dd> 
<dt><b>4: Make GNOME's &quot;Lock&quot; icon use XScreenSaver.</b></dt> 
<dd>This used to work, but no longer does with GNOME 3.38. If you figure it out, let me know! This still works for Cinnamon 4.8 and MATE 1.24: <pre>	sudo ln -sf /usr/bin/xscreensaver-command \
	       /usr/bin/gnome-screensaver-command
	sudo ln -sf /usr/bin/xscreensaver-command \
	    /usr/bin/cinnamon-screensaver-command
	sudo ln -sf /usr/bin/xscreensaver-command \
	        /usr/bin/mate-screensaver-command
	sudo ln -sf /usr/bin/xscreensaver-command \
	       /usr/bin/xfce4-screensaver-command
	sudo ln -sf /usr/bin/xscreensaver-command \
	            /usr/bin/light-locker-command

    </pre> This change will get blown away when you upgrade.</dd>
</dl> <h3>INSTALLING XSCREENSAVER ON KDE</h3>
<p>Like GNOME, KDE also decided to re-invent the wheel. To replace the KDE screen saver with XScreenSaver, do the following:</p> <dl> 
<dt><b>1: Turn off KDE's built-in blanking.</b></dt> 
<dd>In <i>System Settings</i>, un-check the following items, as these are controlled by <b>xscreensaver-settings</b>(1) now: <p>&quot;<i>Workspace Behavior / Screen Locking / Lock automatically</i>&quot; <br/> &quot;<i>Workspace Behavior / Screen Locking / After waking from sleep</i>&quot; <br/> &quot;<i>Workspace Behavior / Screen Locking / Keyboard shortcut</i>&quot; <br/> &quot;<i>Hardware / Power Management / Screen Energy Saving</i>&quot; <br/> &quot;<i>Hardware / Power Management / Suspend session</i>&quot; <br/> &quot;<i>Hardware / Power Management / Laptop lid closed&quot; = Do Nothing</i></p> <p>If there are multiple tabs, you may need to change these settings on all three of them: &quot;On AC power&quot;, &quot;Battery&quot; and &quot;Low Battery&quot;.</p> </dd> 
<dt><b>2: Launch XScreenSaver at login.</b></dt> 
<dd>Copy the file <i>/usr/share/applications/xscreensaver.desktop</i> into the directory <i>~/.config/autostart/</i></dd> 
<dt><b>3: Make KDE's &quot;Lock&quot; icon use XScreenSaver.</b></dt> 
<dd>Find the &quot;<i>kscreenlocker_greet</i>&quot; program. It might be in &quot;<i>/usr/lib/*/libexec/</i>&quot;, or it might be somewhere else. Delete that file and replace it with a file containing these two lines. Make it executable (chmod a+x). <pre>	#!/bin/sh
	xscreensaver-command --lock &amp;

    </pre> This change will get blown away when you upgrade.</dd> 
<dt><b>4: Turn off KDE's built-in locking on suspend, even harder.</b></dt> 
<dd>Even after disabling KDE's screen locking, above, it is <i>possible</i> that KDE will still use its built-in locker when you close your laptop's lid. If that is happening, double-check the settings above, but if those are correct, try the following. First, ensure you are running KDE 5.21 or newer. Next, enable <i>&quot;systemd user sessions&quot;</i> for KDE so that you can edit the parameters for <i>ksmserver:</i> <pre>	kwriteconfig5 --file startkderc --group General \
	  --key systemdBoot true

    </pre> Log out and back in. <p>Next, edit the <i>plasma-ksmserver</i> service to change how <i>ksmserver</i> is launched:</p> <pre>	systemctl edit --user plasma-ksmserver.service

    </pre> Replace the contents of the file that lets you edit with this: <pre>	[Service]
	ExecStart=
	ExecStart=/usr/bin/ksmserver --no-lockscreen

    </pre> Then log out and back in <i>again</i>.</dd>
</dl> <h3>LAUNCHING XSCREENSAVER FROM LXDE</h3>
<p>Add the line <i>@xscreensaver</i> to <i>/etc/xdg/lxsession/LXDE/autostart</i> or <i>/etc/xdg/lxsession/LXDE-pi/autostart</i>.</p> <h3>LAUNCHING XSCREENSAVER FROM SYSTEMD</h3>
<p>If you are not using GNOME, KDE or LXDE, the way to launch XScreenSaver at login is probably <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1).</p>
<p>Copy the file <i>/usr/share/xscreensaver/xscreensaver.service</i> into the directory <i>~/.config/systemd/user/</i>. Create that directory first if it doesn't exist. Then enable it with:</p>
<pre>	systemctl --user enable xscreensaver

</pre> <h3>LAUNCHING XSCREENAVER FROM UPSTART</h3>
<p>If you are not using GNOME, KDE or LXDE, and your system uses <b>upstart</b>(7) instead of <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), launch the <i>&quot;Startup Applications&quot;</i> applet, click <i>&quot;Add&quot;</i>, and enter these lines:</p>
<pre>	Name: XScreenSaver
	Command: xscreensaver
	Comment: XScreenSaver

</pre> <h3>LAPTOP LIDS WITHOUT SYSTEMD</h3>
<p>BSD systems or other systems without <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or <b>elogind</b>(8) might have luck by adding &quot;<i>xscreensaver-command --suspend</i>&quot; to some appropriate spot in <i>/etc/acpi/events/anything</i> or in <i>/etc/acpi/handler.sh</i>, if those files exist.</p> <h3>LAUNCHING XSCREENSAVER FROM GDM</h3>
<p>You can run <i>xscreensaver</i> from your <b>gdm</b>(1) session, so that the screensaver will run even when nobody is logged in on the console. To do this, run <b>gdmconfig</b>(1).</p>
<p>On the <i>General</i> page set the <i>Local Greeter</i> to <i>Standard Greeter</i>.</p>
<p>On the <i>Background</i> page, type the command <i>&quot;xscreensaver --no-splash&quot;</i> into the <i>Background Program</i> field. That will cause gdm to run XScreenSaver while nobody is logged in, and kill it as soon as someone does log in. (The user will then be responsible for starting XScreenSaver on their own, if they want.)</p>
<p>If that doesn't work, you can edit the config file directly. Edit <i>/etc/X11/gdm/gdm.conf</i> to include:</p>
<pre>	Greeter=/usr/bin/gdmlogin
	BackgroundProgram=xscreensaver --no-splash
	RunBackgroundProgramAlways=true

</pre><p>In this situation, the <i>xscreensaver</i> process will be running as user <i>gdm</i>. You can configure the settings for this nobody-logged-in state (timeouts, DPMS, etc.) by editing the <i>~gdm/.xscreensaver</i> file.</p><p>If you get &quot;connection refused&quot; errors when running <i>xscreensaver</i> from <i>gdm</i>, then this probably means that you are having <b><a href="/docs/linux/man/1-xauth/">xauth</a></b>(1) problems. For information on the X server's access control mechanisms, see the man pages for <b>X</b>(1), <b>Xsecurity</b>(1), <b><a href="/docs/linux/man/1-xauth/">xauth</a></b>(1), and <b><a href="/docs/linux/man/1-xhost/">xhost</a></b>(1).</p>
<p>There might be a way to accomplish this with other display managers. It's a mystery!</p> <h2>THE WAYLAND PROBLEM</h2>
<p>Wayland is a completely different window system that is intended to replace X11. After 14+ years of trying, some Linux distros have finally begun enabling it by default. Most deployments of it also include XWayland, which is a compatibility layer that allows <i>some</i> X11 programs to continue to work within a Wayland environment.</p>
<p>Unfortunately, XScreenSaver is not one of those programs.</p>
<p>If your system is running XWayland, XScreenSaver will malfunction in two ways:</p> <dl> 
<dt><b>1:</b> It will be unable to detect user activity in non-X11 programs.</dt> 
<dd> <p>This means that while a native Wayland program is selected, XScreenSaver will think that you are idle, and may blank the screen prematurely.</p> </dd> 
<dt><b>2:</b> It will be unable to lock the screen.</dt> 
<dd> <p>This is because X11 grabs don't work properly under XWayland, so there is no way for XScreenSaver to prevent the user from switching away from the screen locker to another application.</p> </dd>
</dl> <p>In short, for XScreenSaver to work properly, you will need to switch off Wayland and use the X Window System like in the &quot;good old days&quot;.</p> <h3>TO DISABLE WAYLAND UNDER GNOME</h3>
<p>The login screen should have a gear-icon menu that lets you change the session type from &quot;GNOME&quot; (the Wayland session) to &quot;GNOME on Xorg&quot; (the X11 session).</p>
<p>Alternately, edit <i>/etc/gdm/custom.conf</i> and make sure it includes this line:</p>
<pre>	WaylandEnable=false</pre> <h3>TO DISABLE WAYLAND UNDER KDE</h3>
<p>The login screen should have a menu that lets you change the session type to &quot;Plasma (X11)&quot;.</p>
<p>Alternately, edit <i>/etc/sddm.conf</i> and change the <i>SessionDir</i> line under the <i>[Wayland]</i> section to say:</p>
<pre>	SessionDir=/dev/null</pre> <h2>SECURITY CONCERNS</h2>
<p>XScreenSaver has a decades-long track record of securely locking your screen. However, there are many things that can go wrong. X11 is a very old system, and has a number of design flaws that make it susceptible to foot-shooting.</p> <h3>MAGIC BACKDOOR KEYSTROKES</h3>
<p>The Xorg and XFree86 X servers, as well as the Linux kernel, both trap certain magic keystrokes before X11 client programs ever see them. If you care about keeping your screen locked, this is a big problem.</p>
<dl> 
<dt><b>Ctrl+Alt+Backspace</b></dt> 
<dd>This keystroke kills the X server, and on some systems, leaves you at a text console. If the user launched X11 manually, that text console will still be logged in. To disable this keystroke globally and permanently, you need to set the <b>DontZap</b> flag in your <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a></b>(5) or <b>XF86Config</b>(5) file.</dd> 
<dt><b>Ctrl-Alt-F1, Ctrl-Alt-F2, etc.</b></dt> 
<dd>These keystrokes will switch to a different virtual console, while leaving the console that X11 is running on locked. If you left a shell logged in on another virtual console, it is unprotected. So don't leave yourself logged in on other consoles. You can disable VT switching globally and permanently by setting <b>DontVTSwitch</b> in your <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a></b>(5), but that might make your system harder to use, since VT switching is an actual useful feature. <p>There is no way to disable VT switching only when the screen is locked. It's all or nothing.</p> </dd> 
<dt><b>Ctrl-Alt-KP_Multiply</b></dt> 
<dd>This keystroke kills any X11 app that holds a lock, so typing this will kill XScreenSaver and unlock the screen. You can disable it by turning off <b>AllowClosedownGrabs</b> in <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a></b>(5).</dd> 
<dt><b>Alt-SysRq-F</b></dt> 
<dd>This is the Linux kernel &quot;OOM-killer&quot; keystroke. It shoots down random long-running programs of its choosing, and so might target and kill XScreenSaver. You can disable this keystroke globally with: <pre>	echo 176 &gt; /proc/sys/kernel/sysrq

    </pre> There's little that I can do to make the screen locker be secure so long as the kernel and X11 developers are <i>actively</i> working against security like this. The strength of the lock on your front door doesn't matter much so long as someone else in the house insists on leaving a key under the welcome mat.</dd>
</dl> <h3>THE OOM-KILLER</h3>
<p>Even if you have disabled the <b>Alt-SysRq-F</b> OOM-killer keystroke, the OOM-killer might still decide to assassinate XScreenSaver at random, which will unlock your screen. If the <b>xscreensaver-auth</b>(6) program is installed setuid, it attempts to tell the OOM-killer to leave the XScreenSaver daemon alone, but that may or may not work.</p>
<p>You would think that the OOM-killer would pick the process using the most memory, but most of the time it seems to pick the process that would be most comically inconvenient, such as your screen locker, or <b><a href="/docs/linux/man/8-crond/">crond</a></b>(8). You can disable the OOM-killer entirely with:</p>
<pre>	echo 2 &gt; /proc/sys/vm/overcommit_memory
	echo vm.overcommit_memory = 2 &gt;&gt; /etc/sysctl.conf

</pre><p>In addition to the kernel's OOM-killer, <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) has its own. The included <i>xscreensaver.service</i> file attempts to evade it, but you may want to just turn it off anyway:</p><pre>	sudo systemctl disable --now systemd-oomd
	sudo systemctl mask systemd-oomd

</pre> <h3>X SERVER ACCESS IS GAME OVER</h3>
<p>X11's security model is all-or-nothing. If a program can connect to your X server at all, either locally or over the network, it can log all of your keystrokes, simulate keystrokes, launch arbitrary programs, and change the settings of other programs. Assume that anything that can connect to your X server can execute arbitrary code as the logged-in user. See <b>Xsecurity</b>(1) and <b><a href="/docs/linux/man/1-xauth/">xauth</a></b>(1).</p> <h3>PAM PASSWORDS</h3>
<p>If your system uses PAM (Pluggable Authentication Modules), then PAM must be configured for XScreenSaver. If it is not, then you <i>might</i> be in a situation where you can't unlock. Probably the file you need is <i>/etc/pam.d/xscreensaver</i>.</p> <h3>DON'T LOG IN AS ROOT</h3>
<p>Never log in as root. Log in as a normal user and use <b><a href="/docs/linux/man/1-sudo/">sudo</a></b>(1) as necessary. If you are logged in as root, XScreenSaver will not lock your screen or run display modes, for numerous good and proper reasons.</p> <h2>MULTI-USER OR SITE-WIDE CONFIGURATION</h2>
<p>For a single user, the proper way to configure XScreenSaver is to simply run the <b>xscreensaver-settings</b>(1) program, and change the settings through the GUI. Changes are written to the <i>~/.xscreensaver</i> file.</p>
<p>If you want to set the system-wide defaults, then make your edits to <i>/etc/X11/app-defaults/XScreenSaver</i> instead. The two files have similar (but not identical) syntax.</p>
<p>You can also make changes via the X Resource Database and <b><a href="/docs/linux/man/1-xrdb/">xrdb</a></b>(1), but that can be very confusing and is not really recommended.</p>
<p>Options in <i>~/.xscreensaver</i> override any settings in the resource database or app-defaults file.</p>
<p>If you change a setting in the <i>.xscreensaver</i> file while XScreenSaver is already running, it will notice this, and reload the file as needed. But if you change a setting in the X Resource Database, you will need to restart XScreenSaver for those changes to take effect:</p>
<pre>	xrdb &lt; ~/.Xdefaults
	xscreensaver-command --restart

</pre> <h2>X RESOURCES</h2>
<p>These are the X resources use by XScreenSaver program. You probably won't need to change these manually: that's what the <b>xscreensaver-settings</b>(1) program is for.</p>
<dl> 
<dt><b>timeout<i> (class </i><b>Time</b><i>)</i></b></dt> 
<dd>The screensaver will activate (blank the screen) after the keyboard and mouse have been idle for this many minutes. Default 10 minutes.</dd> 
<dt><b>cycle<i> (class </i><b>Time</b><i>)</i></b></dt> 
<dd>After the screensaver has been running for this many minutes, the currently running graphics-hack sub-process will be killed (with <b>SIGTERM</b>), and a new one started. If this is 0, then the graphics hack will never be changed: only one demo will run until the screensaver is deactivated by user activity. Default 10 minutes. <p>If there are multiple screens, the savers are staggered slightly so that while they all change every <i>cycle</i> minutes, they don't all change at the same time.</p> </dd> 
<dt><b>lock<i> (class </i><b>Boolean</b><i>)</i></b></dt> 
<dd>Enable locking: before the screensaver will turn off, it will require you to type the password of the logged-in user.</dd> 
<dt><b>lockTimeout<i> (class </i><b>Time</b><i>)</i></b></dt> 
<dd>If locking is enabled, this controls the length of the &quot;grace period&quot; between when the screensaver activates, and when the screen becomes locked. For example, if this is 5, and <i>timeout</i> is 10, then after 10 minutes, the screen would blank. If there was user activity at 12 minutes, no password would be required to un-blank the screen. But, if there was user activity at 15 minutes or later (that is, <i>lockTimeout</i> minutes after activation) then a password would be required. The default is 0, meaning that if locking is enabled, then a password will be required as soon as the screen blanks.</dd> 
<dt><b>passwdTimeout<i> (class </i><b>Time</b><i>)</i></b></dt> 
<dd>If the screen is locked, then this is how many seconds the password dialog box should be left on the screen before giving up (default 30 seconds). A few seconds are added each time you type a character.</dd> 
<dt><b>dpmsEnabled<i> (class </i><b>Boolean</b><i>)</i></b></dt> 
<dd>Whether power management is enabled.</dd> 
<dt><b>dpmsStandby<i> (class </i><b>Time</b><i>)</i></b></dt> 
<dd>If power management is enabled, how long until the monitor goes solid black.</dd> 
<dt><b>dpmsSuspend<i> (class </i><b>Time</b><i>)</i></b></dt> 
<dd>If power management is enabled, how long until the monitor goes into power-saving mode.</dd> 
<dt><b>dpmsOff<i> (class </i><b>Time</b><i>)</i></b></dt> 
<dd>If power management is enabled, how long until the monitor powers down completely. Note that these settings will have no effect unless both the X server and the display hardware support power management; not all do. See the <i>Power Management</i> section, below, for more information.</dd> 
<dt><b>dpmsQuickOff<i> (class </i><b>Boolean</b><i>)</i></b></dt> 
<dd>If <i>mode</i> is <i>blank</i> and this is true, then the screen will be powered down immediately upon blanking, regardless of other power-management settings.</dd> 
<dt><b>verbose<i> (class </i><b>Boolean</b><i>)</i></b></dt> 
<dd>Whether to print diagnostics. Default false.</dd> 
<dt><b>splash<i> (class </i><b>Boolean</b><i>)</i></b></dt> 
<dd>Whether to display a splash screen at startup. Default true.</dd> 
<dt><b>splashDuration<i> (class </i><b>Time</b><i>)</i></b></dt> 
<dd>How long the splash screen should remain visible; default 5 seconds.</dd> 
<dt><b>helpURL<i> (class </i><b>URL</b><i>)</i></b></dt> 
<dd>The splash screen has a <i>Help</i> button on it. When you press it, it will display the web page indicated here in your web browser.</dd> 
<dt><b>loadURL<i> (class </i><b>LoadURL</b><i>)</i></b></dt> 
<dd>This is the shell command used to load a URL into your web browser.</dd> 
<dt><b>demoCommand<i> (class </i><b>DemoCommand</b><i>)</i></b></dt> 
<dd>This is the shell command run when the <i>Demo</i> button on the splash window is pressed. It defaults to <b>xscreensaver-settings</b>(1).</dd> 
<dt><b>newLoginCommand<i> (class </i><b>NewLoginCommand</b><i>)</i></b></dt> 
<dd>If set, this is the shell command that is run when the &quot;New Login&quot; button is pressed on the unlock dialog box, in order to create a new desktop session without logging out the user who has locked the screen. Typically this will be some variant of <b><a href="/docs/linux/man/1-gdmflexiserver/">gdmflexiserver</a></b>(1), <b>kdmctl</b>(1), <b>lxdm</b>(1) or <b><a href="/docs/linux/man/1-dm-tool/">dm-tool</a></b>(1).</dd> 
<dt><b>nice<i> (class </i><b>Nice</b><i>)</i></b></dt> 
<dd>The sub-processes launched by XScreenSaver will be &quot;niced&quot; to this level, so that they are given lower priority than other processes on the system, and don't increase the load unnecessarily. The default is 10. (Higher numbers mean lower priority; see <b><a href="/docs/linux/man/1-nice/">nice</a></b>(1) for details.)</dd> 
<dt><b>fade<i> (class </i><b>Boolean</b><i>)</i></b></dt> 
<dd>If this is true, then when the screensaver activates, the desktop will fade to black instead of simply winking out. Default: true.</dd> 
<dt><b>unfade<i> (class </i><b>Boolean</b><i>)</i></b></dt> 
<dd>If this is true, then when the screensaver deactivates, desktop will fade back ininstead of appearing immediately. This is only done if <i>fade</i> is true as well. Default: true.</dd> 
<dt><b>fadeSeconds<i> (class </i><b>Time</b><i>)</i></b></dt> 
<dd>If <i>fade</i> is true, this is how long the fade will be in seconds. Default 3 seconds.</dd> 
<dt><b>ignoreUninstalledPrograms<i> (class </i><b>Boolean</b><i>)</i></b></dt> 
<dd>There may be programs in the list that are not installed on the system, yet are marked as &quot;enabled&quot;. If this preference is true, then such programs will simply be ignored. If false, then a warning will be printed if an attempt is made to run the nonexistent program. Also, the <b>xscreensaver-settings</b>(1) program will suppress the non-existent programs from the list if this is true. Default: false.</dd> 
<dt><b>authWarningSlack<i> (class </i><b>Integer</b><i>)</i></b></dt> 
<dd>After you successfully unlock the screen, a dialog may pop up informing you of previous failed login attempts. If all of those login attemps were within this amount of time, they are ignored. The assumption is that incorrect passwords entered within a few seconds of a correct one are user error, rather than hostile action. Default 20 seconds.</dd> 
<dt><b>mode<i> (class </i><b>Mode</b><i>)</i></b></dt> 
<dd>Controls the screen-saving behavior. Valid values are:</dd>
</dl> <dl> 
<dt><b>random</b></dt> 
<dd>When blanking the screen, select a random display mode from among those that are enabled and applicable. This is the default.</dd> 
<dt><b>random-same</b></dt> 
<dd>Like <i>random</i>, but if there are multiple screens, each screen will run the <i>same</i> random display mode, instead of each screen running a different one.</dd> 
<dt><b>one</b></dt> 
<dd>When blanking the screen, only ever use one particular display mode (the one indicated by the <i>selected</i> setting).</dd> 
<dt><b>blank</b></dt> 
<dd>When blanking the screen, just go black: don't run any graphics hacks.</dd> 
<dt><b>off</b></dt> 
<dd>Don't ever blank the screen, and don't ever allow the monitor to power down.</dd>
</dl> <dl> 
<dt><b>selected<i> (class </i><b>Integer</b><i>)</i></b></dt> 
<dd>When <i>mode</i> is set to <i>one</i>, this is the one, indicated by its index in the <i>programs</i> list. You're crazy if you count them and set this number by hand: let <b>xscreensaver-settings</b>(1) do it for you!</dd> 
<dt><b>programs<i> (class </i><b>Programs</b><i>)</i></b></dt> 
<dd>The graphics hacks which XScreenSaver runs when the user is idle. The value of this resource is a multi-line string, one <i>sh</i>-syntax command per line. Each line must contain exactly one command: no semicolons, no ampersands. <p>When the screensaver starts up, one of these is selected (according to the <b>mode</b> setting), and run. After the <i>cycle</i> period expires, it is killed, and another is selected and run.</p> <p>If a line begins with a dash (-) then that particular program is disabled: it won't be selected at random (though you can still select it explicitly using the <b>xscreensaver-settings</b>(1) program).</p> <p>If all programs are disabled, then the screen will just be made blank, as when <i>mode</i> is set to <i>blank</i>.</p> <p>To disable a program, you must mark it as disabled with a dash instead of removing it from the list. This is because the system-wide (app-defaults) and per-user (.xscreensaver) settings are merged together, and if a user just <i>deletes</i> an entry from their programs list, but that entry still exists in the system-wide list, then it will come back. However, if the user <i>disables</i> it, then their setting takes precedence.</p> <p>The default XScreenSaver hacks directory (typically <i>/usr/libexec/xscreensaver/</i>) is prepended to <b>$PATH</b> before searching for these programs.</p> <p>To use a program as a screensaver, it must be able to render onto the window provided to it in the <b>$XSCREENSAVER_WINDOW</b> environment variable. If it creates and maps its own window instead, it won't work. It must render onto the provided window.</p> <p><b>Visuals:</b></p> <p>Because XScreenSaver was created back when dinosaurs roamed the earth, it still contains support for some things you've probably never seen, such as 1-bit monochrome monitors, grayscale monitors, and monitors capable of displaying only 8-bit colormapped images.</p> <p>If there are some programs that you want to run only when using a color display, and others that you want to run only when using a monochrome display, you can specify that like this:</p> <pre>	mono:   mono-program  -root        \n\
	color:  color-program -root        \n\

    </pre> More generally, you can specify the kind of visual that should be used for the window on which the program will be drawing. For example, if one program works best if it has a colormap, but another works best if it has a 24-bit visual, both can be accommodated: <pre>	PseudoColor: cmap-program  -root   \n\
	TrueColor:   24bit-program -root   \n\

    </pre> In addition to the symbolic visual names described above (in the discussion of the <i>visualID</i> resource) one other visual name is supported in the <i>programs</i> list:</dd>
</dl> <dl> 
<dt><b>default-n</b></dt> 
<dd>This is like <b>default</b>, but also requests the use of the default colormap, instead of a private colormap.</dd>
</dl> <p>If you specify a particular visual for a program, and that visual does not exist on the screen, then that program will not be chosen to run. This means that on displays with multiple screens of different depths, you can arrange for appropriate hacks to be run on each. For example, if one screen is color and the other is monochrome, hacks that look good in mono can be run on one, and hacks that only look good in color will show up on the other. <br/>
</p>
<dl> 
<dt><b>visualID<b> (class </b><b>VisualID</b><b>)</b></b></dt> 
<dd>This is an historical artifact left over from when 8-bit displays were still common. You should probably ignore this. <p>Specify which X visual to use by default. (Note carefully that this resource is called <b>visualID</b>, not merely <b>visual</b>; if you set the <b>visual</b> resource instead, things will malfunction in obscure ways for obscure reasons.)</p> <p>Valid values for the <b>VisualID</b> resource are:</p> </dd>
</dl> <dl> 
<dt><b>default</b></dt> 
<dd>Use the screen's default visual (the visual of the root window). This is the default.</dd> 
<dt><b>best</b></dt> 
<dd>Use the visual which supports the most colors. Note, however, that the visual with the most colors might be a TrueColor visual, which does not support colormap animation. Some programs have more interesting behavior when run on PseudoColor visuals than on TrueColor.</dd> 
<dt><b>mono</b></dt> 
<dd>Use a monochrome visual, if there is one.</dd> 
<dt><b>gray</b></dt> 
<dd>Use a grayscale or staticgray visual, if there is one and it has more than one plane (that is, it's not monochrome).</dd> 
<dt><b>color</b></dt> 
<dd>Use the best of the color visuals, if there are any.</dd> 
<dt><b>GL</b></dt> 
<dd>Use the visual that is best for OpenGL programs. (OpenGL programs have somewhat different requirements than other X programs.)</dd> 
<dt><i>class</i></dt> 
<dd>where <i>class</i> is one of <b>StaticGray</b>, <b>StaticColor</b>, <b>TrueColor</b>, <b>GrayScale</b>, <b>PseudoColor</b>, or <b>DirectColor</b>. Selects the deepest visual of the given class.</dd> 
<dt><i>N</i></dt> 
<dd>where <i>number</i> (decimal or hex) is interpreted as a visual id number, as reported by the <b><a href="/docs/linux/man/1-xdpyinfo/">xdpyinfo</a></b>(1) program; in this way you can have finer control over exactly which visual gets used, for example, to select a shallower one than would otherwise have been chosen.</dd>
</dl> <p>Note that this option specifies only the <i>default</i> visual that will be used: the visual used may be overridden on a program-by-program basis. See the description of the <b>programs</b> resource, above.</p> <dl> 
<dt><b>installColormap<b> (class </b><b>Boolean</b><b>)</b></b></dt> 
<dd>This is an historical artifact left over from when 8-bit displays were still common. On PseudoColor (8-bit) displays, install a private colormap while the screensaver is active, so that the graphics hacks can get as many colors as possible. This is the default. (This only applies when the screen's default visual is being used, since non-default visuals get their own colormaps automatically.) This can also be overridden on a per-hack basis: see the discussion of the <b>default-n</b> name in the section about the <b>programs</b> resource. <p>This does nothing if you have a TrueColor (16-bit or deeper) display. (Which, in this century, you do.)</p> </dd> 
<dt><b>pointerHysteresis<b> (class </b><b>Integer</b><b>)</b></b></dt> 
<dd>If the mouse moves less than this-many pixels in a second, ignore it (do not consider that to be &quot;activity&quot;). This is so that the screen doesn't un-blank (or fail to blank) just because you bumped the desk. Default: 10 pixels. <p>A single pixel of motion will still cause the monitor to power back on, but not un-blank. This is because the X11 server itself unfortunately handles power-management-related activity detection rather than XScreenSaver.</p> </dd>
</dl> <h2>BUGS</h2>
<p>https://www.jwz.org/xscreensaver/bugs.html explains how to write the most useful bug reports. If you find a bug, please let me know!</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number, and to inform the sub-programs of the screen on which to draw.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>Passed to sub-programs to indicate the ID of the window on which they should draw.</dd> 
<dt><b>PATH</b></dt> 
<dd>to find the sub-programs to run, including the display modes.</dd> 
<dt><b>HOME</b></dt> 
<dd>for the directory in which to read the <i>.xscreensaver</i> file.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd>
</dl> <h2>UPGRADES</h2>
<p>The latest version of XScreenSaver, an online version of this manual, and a FAQ can always be found at https://www.jwz.org/xscreensaver/</p> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b>Xsecurity</b>(1), <b><a href="/docs/linux/man/1-xauth/">xauth</a></b>(1), <b><a href="/docs/linux/man/1-xdm/">xdm</a></b>(1), <b>gdm</b>(1), <b><a href="/docs/linux/man/1-xhost/">xhost</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>elogind</b>(8), <b>xscreensaver-settings</b>(1), <b><a href="/docs/linux/man/1-xscreensaver-command/">xscreensaver-command</a></b>(1), <b>xscreensaver-systemd</b>(6), <b>xscreensaver-gl-helper</b>(6), <b>xscreensaver-getimage</b>(6), <b>xscreensaver-text</b>(6).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1991-2022 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;</p>
<p>Please let me know if you find any bugs or make any improvements.</p>
<p>And a huge thank you to the hundreds of people who have contributed, in large ways and small, to the XScreenSaver collection over the past three decades!</p>
