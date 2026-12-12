---

title: "plymouth(1)"
name: "plymouth"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plymouth/"
description: "plymouth – Send commands to plymouthd"
---

<p> plymouth &#8211; Send commands to plymouthd </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>plymouth </code><code>[OPTION&#8230;]</code></dt>
<dt> <code>plymouth </code><code>COMMAND&nbsp;[OPTION&#8230;] </code></dt></dl>
<h2>DESCRIPTION</h2>
<dd>The <code>plymouth</code> sends commands to a running <code>plymouthd</code>. This is used during the boot process to control the display of the graphical boot splash.</dd>
<h2>OPTIONS</h2>
<p> The following options are understood. These options are supported for compatibility with the old <code>rhgb-client</code> interface, and have been replaced by the commands that are described in the next section. </p>
<p> <code>--help</code></p>
<dl>
<dd> Show summary of options.</dd></dl>
<p> <code>--debug</code></p>
<dl>
<dd> Enable verbose debug logging.</dd></dl>
<p> <code>--get-splash-plugin-path</code></p>
<dl>
<dd> Get directory where splash plugins are installed.</dd></dl>
<p> <code>--newroot=</code><code>[STRING]</code></p>
<dl>
<dd> Tell plymouthd that the new root filesystem is mounted.</dd></dl>
<p> <code>--quit</code></p>
<dl>
<dd> Tell plymouthd to quit.</dd></dl>
<p> <code>--ping</code></p>
<dl>
<dd> Check if plymouthd is running.</dd></dl>
<p> <code>--has-active-vt</code></p>
<dl>
<dd> Check if plymouthd has an active vt.</dd></dl>
<p> <code>--sysinit</code></p>
<dl>
<dd> Tell plymouthd root filesystem is mounted read-write.</dd></dl>
<p> <code>--show-splash</code></p>
<dl>
<dd> Show the splash screen.</dd></dl>
<p> <code>--hide-splash</code></p>
<dl>
<dd> Hide the splash screen.</dd></dl>
<p> <code>--ask-for-password</code></p>
<dl>
<dd> Ask the user for a password.</dd></dl>
<p> <code>--ignore-keystroke=</code><code>[STRING]</code></p>
<dl>
<dd> Remove sensitivity to a keystroke.</dd></dl>
<p> <code>--update=</code><code>[STRING]</code></p>
<dl>
<dd> Tell plymouthd an update about boot progress.</dd></dl>
<p> <code>--details</code></p>
<dl>
<dd> Tell plymouthd there were errors during boot.</dd></dl>
<p> <code>--wait</code></p>
<dl>
<dd> Wait for plymouthd to quit.</dd></dl>
<h2>COMMANDS</h2>
<p> The following commands are understood: </p>
<p> <code>change-mode </code><code>OPTION</code></p>
<dl>
<dd> Change the operation mode. </dd>
<p> <code>--boot-up</code></p>
<dl>
<dd> Start the system up</dd></dl>
<p> <code>--shutdown</code></p>
<dl>
<dd> Shutting the system up</dd></dl>
<p> <code>--updates</code></p>
<dl>
<dd> Applying updates</dd></dl>
</dl>
<p> <code>system-update </code><code>OPTION</code></p>
<dl>
<dd> Tell plymouthd about boot progress. </dd>
<p> <code>--progress=INTEGER</code></p>
<dl>
<dd> The percentage progress of the updates</dd></dl>
</dl>
<p> <code>update </code><code>OPTION</code></p>
<dl>
<dd> Tell plymouthd about boot status changes. </dd>
<p> <code>--status=STRING</code></p>
<dl>
<dd> Tell plymouthd the current boot status</dd></dl>
</dl>
<p> <code>update-root-fs </code><code>OPTION</code></p>
<dl>
<dd> Tell plymouthd about root filesystem changes. </dd>
<p> <code>--new-root-dir=STRING</code></p>
<dl>
<dd> Root filesystem is about to change</dd></dl>
<p> <code>--read-write</code></p>
<dl>
<dd> Root filesystem is no longer read-only</dd></dl>
</dl>
<p> <code>show-splash</code></p>
<dl>
<dd> Tell plymouthd to show splash screen.</dd></dl>
<p> <code>hide-splash</code></p>
<dl>
<dd> Tell plymouthd to hide splash screen.</dd></dl>
<p> <code>ask-for-password </code><code>OPTION</code></p>
<dl>
<dd> Ask the user for a password. </dd>
<p> <code>--command=STRING</code></p>
<dl>
<dd> Command to send password to via standard input</dd></dl>
<p> <code>--prompt=STRING</code></p>
<dl>
<dd> Message to display when asking for password</dd></dl>
<p> <code>--number-of-tries=INTEGER</code></p>
<dl>
<dd> Number of times to ask before giving up (requires <code>--command</code>)</dd></dl>
<p> <code>--dont-pause-progress</code></p>
<dl>
<dd> Don&#8217;t pause boot progress bar while asking</dd></dl>
</dl>
<p> <code>ask-question</code></p>
<dl>
<dd> Ask the user a question. </dd>
<p> <code>--command=STRING</code></p>
<dl>
<dd> Command to send the answer to via standard input</dd></dl>
<p> <code>--prompt=STRING</code></p>
<dl>
<dd> Message to display when asking the question</dd></dl>
<p> <code>--dont-pause-progress</code></p>
<dl>
<dd> Don&#8217;t pause boot progress bar while asking</dd></dl>
</dl>
<p> <code>display-message </code><code>OPTION</code></p>
<dl>
<dd> Display a message. </dd>
<p> <code>--text=STRING</code></p>
<dl>
<dd> The message text</dd></dl>
</dl>
<p> <code>hide-message </code><code>OPTION</code></p>
<dl>
<dd> Hide a message. </dd>
<p> <code>--text=STRING</code></p>
<dl>
<dd> The message text</dd></dl>
</dl>
<p> <code>watch-keystroke </code><code>OPTION</code></p>
<dl>
<dd> Become sensitive to a keystroke. </dd>
<p> <code>--command=STRING</code></p>
<dl>
<dd> Command to send keystroke to via standard input</dd></dl>
<p> <code>--keys=STRING</code></p>
<dl>
<dd> Keys to become sensitive to</dd></dl>
</dl>
<p> <code>ignore-keystroke </code><code>OPTION</code></p>
<dl>
<dd> Remove sensitivity to a keystroke. </dd>
<p> <code>--keys=STRING</code></p>
<dl>
<dd> Keys to remove sensitivity from</dd></dl>
</dl>
<p> <code>pause-progress</code></p>
<dl>
<dd> Pause boot progress bar.</dd></dl>
<p> <code>unpause-progress</code></p>
<dl>
<dd> Unpause boot progress bar.</dd></dl>
<p> <code>report-error</code></p>
<dl>
<dd> Tell plymouthd there were errors during boot.</dd></dl>
<p> <code>deactivate</code></p>
<dl>
<dd> Tell plymouthd to deactivate.</dd></dl>
<p> <code>reactivate</code></p>
<dl>
<dd> Tell plymouthd to reactivate.</dd></dl>
<p> <code>quit </code><code>OPTION</code></p>
<dl>
<dd> Tell plymouthd to quit. </dd>
<p> <code>--retain-splash</code></p>
<dl>
<dd> Don&#8217;t explicitly hide boot splash on exit</dd></dl>
</dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/8-grub/">grub</a></code>(8), <code><a href="/docs/linux/man/8-plymouth/">plymouth</a></code>(8), <code><a href="/docs/linux/man/8-plymouthd/">plymouthd</a></code>(8), m[blue]<code><a rel="nofollow" href="http://www.freedesktop.org/wiki/Software/Plymouth">http://www.freedesktop.org/wiki/Software/Plymouth</a></code>m[] </p>
