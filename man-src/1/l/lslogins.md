---

title: "lslogins(1)"
name: "lslogins"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lslogins/"
description: "lslogins – display information about known users in the system"
---

<p> lslogins &#8211; display information about known users in the system </p>
<h2>SYNOPSIS</h2>
<p> <code>lslogins</code> [options] [<code>-s</code>|<code>-u</code>[=<i>UID</i>]] [<code>-g</code> <i>groups</i>] [<code>-l</code> <i>logins</i>] [<i>username</i>]</p>
<h2>DESCRIPTION</h2>
<p> Examine the wtmp and btmp logs, <i>/etc/shadow</i> (if necessary) and <i>/passwd</i> and output the desired data. </p>
<p> The optional argument <i>username</i> forces <code>lslogins</code> to print all available details about the specified user only. In this case the output format is different than in case of <code>-l</code> or <code>-g</code> and unknown is <i>username</i> reported as an error. </p>
<p> The default action is to list info about all the users in the system.</p>
<h2>OPTIONS</h2>
<p> Mandatory arguments to long options are mandatory for short options too. </p>
<p> <code>-a</code>, <code>--acc-expiration</code></p>
<dl>
<dd> Display data about the date of last password change and the account expiration date (see <code><a href="/docs/linux/man/5-shadow/">shadow</a></code>(5) for more info). (Requires root privileges.)</dd></dl>
<p> <code>--btmp-file</code> <i>path</i></p>
<dl>
<dd> Alternate path for btmp.</dd></dl>
<p> <code>-c</code>, <code>--colon-separate</code></p>
<dl>
<dd> Separate info about each user with a colon instead of a newline.</dd></dl>
<p> <code>-e</code>, <code>--export</code></p>
<dl>
<dd> Output data in the format of NAME=VALUE.</dd></dl>
<p> <code>-f</code>, <code>--failed</code></p>
<dl>
<dd> Display data about the users&#8217; last failed login attempts.</dd></dl>
<p> <code>-G</code>, <code>--supp-groups</code></p>
<dl>
<dd> Show information about supplementary groups.</dd></dl>
<p> <code>-g</code>, <code>--groups</code>=<i>groups</i></p>
<dl>
<dd> Only show data of users belonging to <i>groups</i>. More than one group may be specified; the list has to be comma-separated. Unknown group names are ignored. </dd>
<p> Note that relation between user and group may be invisible for primary group if the user is not explicitly specify as group member (e.g., in <i>/etc/group</i>). If the command <code>lslogins</code> scans for groups than it uses groups database only, and user database with primary GID is not used at all.</dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Display help information and exit.</dd></dl>
<p> <code>-L</code>, <code>--last</code></p>
<dl>
<dd> Display data containing information about the users&#8217; last login sessions.</dd></dl>
<p> <code>-l</code>, <code>--logins</code>=<i>logins</i></p>
<dl>
<dd> Only show data of users with a login specified in <i>logins</i> (user names or user IDS). More than one login may be specified; the list has to be comma-separated. Unknown login names are ignored.</dd></dl>
<p> <code>-n</code>, <code>--newline</code></p>
<dl>
<dd> Display each piece of information on a separate line.</dd></dl>
<p> <code>--noheadings</code></p>
<dl>
<dd> Do not print a header line.</dd></dl>
<p> <code>--notruncate</code></p>
<dl>
<dd> Don&#8217;t truncate output.</dd></dl>
<p> <code>-o</code>, <code>--output</code> <i>list</i></p>
<dl>
<dd> Specify which output columns to print. The default list of columns may be extended if <i>list</i> is specified in the format <i>+list</i>.</dd></dl>
<p> <code>--output-all</code></p>
<dl>
<dd> Output all available columns. <code>--help</code> to get a list of all supported columns.</dd></dl>
<p> <code>-p</code>, <code>--pwd</code></p>
<dl>
<dd> Display information related to login by password (see also <code>-afL).</code></dd></dl>
<p> <code>-r</code>, <code>--raw</code></p>
<dl>
<dd> Raw output (no columnation).</dd></dl>
<p> <code>-s</code>, <code>--system-accs</code></p>
<dl>
<dd> Show system accounts. These are by default all accounts with a UID between 101 and 999 (inclusive), with the exception of either nobody or nfsnobody (UID 65534). This hardcoded default may be overwritten by parameters SYS_UID_MIN and SYS_UID_MAX in the file <i>/etc/login.defs</i>.</dd></dl>
<p> <code>--time-format</code> <i>type</i></p>
<dl>
<dd> Display dates in short, full or iso format. The default is short, this time format is designed to be space efficient and human readable.</dd></dl>
<p> <code>-u</code>, <code>--user-accs</code></p>
<dl>
<dd> Show user accounts. These are by default all accounts with UID above 1000 (inclusive), with the exception of either nobody or nfsnobody (UID 65534). This hardcoded default maybe overwritten by parameters UID_MIN and UID_MAX in the file <i>/etc/login.defs</i>.</dd></dl>
<p> <code>-V</code>, <code>--version</code></p>
<dl>
<dd> Display version information and exit.</dd></dl>
<p> <code>--wtmp-file</code> <i>path</i></p>
<dl>
<dd> Alternate path for wtmp.</dd></dl>
<p> <code>--lastlog</code> <i>path</i></p>
<dl>
<dd> Alternate path for <code><a href="/docs/linux/man/8-lastlog/">lastlog</a></code>(8).</dd></dl>
<p> <code>-Z</code>, <code>--context</code></p>
<dl>
<dd> Display the users&#8217; security context.</dd></dl>
<p> <code>-z</code>, <code>--print0</code></p>
<dl>
<dd> Delimit user entries with a nul character, instead of a newline.</dd></dl>
<h2>EXIT STATUS</h2>
<p> 0</p>
<dl>
<dd> if OK,</dd></dl>
<p> 1</p>
<dl>
<dd> if incorrect arguments specified,</dd></dl>
<p> 2</p>
<dl>
<dd> if a serious error occurs (e.g., a corrupt log).</dd></dl>
<h2>NOTES</h2>
<p> The default UID thresholds are read from <i>/etc/login.defs</i>.</p>
<h2>HISTORY</h2>
<p> The <code>lslogins</code> utility is inspired by the <code>logins</code> utility, which first appeared in FreeBSD 4.10.</p>
<h2>AUTHORS</h2>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/5-group/">group</a></code>(5), <code><a href="/docs/linux/man/5-passwd/">passwd</a></code>(5), <code><a href="/docs/linux/man/5-shadow/">shadow</a></code>(5), <code><a href="/docs/linux/man/5-utmp/">utmp</a></code>(5)</p>
<h2>REPORTING BUGS</h2>
<p> For bug reports, use the issue tracker at <i></i> &lt;<a rel="nofollow" href="https://github.com/karelzak/util-linux/issues">https://github.com/karelzak/util-linux/issues</a>&gt;.</p>
<h2>AVAILABILITY</h2>
<p> The <code>lslogins</code> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;<a rel="nofollow" href="https://www.kernel.org/pub/linux/utils/util-linux/">https://www.kernel.org/pub/linux/utils/util-linux/</a>&gt;. </p>
