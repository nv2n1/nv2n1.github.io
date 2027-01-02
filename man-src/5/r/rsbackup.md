---
title: "rsbackup(5)"
name: "rsbackup"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rsbackup/"
description: "/etc/rsbackup/config – configuration for rsync-based backup utility"
---

<p>/etc/rsbackup/config – configuration for rsync-based backup utility</p> <h2>DESCRIPTION</h2>
<p>This describes the configuration file syntax for for <b>rsbackup</b>(1).</p> <h2>SYNTAX</h2> <h3>Line Splitting</h3>
<p>Line are split into space-separated words. To include spaces in a word, quote it using &quot;double quotes&quot;. Quotes and backslashes within quoted strings are escaped with backslashes (and cannot appear in an unquoted word).</p> <h3>Comments and Blank Lines</h3>
<p>Anything after the first (unquoted) &quot;#&quot; to appear on a line is ignored.</p>
<p>Lines with no words on (whether they are completely empty, or contain just spaces, or have a &quot;#&quot; before any non-space characters) are ignored (and do not have to follow the indentation rules below).</p> <h3>Directives and Stanzas</h3>
<p>The first word of a line is called a directive. The remaining words, if any, form its arguments.</p>
<p>A stanza consists of a directive introducing the stanza followed by zero or more directives within the stanza. These must be indented, consistently, relative to the directive that introduced the stanza.</p>
<p>A configuration file contains global directives (which must not be indented) and one or more host stanzas. Each host stanza contains one or more volume stanzas.</p>
<p>Global directives may appear after host stanzas (and host directives after volume stanzas) provided they are indented correctly.</p> <h3>Time Intervals</h3>
<p>A time interval, denoted <i>INTERVAL</i> below, can be either a raw integer, or an integer with the suffix &quot;s&quot;, &quot;m&quot;, &quot;h&quot; or &quot;d&quot; for seconds, minutes, hours or days respectively.</p>
<p>If there is no suffix then the interpretation is contextual. This behavior is deprecated; suffixes will become mandatory in future.</p> <h2>GLOBAL DIRECTIVES</h2>
<p>Global directives control some general aspect of the program.</p>
<dl> 
<dt><b>database <i>PATH</i></b></dt> 
<dd>The path to the backup database. By default this is <i>LOGS</i><b>/backups.db</b> where <i>LOGS</i> is controlled by the <b>logs</b> directive below.</dd> 
<dt><b>device <i>DEVICE</i></b></dt> 
<dd>Names a device. This can be used multiple times. The store must have a file called <i>STORE</i><b>/device-id</b> which contains a known device name. Backups will only be made to known devices.</dd>
<dd>When a device is lost or destroyed, remove its device entry and use the --prune-unknown option to delete records of backups on it.</dd> 
 
<dd>Device names may contain letters, digits, dots and underscores.</dd></dl>
<dl> 
<dt><b>include <i>PATH</i></b></dt> 
<dd>Include another file as part of the configuration. If <i>PATH</i> is a directory then the files within it are included (excluding dotfiles, backup and recovery files).</dd> 
<dt><b>keep-prune-logs <i>INTERVAL</i></b></dt> 
<dd>The time period to keep records of pruned backups for. The default is 31 days.</dd> 
<dt><b>lock <i>PATH</i></b></dt> 
<dd>Enable locking. If this directive is present then <i>PATH</i> will be used as a lockfile for operations that change anything (--backup, --prune, etc).</dd>
<dd>The lock is made by opening <i>PATH</i> and calling <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) on it with <b>LOCK_EX</b>.</dd></dl>
<dl> 
<dt><b>logs <i>PATH</i></b></dt> 
<dd>The directory to store logfiles and backup records. The default is <i>/var/log/backup</i>.</dd> 
<dt><b>post-device-hook <i>COMMAND</i>...</b></dt> 
<dd>A command to execute after all backup and prune operations. This is executed only once per invocation of <b>rsbackup</b>. A backup is still considered to have succeeded even if the post-access hook fails (i.e. exits nonzero). See <b>HOOKS</b> below.</dd> 
<dt><b>pre-device-hook <i>COMMAND</i>...</b></dt> 
<dd>A command to execute before anything that accesses any backup devices (i.e. backup and prune operations). This is executed only once per invocation of <b>rsbackup</b> and if it fails (i.e. exits nonzero) then <b>rsbackup</b> terminates immediately. See <b>HOOKS</b> below.</dd> 
<dt><b>prune-timeout <i>INTERVAL</i></b></dt> 
<dd>The maximum amount of time to spend pruning, in a single invocation. 0 means that there is no limit (which is the default).</dd>
<dd>Note that, if this is directive is used, prune operations timing out are considered to be normal behavior, and the exit status will be 0. Most of the diagnostics relating to timeouts are suppressed unless the <b>-v</b> option is used.</dd></dl>
<dl> 
<dt><b>public true|<b>false</b></b></dt> 
<dd>If true, backups are public. Normally backups must only be accessible by the calling user. This directive suppresses the check.</dd> 
<dt><b>store [<b>--mounted|--no-mounted</b>] <i>PATH</i></b></dt> 
<dd>A path at which a backup device may be mounted. This can be used multiple times.</dd>
<dd>With the <b>--mounted</b> option (which is the default), <i>PATH</i> must be a mount point. With <b>--no-mounted</b> it need not be a mount point.</dd></dl>
<dl> 
<dt><b>store-pattern [<b>-mounted|-nomounted</b>] <i>PATTERN</i></b></dt> 
<dd>A <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) pattern matching paths at which a backup device may be mounted. This can be used multiple times.</dd>
<dd>See the description of <b>store</b> above for the meanings of the options.</dd></dl> <h3>Report Directives</h3>
<p>These are global directives that affect only the HTML report.</p>
<dl> 
<dt><b>color-bad <i>COLOR</i></b></dt> 
<dd>The color used to represent bad states (no sufficiently recent backup) in the report. See below for the interpretation of <i>COLOR</i>.</dd> 
<dt><b>color-good <i>COLOR</i></b></dt> 
<dd>The color used to represent good states (a recent backup) in the report.</dd> 
<dt><b>report [<b>+</b>] [<i>KEY</i>][<b>:</b><i>VALUE</i>][<b>?</b><i>CONDITION</i>] ...</b></dt> 
<dd>Defines the report contents. The arguments to this directive are a sequence of keys, optionally parameterized by a value and/or a condition.</dd>
<dd>If the first argument is a <b>+</b> then the arguments are added to the current configuration; otherwise they replace it.</dd> 
 
<dd>The possible keys, with values where appropriate, are:</dd></dl> <dl> 
<dt><b>generated</b></dt> 
<dd>A timestamp stating when the report was generated.</dd> 
<dt><b>history-graph</b></dt> 
<dd>A graphic showing the backups available for each volume. This only works if <b>rsbackup-graph</b>(1) is installed.</dd> 
<dt><b>h1:<i>HEADING</i></b></dt> 
 
<dt><b>h2:<i>HEADING</i></b></dt> 
 
<dt><b>h3:<i>HEADING</i></b></dt> 
<dd>Headings at levels 1, 2 and 3.</dd> 
<dt><b>logs</b></dt> 
<dd>A list of logs of failed backups.</dd> 
<dt><b>p:<i>PARAGRAPH</i></b></dt> 
<dd>A paragraph of text.</dd> 
<dt><b>prune-logs[<b>:</b><i>DAYS</i>]</b></dt> 
<dd>A list of logs of pruned backups.</dd>
<dd><i>DAYS</i> is the number of days of pruning logs to put in the report. The default is 3.</dd></dl>
<dl> 
<dt><b>summary</b></dt> 
<dd>A table summarizing the backups available for each volume.</dd> 
<dt><b>title:<i>TITLE</i></b></dt> 
<dd>The document title.</dd> 
<dt><b>warnings</b></dt> 
<dd>A list of warning messages.</dd>
</dl>
<p>If a condition is specified then the key is only used if the condition is true. The possible conditions are:</p>
<dl> 
<dt><b>warnings</b></dt> 
<dd>True if there are any warnings to display (i.e. if the <b>warnings</b> key is nonempty).</dd>
</dl>
<p>Within a <i>VALUE</i> the following sequences undergo substitution:</p>
<dl> 
<dt><b>\<i>CHAR</i></b></dt> 
<dd>Replaced with the single character <i>CHAR</i>.</dd> 
<dt><b>${<i>VARIABLE</i><b>}</b></b></dt> 
<dd>Replaced with the value of the environment variable <i>VARIABLE</i>, if it is set.</dd>
</dl>
<p>The following environment variables are set:</p>
<dl> 
<dt><b>RSBACKUP_CTIME</b></dt> 
<dd>The local date and time in <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) format.</dd> 
<dt><b>RSBACKUP_DATE</b></dt> 
<dd>The local date in YYYY-MM-DD format.</dd>
</dl>
<p>The default is equivalent to:</p>

<pre>report &quot;title:Backup report (${RSBACKUP_DATE})&quot;
report + &quot;h1:Backup report (${RSBACKUP_DATE})&quot;
report + h2:Warnings?warnings warnings
report + &quot;h2:Summary&quot; summary
report + history-graph
report + h2:Logfiles logs
report + &quot;h3:Pruning logs&quot; prune-logs
report + &quot;p:Generated ${RSBACKUP_CTIME}&quot;
</pre> <dl> 
<dt><b>sendmail <i>PATH</i></b></dt> 
<dd>The path to the executable to use for sending email. The default is platform-dependent but typically <i>/usr/sbin/sendmail</i>. The executable should support the <b>-t</b>, <b>-oee</b>, <b>-oi</b> and <b>-odb</b> options.</dd> 
<dt><b>stylesheet <i>PATH</i></b></dt> 
<dd>The path to the stylesheet to use in the HTML report. If this is absent then a built-in default stylesheet is used.</dd>
</dl> <h3>Graph Directives</h3>
<p>These are global directives that affect the output of <b>rsbackup-graph</b>(1).</p>
<dl> 
<dt><b>color-graph-background <i>COLOR</i></b></dt> 
<dd>The background color. See below for the interpretation of <i>COLOR</i>.</dd> 
<dt><b>color-graph-foreground <i>COLOR</i></b></dt> 
<dd>The foreground color, i.e. for text.</dd> 
<dt><b>color-month-guide <i>COLOR</i></b></dt> 
<dd>The color for the vertical month guides.</dd> 
<dt><b>color-host-guide <i>COLOR</i></b></dt> 
<dd>The color for the horizontal guides between hosts.</dd> 
<dt><b>color-volume-guide <i>COLOR</i></b></dt> 
<dd>The color for the horizontal guides between volumes.</dd> 
<dt><b>device-color-strategy <i>STRATEGY</i></b></dt> 
<dd>The strategy to use for picking device colors.</dd>
<dd>A strategy is a name and a sequence of parameters, all of which are optional.</dd> 
 
<dd>The possible strategies are:</dd></dl> <dl> 
<dt><b>equidistant-value <i>HUE SATURATION MINVALUE MAXVALUE</i></b></dt> 
<dd>Colors are picked with chosen hue and saturation, with values equally spaced within a range.</dd>
<dd>The default hue is 0 and the default saturation is 1. The default value range is from 0 to 1.</dd></dl>
<dl> 
<dt><b>equidistant-hue <i>HUE SATURATION VALUE</i></b></dt> 
<dd>Colors are picked with chosen saturation and value and equally spaced hues, starting from <i>HUE</i>.</dd>
<dd>The default starting hue is 0 and the default saturation and value are 1.</dd></dl>
<p>The default strategy is equivalent to:</p>
<pre>device-color-strategy equidistant-value 120 0.75
</pre> <dl> 
<dt><b>horizontal-padding <i>PIXELS</i></b></dt> 
<dd>The number pixels to place between horizontally adjacent elements. The default is 8.</dd> 
<dt><b>vertical-padding <i>PIXELS</i></b></dt> 
<dd>The number pixels to place between vertically adjacent elements. The default is 2.</dd> 
<dt><b>host-name-font <i>FONT</i></b></dt> 
<dd>The font description used for host names. See below for the interpretation of <i>FONT</i>.</dd> 
<dt><b>volume-name-font <i>FONT</i></b></dt> 
<dd>The font description used for volume names.</dd> 
<dt><b>device-name-font <i>FONT</i></b></dt> 
<dd>The font description used for device names.</dd> 
<dt><b>time-label-font <i>FONT</i></b></dt> 
<dd>The font description used for time labels.</dd> 
<dt><b>graph-layout [<b>+</b>] <i>PART</i><b>:</b><i>COLUMN</i><b>,</b><i>ROW</i>[<b>:</b><i>HV</i>] ...</b></dt> 

</dl>
<p>Defines the graph layout.</p><p>The arguments to this directive are a sequence of graph component specifications of the form <i>PART</i><b>:</b><i>COLUMN</i><b>,</b><i>ROW</i>[<b>:</b><i>HV</i>], where:</p>
<dl> 
<dt><i>PART</i></dt> 
<dd>The name of this component. The following parts are recognized:</dd>
</dl> <dl> 
<dt><b>host-labels</b></dt> 
<dd>The host name labels for the graph. This is expected to be in the same row as <b>content</b>.</dd> 
<dt><b>volume-labels</b></dt> 
<dd>The volume name labels for the graph. This is expected to be in the same row as <b>content</b>.</dd> 
<dt><b>content</b></dt> 
<dd>The graph content.</dd> 
<dt><b>time-labels</b></dt> 
<dd>The time labels for the graph. This is expected to be in the same column as <b>content</b>.</dd> 
<dt><b>device-key</b></dt> 
<dd>The key mapping device names to colors.</dd>
</dl> <dl> 
<dt><i>COLUMN</i></dt> 
<dd>The column number for this component. 0 is the leftmost column.</dd> 
<dt><i>ROW</i></dt> 
<dd>The row number for this component. 0 is the top row.</dd> 
<dt><i>HV</i></dt> 
<dd>The (optional) justification specification for this component. <i>H</i> may be one of the following:</dd>
</dl> <dl> 
<dt><b>L</b></dt> 
<dd>Left justification.</dd> 
<dt><b>C</b></dt> 
<dd>Centre justification.</dd> 
<dt><b>R</b></dt> 
<dd>Right justification.</dd>
</dl>
<p><i>V</i> may be one of the following:</p>
<dl> 
<dt><b>T</b></dt> 
<dd>Top justification.</dd> 
<dt><b>C</b></dt> 
<dd>Centre justification.</dd> 
<dt><b>B</b></dt> 
<dd>Bottom justification.</dd>
</dl> <p>Parts may be repeated or omitted.</p>
<p>The default layout is equivalent to:</p>

<pre>graph-layout host-labels:0,0
graph-layout + volume-labels:1,0
graph-layout + content:2,0
graph-layout + time-labels:2,1
graph-layout + device-key:2,3:RC
</pre> <h3>Colors</h3>
<p><i>COLOR</i> may be one of the following:</p>
<dl> 
<dt><i>DECIMAL or <b>0x</b><i>RRGGBB</i></i></dt> 
<dd>An integer value representing an RGB triple. It is most convenient to use hexadecimal. For example, black is <b>0x000000</b>, red is <b>0xFF0000</b>, and so on.</dd> 
<dt><b>rgb <i>RED GREEN BLUE</i></b></dt> 
<dd>Three numbers in the range 0 to 1 representing red, green and blue components.</dd> 
<dt><b>hsv <i>HUE SATURATION VALUE</i></b></dt> 
<dd><i>HUE</i> chooses between different primary colors and mixtures of them. 0 represents red, 120 represents green and 240 represents blue; intermediate values represent mixed hues.</dd>
<dd>Normally it would be in the range 0 &lt;= <i>HUE</i> &lt; 360, but values outside this range are mapped into it.</dd> 
 
<dd><i>SATURATION</i> is a number in the range 0 to 1 and (roughly) represents how colorful the color is. 0 is a shade of grey and 1 is maximally colorful.</dd> 
 
<dd><i>VALUE</i> is a number in the range 0 to 1 and represents the brightness of the color.</dd> 
 
<dd>See https://en.wikipedia.org/wiki/HSL_and_HSV for a fuller discussion of these terms.</dd></dl> <h3>Fonts</h3>
<p><i>FONT</i> is a Pango font description. The syntax is &quot;[<i>FAMILY-LIST</i>] [<i>STYLE-OPTIONS</i>] [<i>SIZE</i>]&quot; where:</p>
<dl> 
<dt><i>FAMILY-LIST</i></dt> 
<dd>A comma-separate list of font families. These necessarily depend on the fonts installed locally but Pango recognizes <b>monospace</b>, <b>sans</b> and and <b>serif</b> as generic family names.</dd>
<dd>To get a list of Pango fonts:</dd> 
 
<dd><pre>rsbackup-graph --fonts
    </pre> </dd></dl>
<dl> 
<dt><i>STYLE-OPTIONS</i></dt> 
<dd>A whitespace-separated list of style, variant, weight, stretch and gravity options.</dd>
<dd>The possible style options are <b>roman</b> (the default), <b>oblique</b> and <b>italic</b><b>.</b></dd> 
 
<dd>The possible variant options are <b>small-caps</b>.</dd> 
 
<dd>The possible weight options are <b>thin</b><b>, </b><b>ultra-light</b>, <b>light</b>, <b>semi-light</b><b>, </b><b>book</b>, <b>regular</b> (the default), <b>medium</b>, <b>semi-bold</b>, <b>bold</b>, <b>ultra-bold</b>, <b>heavy</b> and <b>ultra-heavy</b>.</dd> 
 
<dd>The possible stretch options are <b>ultra-condensed</b>, <b>condensed</b>, <b>semi-condensed</b>, <b>semi-expanded</b>, <b>expanded</b> and <b>ultra-expanded</b>.</dd> 
 
<dd>The possible gravity options are <b>south</b> (the default), <b>north</b>, <b>east</b> and <b>west</b>.</dd></dl>
<dl> 
<dt><i>SIZE</i></dt> 
<dd>The font size in points, or <i>PIXELS</i><b>px</b> for a font size in pixels.</dd>
</dl>
<p>The details of the syntax are entirely under the control of the Pango library; for full details you must consult its documentation or source code.</p> <h2>INHERITABLE DIRECTIVES</h2>
<p>Inheritable directives control an aspect of one or more backups. They can be specified at the global level or in a <b>host</b> or <b>volume</b> stanza (see below). If one appears in multiple places then volume settings override host settings and host settings override global settings.</p>
<dl> 
<dt><b>backup-parameter <i>NAME</i> <i>VALUE</i></b></dt> 
<dd>Set a parameter for the backup policy. See <b>BACKUP POLICIES</b> below.</dd> 
<dt><b>backup-parameter --remove <i>NAME</i></b></dt> 
<dd>Remove a parameter for the backup policy. See <b>BACKUP POLICIES</b> below.</dd> 
<dt><b>backup-policy <i>NAME</i></b></dt> 
<dd>The backup policy to use. See <b>BACKUP POLICIES</b> below.</dd> 
<dt><b>hook-timeout <i>INTERVAL</i></b></dt> 
<dd>How long to wait before concluding a hook has hung. The default is 0, which means to wait indefinitely.</dd> 
<dt><b>host-check always-up</b></dt> 
<dd>Assume that the host is always up.</dd> 
<dt><b>host-check ssh</b></dt> 
<dd>Check whether the host is up using SSH. This is the default host check behavior.</dd> 
<dt><b>host-check command <i>COMMAND</i>...</b></dt> 
<dd>Check whether the host is up by executing a command. The name of the host will be appended to the command line. If it exits with status 0 the host is assumed to be up. If it exits with nonzero status the host is assumed to be down.</dd> 
<dt><b>max-age <i>INTERVAL</i></b></dt> 
<dd>The maximum age of the most recent backup before you feel uncomfortable. The default is 3 days, meaning that if a volume hasn't been backed up in the last 3 days it will have red ink in the HTML report.</dd> 
<dt><b>post-volume-hook <i>COMMAND</i>...</b></dt> 
<dd>A command to execute after finishing backups of a volume, or after they failed. A backup is still considered to have succeeded even if the post-backup hook fails (exits nonzero). See <b>HOOKS</b> below.</dd>
<dd>The hook can be suppressed with an empty <i>COMMAND</i> (e.g. if you have a global hook and which to suppress it for a single volume).</dd></dl>
<dl> 
<dt><b>pre-volume-hook <i>COMMAND</i>...</b></dt> 
<dd>A command to execute before starting a backups of a volume. If this hook fails (i.e. exits nonzero) then the backups are not made and the post-volume-hook will not be run. See <b>HOOKS</b> below.</dd>
<dd>The hook can be suppressed with an empty <i>COMMAND</i> (e.g. if you have a global hook and which to suppress it for a single volume).</dd> 
 
<dd>This hook can override the source path for the volume by writing a new source path to standard output.</dd></dl>
<dl> 
<dt><b>prune-parameter <i>NAME</i> <i>VALUE</i></b></dt> 
<dd>Set a parameter for the pruning policy. See <b>PRUNING</b> below.</dd> 
<dt><b>prune-parameter --remove <i>NAME</i></b></dt> 
<dd>Remove a parameter for pruning policy.</dd> 
<dt><b>prune-policy <i>NAME</i></b></dt> 
<dd>The pruning policy to use. See <b>PRUNING</b> below.</dd> 
<dt><b>backup-job-timeout <i>INTERVAL</i></b></dt> 
<dd>How long to wait before concluding rsync has hung. The default is 0, which means to wait indefinitely.</dd> 
<dt><b>rsync-command <i>COMMAND</i></b></dt> 
<dd>The command to execute to make a backup. The default is <b>rsync</b>.</dd> 
<dt><b>rsync-base-options <i>OPTIONS </i>...</b></dt> 
<dd>The options to supply to the rsync command. The default is <b>--archive --sparse --numeric-ids --compress --fuzzy --hard-links --delete --stats --no-human-readable</b>.</dd> 
<dt><b>rsync-extra-options <i>OPTIONS </i>...</b></dt> 
<dd>Additional options to supply to the rsync command. The default is <b>--xattrs --acls --open-noatime</b>.</dd>
<dd>See <b>PLATFORMS</b> for how to use this directive when backing up macOS or Windows platforms.</dd></dl>
<dl> 
<dt><b>rsync-io-timeout <i>INTERVAL</i></b></dt> 
<dd>The I/O timeout (passed as <b>--timeout</b>) to <b>rsync</b>. The default is 0, meaning no timeout.</dd> 
<dt><b>rsync-link-dest <b>true</b>|<b>false</b></b></dt> 
<dd>If true, use rsync's <b>--link-dest</b> option to save space in backups. The default is <b>true</b>.</dd> 
<dt><b>rsync-remote <b>COMMAND</b></b></dt> 
<dd>If nonempty, passed to <b>rsync</b> as the <b>--rsync-path</b> option.</dd> 
<dt><b>ssh-timeout <i>INTERVAL</i></b></dt> 
<dd>How long to wait before concluding a host is down. The default is 60 seconds.</dd>
</dl> <h2>HOST DIRECTIVES</h2>
<p>A host stanza is started by a <b>host</b> directive.</p>
<dl> 
<dt><b>host <i>HOST</i></b></dt> 
<dd>Introduce a host stanza. The name is used for the backup directory for this host.</dd>
</dl>
<p>The following directives, and <b>volume</b> stanzas (see below), can appear in a host stanza:</p>
<dl> 
<dt><b>devices <i>PATTERN</i></b></dt> 
<dd>A <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3) pattern restricting the devices that this host will be backed up to.</dd>
<dd>Note that only backup creation honors this restriction. Pruning and retiring do not.</dd></dl>
<dl> 
<dt><b>group <i>GROUP</i></b></dt> 
<dd>The concurrency group for this host. The default is the name from the host stanza. See <b>CONCURRENCY</b> below.</dd> 
<dt><b>hostname <i>HOSTNAME</i></b></dt> 
<dd>The SSH hostname for this host. The default is the name from the host stanza.</dd>
<dd>The hostname <b>localhost</b> is treated specially: it is assumed to always be identical to the local system, so files will be read from the local filesystem.</dd></dl>
<dl> 
<dt><b>priority <i>INTEGER</i></b></dt> 
<dd>The priority of this host. Hosts are backed up in descending priority order. The default priority is 0.</dd> 
<dt><b>user <i>USERNAME</i></b></dt> 
<dd>The SSH username for this host. The default is not to supply a username.</dd>
</dl>
<p>In addition, inheritable directives can appear in a host stanza, and override any appearance of them at the global level.</p>
<p>The contents of a host stanza must be indented consistently relative to the <b>host</b> directive that introduces it.</p>
<p>Remote hosts are accessed by SSH. The user <b>rsbackup</b> runs as must be able to connect to the remote host (and without a password being entered if it is to be run from a cron job or similar).</p> <h2>VOLUME DIRECTIVES</h2>
<p>A volume stanza is started by a <b>volume</b> directive. It can only appear within a host stanza.</p>
<dl> 
<dt><b>volume <i>VOLUME PATH</i></b></dt> 
<dd>Introduce a volume stanza. The name is used for the backup directory for this volume. The path is the absolute path on the host.</dd>
</dl>
<p>The following directives can appear in a volume stanza:</p>
<dl> 
<dt><b>check-file <i>PATH</i></b></dt> 
<dd>Checks that <i>PATH</i> exists before backing up the volume. <i>PATH</i> may be either an absolute path or a relative path (to the root of the volume). It need not be inside the volume though the usual use would be to check for a file which is always present there.</dd>
<dd>This check is done before executing the <b>pre-volume-hook</b>, so it applies to the real path to the volume, not the rewritten path.</dd></dl>
<dl> 
<dt><b>check-mounted true|<b>false</b></b></dt> 
<dd>If true, checks that the volume's path is a mount point before backing up the volume.</dd>
<dd>This check is done before executing the <b>pre-volume-hook</b>, so it applies to the real path to the volume, not the rewritten path.</dd> 
 
<dd>Note that if multiple <b>check-</b> options are used, all checks must pass for the volume to be backed up.</dd></dl>
<dl> 
<dt><b>exclude <i>PATTERN</i></b></dt> 
<dd>An exclusion for this volume. The pattern is passed to the rsync <b>--exclude</b> option. This directive may appear multiple times per volume.</dd>
<dd>See the rsync man page for full details.</dd></dl>
<dl> 
<dt><b>traverse true|<b>false</b></b></dt> 
<dd>If true, traverse mount points. This suppresses the rsync <b>--one-file-system</b> option.</dd>
</dl>
<p>In addition, inheritable directives can appear in a volume stanza, and override any appearance of them at the host or global level.</p>
<p>The contents of a volume stanza must be indented consistently relative to the <b>volume</b> directive that introduces it.</p> <h2>BACKUP POLICIES</h2>
<p>Backup policies determine when a backup is made. The available policies are listed below. The default policy is <b>daily</b>.</p> <h3>always</h3>
<p>This policy creates a backup at every opportunity.</p> <h3>daily</h3>
<p>This policy creates at most one backup per calendar day, as understood in local time.</p> <h3>interval</h3>
<p>This policy enfores a minimum interval between backups. The following backup parameters are supported:</p>
<dl> 
<dt><b>min-interval <i>INTERVAL</i></b></dt> 
<dd>The minimum interval between backups.</dd>
</dl>
<p>The <b>--force</b> option can be used to override backup policies, forcing all selected volumes to be backed up unconditionally.</p> <h2>PRUNING</h2>
<p>This is process of removing old backups (using the <b>--prune</b> option). The pruning policy used to determine which backups to remove is set with the inheritable <b>prune-policy</b> directive, and parameters to the policy set via the <b>prune-parameter</b> directive.</p>
<p>The available policies are listed below. The default policy is <b>age</b>.</p> <h3>age</h3>
<p>This policy deletes backups older than a minimum age, provided a minimum number of backups on a device remain available. The following pruning parameters are supported:</p>
<dl> 
<dt><b>min-backups <i>BACKUPS</i></b></dt> 
<dd>The minimum number of backups of the volume to maintain on the device. Pruning will never cause the number of backups to fall below this value. The default (and minimum) is 1.</dd> 
<dt><b>prune-age <i>INTERVAL</i></b></dt> 
<dd>The age after backups become eligible for pruning. Only backups more than this many days old will be pruned. The default is 366 days and the minimum is 1 day.</dd>
</dl>
<p>For backwards compatibility, these values can also be set using the directives of the same name. This will be disabled in a future version.</p> <h3>decay</h3>
<p>This policy thins out backups older than a minimum age, using a configurable decay pattern that arranges to keep a declining number of backups with age.</p>
<p>The idea is that backup history is partitioned into a series of windows. Each window is a fixed multiple of the size of the previous one. The pruning policy arranges that only one backup (per device) is preserved within each window.</p>
<p>For example, with the default configuration, the first window is 1 day long and will contain one backup. The second window is two days long and again, only contains one backup. The third window is four days long, and so on.</p>
<p>The effect is that the density of backups over time decays exponentially.</p>
<p>See <a href="https://www.greenend.org.uk/rjk/rsbackup/decay.pdf">decay.pdf</a> for more information.</p>
<p>The following pruning parameters are supported:</p>
<dl> 
<dt><b>decay-start <i>INTERVAL</i></b></dt> 
<dd>The age after backups become eligible for pruning. Only backups more than this many days old will be pruned. The default is 1 day and the minimum is 1 day.</dd> 
<dt><b>decay-limit <i>INTERVAL</i></b></dt> 
<dd>The age after which backups are always pruned. Backups older than this will always be pruned unless this would leave no backups at all. The default is 366 days and the minimum is 1 day.</dd> 
<dt><b>decay-scale <i>SCALE</i></b></dt> 
<dd>The scale at which the decay window is expanded. The default is 2 and the (exclusive) minimum is 1.</dd> 
<dt><b>decay-window <i>INTERVAL</i></b></dt> 
<dd>The size of the decay window. The default is 1 day and the minimum is 1 day.</dd>
</dl> <h3>exec</h3>
<p>This policy executes a subprogram with parameters and additional information supplied in the environment.</p>
<p>The following parameters are supported:</p>
<dl> 
<dt><b>path</b></dt> 
<dd>The path to the subprogram to execute.</dd>
</dl>
<p>Any additional parameters are supplied to the subprogram via environment variables, prefixed with <b>PRUNE_</b>. Additionally the following environment variables are set:</p>
<dl> 
<dt><b>PRUNE_DEVICE</b></dt> 
<dd>The name of the device containing the backup.</dd> 
<dt><b>PRUNE_HOST</b></dt> 
<dd>The name of the host.</dd> 
<dt><b>PRUNE_ONDEVICE</b></dt> 
<dd>The list of backups on the device, by timestamp. This list excludes any that have already been scheduled for pruning.</dd> 
<dt><b>PRUNE_TOTAL</b></dt> 
<dd>The total number of backups of this volume on any device. Note that it does not include backups on other devices that have just been selected for pruning by another call to the subprogram.</dd> 
<dt><b>PRUNE_VOLUME</b></dt> 
<dd>The name of the volume.</dd>
</dl>
<p>These environment variables all override any parameters with clashing names.</p>
<p>The output should be a list of backups to prune, one per line (in any order). Each line should contain the timestamp of the backup to prune (i.e. the same value as appeared in <b>PRUNE_ONDEVICE</b>), followed by a colon, followed by the reason that this backup is to be pruned.</p>
<p>As a convenience, if the argument to <b>prune-policy</b> starts with <b>/</b> then the <b>exec</b> policy is chosen with the policy name as the <b>path</b> parameter.</p> <h3>never</h3>
<p>This policy never deletes any backups.</p> <h2>HOOKS</h2>
<p>A hook is a command executed by <b>rsbackup</b> just before or just after some action. The command is passed directly to <b><a href="/docs/linux/man/3-execvp/">execvp</a></b>(3); to use a shell command, therefore, either wrap it in a script or invoke the shell with the <b>-c</b> option.</p>
<p>All hooks are run in <b>--dry-run</b> mode. Hook scripts must honor <b>RSBACKUP_ACT</b> which will be set to <b>false</b> in this mode and <b>true</b> otherwise.</p> <h3>Device Hooks</h3>
<p>Device hooks are executed (once) before doing anything that will access backup devices (even just to read them).</p>
<p>The following environment variables are set when a device hook is executed:</p>
<dl> 
<dt><b>RSBACKUP_ACT</b></dt> 
<dd>Set to <b>false</b> in <b>--dry-run</b> mode and <b>true</b> otherwise.</dd> 
<dt><b>RSBACKUP_DEVICES</b></dt> 
<dd>A space-separated list of known device names.</dd> 
<dt><b>RSBACKUP_HOOK</b></dt> 
<dd>The name of the hook (i.e. <b>pre-device-hook</b>, etc). This allows a single hook script to serve as the implementation for multiple hooks.</dd>
</dl>
<p>Device hooks used to be called access hooks.</p> <h3>Volume Hooks</h3>
<p>Pre-volume hooks are executed before all the backups of a volume, and post-volume hooks after all backups of the volume. Possible uses for volume hooks include snapshotting volumes or mounting volumes.</p>
<p>When a volume hook is executed, the environment variables listed in <b>ENVIRONMENT</b> below are set, along with the following:</p>
<dl> 
<dt><b>RSBACKUP_HOOK</b></dt> 
<dd>The name of the hook (i.e. <b>pre-volume-hook</b>, etc). This allows a single hook script to serve as the implementation for multiple hooks.</dd>
</dl>
<p>The exit status of the <b>pre-volume-hook</b> is interpreted as follows:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>The hook succeeded. The backup will be attempted.</dd> 
<dt><b>75</b></dt> 
<dd>The volume is temporarily unavailable. The backup will not be attempted, as if <b>check-file</b> or <b>check-mounted</b> had failed.</dd> 
<dt><i>anything else</i></dt> 
<dd>Something went wrong. The backup will be treated as failed, as if it had been attempted and <b>rsync</b> had failed.</dd>
</dl>
<p>See <b>rsbackup-snapshot-hook</b>(1) for a hook program that can be used to back up from Linux LVM snapshots.</p>
<p>Volume hooks used to be called backup hooks.</p> <h2>ENVIRONMENT</h2>
<p>When a hook or <b>rsync</b> are executed, the following environment variables are set:</p>
<dl> 
<dt><b>RSBACKUP_ACT</b></dt> 
<dd>Set to <b>false</b> in <b>--dry-run</b> mode and <b>true</b> otherwise.</dd> 
<dt><b>RSBACKUP_HOST</b></dt> 
<dd>The name of the host.</dd> 
<dt><b>RSBACKUP_GROUP</b></dt> 
<dd>The name of the concurrency group. See the <b>group</b> directive.</dd> 
<dt><b>RSBACKUP_SSH_HOSTNAME</b></dt> 
<dd>The SSH hostname of the host.</dd>
<dd>Recall that <b>rsbackup</b> treats the hostname <b>localhost</b> specially. If the hook also needs to do so then it must duplicate this logic.</dd></dl>
<dl> 
<dt><b>RSBACKUP_SSH_TARGET</b></dt> 
<dd>The SSH hostname and username combined for passing to <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1).</dd>
<dd>This will be <i>username</i><b>@</b><i>hostname</i> or just <i>hostname</i> depending on whether a SSH username was set.</dd></dl>
<dl> 
<dt><b>RSBACKUP_SSH_USERNAME</b></dt> 
<dd>The SSH username of the host. If no SSH username was set, this variable will not be set.</dd> 
<dt><b>RSBACKUP_VOLUME</b></dt> 
<dd>The name of the volume.</dd> 
<dt><b>RSBACKUP_VOLUME_PATH</b></dt> 
<dd>The path to the volume.</dd>
</dl> <h2>CONCURRENCY</h2>
<p>Any given device only gets used for one thing at a time; it will never happen that two backups, or two prunes, access the same device.</p>
<p>No concurrency group will ever have more than one backup made from it any a time. Normally a concurrency group is just a single host, but the <b>group</b> directive can be used to add multiple hosts to a single group (for instance, if they share physical hardware).</p>
<p>No two hooks will be executed concurrently, even if they apply to different concurrency groups and different devices. However, a hook may execute while a backup (for a different concurrency group and a different device) is executing.</p> <h2>NOTES</h2> <h3>Resource Control</h3>
<p>Large backup jobs can have unreasonable impacts on kernel memory, evicting applications and cache data by the gigabyte just for single-use copies of backup data.</p>
<p>On Linux this problem can be addressed with with the memory cgroup controller.</p>
<p>First, a slice is created on each host (both the back server and client machines):</p>

<pre>[Unit]
Description=Memory-bound slice for rsbackup
Before=slices.target
[Slice]
MemoryAccounting=true
MemoryHigh=128M
MemoryMax=256M
</pre><p>Second, <b>rsbackup</b> is run with a memory use limit:</p>

<pre>systemd-run --quiet --pipe --slice membound rsbackup --backup
</pre><p>If you are using the Debian cron job then this can be configured in <i>/etc/rsbackup/defaults</i>:</p>

<pre>nicely=&quot;systemd-run --quiet --pipe --slice membound&quot;
</pre><p>Finally, to control resource use on client machines, add the following to their <b>host</b> sections:</p>

<pre>rsync-remote &quot;systemd-run --quiet --pipe --slice membound rsync&quot;
</pre><p>See also: <b><a href="/docs/linux/man/1-systemd-run/">systemd-run</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/5-systemd-slice/">systemd.slice</a></b>(5), <b><a href="/docs/linux/man/5-systemd-resource-control/">systemd.resource-control</a></b>(5), <b>rsbackup.cron</b>(1).</p> <h3>macOS</h3>
<p>Apple's <b>rsync</b> does not have the --open-noatime option, and has a nonstandard option to enable backup of extended attributes.</p>
<p>For local backups you can configure <b>rsbackup</b> to backup extended attributes with a host-level directive:</p>

<pre>rsync-extra-options --extended-attributes
</pre><p>If backing up a macOS host from a host with a modern <b>rsync</b>, or vice versa, however, extended attributes and ACLs cannot be backed up at all. In that case the affected hosts must disable backup attribute and ACL backup as follows:</p>

<pre>rsync-extra-options
</pre><p>If an up-to-date <b>rsync</b> is used on macOS hosts, it can be left at the default.</p> <h3>Windows</h3>
<p><b>rsbackup</b> does not run on Windows. However, it may be used to back up Windows filesystems. In this case it can happen that the attributes in the Windows filesystem do not fit in the backup filesystem; if this happens you may see errors like this:</p>

<pre>rsync: rsync_xal_set: lsetxattr(&quot;&quot;/backup7/host/volume/2018-02-04/path/to/file&quot;&quot;,&quot;attrname&quot;) failed: No space left on device (28)
rsync error: some files/attrs were not transferred (see previous errors) (code 23) at main.c(1668) [generator=3.1.2]
</pre><p>In that case the affected volumes must disable attribute backup and ACL backup as follows:</p>

<pre>rsync-extra-options --open-noatime
</pre><h2>SEE ALSO</h2>
<p><b>rsbackup</b>(1), <b>rsbackup-graph</b>(1), <b>rsbackup.cron</b>(1), <b>rsbackup-mount</b>(1), <b>rsbackup-snapshot-hook</b>(1), <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), <b>rsbackup</b>(5)</p> <h2>AUTHOR</h2>
<p>Richard Kettlewell &lt;rjk@greenend.org.uk&gt;</p>
