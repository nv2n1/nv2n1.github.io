---

title: "lslogins(1)"
name: "lslogins"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lslogins/"
description: "lslogins – display information about known users in the system"
---

<p>lslogins – display information about known users in the system</p> <h2>SYNOPSIS</h2>
<pre><code>lslogins [options]
    [-s|-u[=UID]] [-g groups]
    [-l logins] [username]</code></pre><h2>DESCRIPTION</h2>
<p>Examine the wtmp and btmp logs, <i>/etc/shadow</i> (if necessary) and <i>/passwd</i> and output the desired data.</p>
<p>The optional argument <i>username</i> forces <b>lslogins</b> to print all available details about the specified user only. In this case the output format is different than in case of <b>-l</b> or <b>-g</b> and unknown is <i>username</i> reported as an error.</p>
<p>The default action is to list info about all the users in the system.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<p><b>-a</b>, <b>--acc-expiration</b></p>
<p>Display data about the date of last password change and the account expiration date (see <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) for more info). (Requires root privileges.)</p>
<p><b>--btmp-file</b> <i>path</i></p>
<p>Alternate path for btmp.</p>
<p><b>-c</b>, <b>--colon-separate</b></p>
<p>Separate info about each user with a colon instead of a newline.</p>
<p><b>-e</b>, <b>--export</b></p>
<p>Output data in the format of NAME=VALUE. See also option <b>--shell</b>.</p>
<p><b>-f</b>, <b>--failed</b></p>
<p>Display data about the users' last failed login attempts.</p>
<p><b>-G</b>, <b>--supp-groups</b></p>
<p>Show information about supplementary groups.</p>
<p><b>-g</b>, <b>--groups</b> <i>groups</i></p>
<p>Only show data of users belonging to <i>groups</i>. More than one group may be specified; the list has to be comma-separated. Unknown group names are ignored.</p><p>Note that the relation between user and group may be invisible for the primary group if the user is not explicitly specified as group member (e.g., in <i>/etc/group</i>). If the command <b>lslogins</b> scans for groups then it uses the groups database only, and the user database with primary GID is not used at all.</p> <p><b>-L</b>, <b>--last</b></p>
<p>Display data containing information about the users' last login sessions.</p>
<p><b>-l</b>, <b>--logins</b> <i>logins</i></p>
<p>Only show data of users with a login specified in <i>logins</i> (user names or user IDs). More than one login may be specified; the list has to be comma-separated. Unknown login names are ignored.</p>
<p><b>-n</b>, <b>--newline</b></p>
<p>Display each piece of information on a separate line.</p>
<p><b>--noheadings</b></p>
<p>Do not print a header line.</p>
<p><b>--notruncate</b></p>
<p>Don’t truncate output.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Specify which output columns to print. The default list of columns may be extended if <i>list</i> is specified in the format <i>+list</i>.</p>
<p><b>--output-all</b></p>
<p>Output all available columns. <b>--list-columns</b> to get a list of all supported columns.</p>
<p><b>-H</b>, <b>--list-columns</b></p>
<p>List the columns that can be specified with the <b>--output</b> option. Can be used with <b>--json</b> or <b>--raw</b> to get the list in a machine-readable format.</p>
<p><b>-p</b>, <b>--pwd</b></p>
<p>Display information related to login by password (see also <b>-afL</b>).</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>Raw output (no columnation).</p>
<p><b>-J</b>, <b>--json</b></p>
<p>JSON format output.</p>
<p><b>-s</b>, <b>--system-accs</b></p>
<p>Show system accounts. These are by default all accounts with a UID between 101 and 999 (inclusive), with the exception of either nobody or nfsnobody (UID 65534). This hardcoded default may be overridden by the parameters <b>SYS_UID_MIN</b> and <b>SYS_UID_MAX</b> in the file <i>/etc/login.defs</i>.</p>
<p><b>--time-format</b> <i>type</i></p>
<p>Display dates in short, full or iso format. The default is short, this time format is designed to be space efficient and human readable.</p>
<p><b>-u</b>, <b>--user-accs</b></p>
<p>Show user accounts. These are by default all accounts with a UID above 1000 (inclusive), with the exception of either nobody or nfsnobody (UID 65534). This hardcoded default may be overridden by the parameters <b>UID_MIN</b> and <b>UID_MAX</b> in the file <i>/etc/login.defs</i>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p>
<p><b>--wtmp-file</b> <i>path</i></p>
<p>Alternate path for wtmp.</p>
<p><b>--lastlog-file</b> <i>path</i></p>
<p>Alternate path for <b><a href="/docs/linux/man/8-lastlog/">lastlog</a></b>(8).</p>
<p><b>-y</b>, <b>--shell</b></p>
<p>The column name will be modified to contain only characters allowed for shell variable identifiers. This is usable, for example, with <b>--export</b>. Note that this feature has been automatically enabled for <b>--export</b> in version 2.37, but due to compatibility issues, now it’s necessary to request this behavior by <b>--shell</b>.</p>
<p><b>-Z</b>, <b>--context</b></p>
<p>Display the users' security context.</p>
<p><b>-z</b>, <b>--print0</b></p>
<p>Delimit user entries with a nul character, instead of a newline.</p> <h2>EXIT STATUS</h2>
<p>0</p>
<p>if OK,</p>
<p>1</p>
<p>if incorrect arguments specified,</p>
<p>2</p>
<p>if a serious error occurs (e.g., a corrupt log).</p> <h2>NOTES</h2>
<p>The default UID thresholds are read from <i>/etc/login.defs</i>.</p> <h3>Password status</h3>
<p>Multiple fields describe password status.</p>
<p><b>&quot;Password is locked&quot;</b></p>
<p>The password is prefixed by '!!', and the user cannot login although the password is set or empty. This is common for new accounts without a set password.</p>
<p><b>&quot;Password not required (empty)&quot;</b></p>
<p>The password is not set (hash is missing); this is common for locked system accounts. Not requiring a password does not mean the user can log-in without a password. It depends on the password &quot;lock&quot; status.</p>
<p><b>&quot;Login by password disabled&quot;</b></p>
<p>'yes' means that there is no valid password. The password hash is missing, or the hash method is unknown or contains invalid chars.</p> <h2>ENVIRONMENT</h2>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>HISTORY</h2>
<p>The <b>lslogins</b> utility is inspired by the <b>logins</b> utility, which first appeared in FreeBSD 4.10.</p> <h2>AUTHORS</h2>
<p><i>Ondrej Oprala</i> &lt;ooprala@redhat.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-group/">group</a></b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5), <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>lslogins</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
