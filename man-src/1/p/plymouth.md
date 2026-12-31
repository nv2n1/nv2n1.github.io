---

title: "plymouth(1)"
name: "plymouth"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plymouth/"
description: "plymouth – Send commands to plymouthd"
---

<p>plymouth – Send commands to plymouthd</p> <h2>SYNOPSIS</h2>
<p>plymouth [OPTION...]</p><p>plymouth COMMAND [OPTION...]</p><h2>DESCRIPTION</h2>
<p>The <b>plymouth</b> sends commands to a running <b>plymouthd</b>. This is used during the boot process to control the display of the graphical boot splash.</p> <h2>OPTIONS</h2>
<p>The following options are understood. These options are supported for compatibility with the old <b>rhgb-client</b> interface, and have been replaced by the commands that are described in the next section.</p>
<p><b>--help</b></p>
<p>Show summary of options.</p>
<p><b>--debug</b></p>
<p>Enable verbose debug logging.</p>
<p><b>--get-splash-plugin-path</b></p>
<p>Get directory where splash plugins are installed.</p>
<p><b>--newroot=</b><b>[STRING]</b></p>
<p>Tell plymouthd that the new root filesystem is mounted.</p>
<p><b>--quit</b></p>
<p>Tell plymouthd to quit.</p>
<p><b>--ping</b></p>
<p>Check if plymouthd is running.</p>
<p><b>--has-active-vt</b></p>
<p>Check if plymouthd has an active vt.</p>
<p><b>--sysinit</b></p>
<p>Tell plymouthd root filesystem is mounted read-write.</p>
<p><b>--show-splash</b></p>
<p>Show the splash screen.</p>
<p><b>--hide-splash</b></p>
<p>Hide the splash screen.</p>
<p><b>--ask-for-password</b></p>
<p>Ask the user for a password.</p>
<p><b>--ignore-keystroke=</b><b>[STRING]</b></p>
<p>Remove sensitivity to a keystroke.</p>
<p><b>--update=</b><b>[STRING]</b></p>
<p>Tell plymouthd an update about boot progress.</p>
<p><b>--details</b></p>
<p>Tell plymouthd there were errors during boot.</p>
<p><b>--wait</b></p>
<p>Wait for plymouthd to quit.</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>change-mode </b><b>OPTION</b></p>
<p>Change the operation mode.</p><p><b>--boot-up</b></p>
<p>Start the system up</p>
<p><b>--shutdown</b></p>
<p>Shutting the system up</p>
<p><b>--updates</b></p>
<p>Applying updates</p> <p><b>system-update </b><b>OPTION</b></p>
<p>Tell plymouthd about boot progress.</p><p><b>--progress=INTEGER</b></p>
<p>The percentage progress of the updates</p> <p><b>update </b><b>OPTION</b></p>
<p>Tell plymouthd about boot status changes.</p><p><b>--status=STRING</b></p>
<p>Tell plymouthd the current boot status</p> <p><b>update-root-fs </b><b>OPTION</b></p>
<p>Tell plymouthd about root filesystem changes.</p><p><b>--new-root-dir=STRING</b></p>
<p>Root filesystem is about to change</p>
<p><b>--read-write</b></p>
<p>Root filesystem is no longer read-only</p> <p><b>show-splash</b></p>
<p>Tell plymouthd to show splash screen.</p>
<p><b>hide-splash</b></p>
<p>Tell plymouthd to hide splash screen.</p>
<p><b>ask-for-password </b><b>OPTION</b></p>
<p>Ask the user for a password.</p><p><b>--command=STRING</b></p>
<p>Command to send password to via standard input</p>
<p><b>--prompt=STRING</b></p>
<p>Message to display when asking for password</p>
<p><b>--number-of-tries=INTEGER</b></p>
<p>Number of times to ask before giving up (requires <b>--command</b>)</p>
<p><b>--dont-pause-progress</b></p>
<p>Don't pause boot progress bar while asking</p> <p><b>ask-question</b></p>
<p>Ask the user a question.</p><p><b>--command=STRING</b></p>
<p>Command to send the answer to via standard input</p>
<p><b>--prompt=STRING</b></p>
<p>Message to display when asking the question</p>
<p><b>--dont-pause-progress</b></p>
<p>Don't pause boot progress bar while asking</p> <p><b>display-message </b><b>OPTION</b></p>
<p>Display a message.</p><p><b>--text=STRING</b></p>
<p>The message text</p> <p><b>hide-message </b><b>OPTION</b></p>
<p>Hide a message.</p><p><b>--text=STRING</b></p>
<p>The message text</p> <p><b>watch-keystroke </b><b>OPTION</b></p>
<p>Become sensitive to a keystroke.</p><p><b>--command=STRING</b></p>
<p>Command to send keystroke to via standard input</p>
<p><b>--keys=STRING</b></p>
<p>Keys to become sensitive to</p> <p><b>ignore-keystroke </b><b>OPTION</b></p>
<p>Remove sensitivity to a keystroke.</p><p><b>--keys=STRING</b></p>
<p>Keys to remove sensitivity from</p> <p><b>pause-progress</b></p>
<p>Pause boot progress bar.</p>
<p><b>unpause-progress</b></p>
<p>Unpause boot progress bar.</p>
<p><b>report-error</b></p>
<p>Tell plymouthd there were errors during boot.</p>
<p><b>deactivate</b></p>
<p>Tell plymouthd to deactivate.</p>
<p><b>reactivate</b></p>
<p>Tell plymouthd to reactivate.</p>
<p><b>quit </b><b>OPTION</b></p>
<p>Tell plymouthd to quit.</p><p><b>--retain-splash</b></p>
<p>Don't explicitly hide boot splash on exit</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-grub/">grub</a></b>(8), <b><a href="/docs/linux/man/8-plymouth/">plymouth</a></b>(8), <b><a href="/docs/linux/man/8-plymouthd/">plymouthd</a></b>(8), <b>http://www.freedesktop.org/wiki/Software/Plymouth</b></p>
