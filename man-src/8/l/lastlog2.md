---
title: "lastlog2(8)"
name: "lastlog2"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lastlog2/"
description: "lastlog2 – displays date of last login for all users or a specific one"
---

<p>lastlog2 – displays date of last login for all users or a specific one</p> <h2>SYNOPSIS</h2>
<pre><code>lastlog2 [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>lastlog2</b> displays the content of the last-login database. The <i>login-name</i>, <i>last-login-time</i>, <i>tty</i> and <i>remote-host</i> will be printed. By default (no flags) all last-login entries are printed, in the order they were first written into the database.</p>
<p>If a user has never logged in, the message <b>**Never logged in**</b> is displayed in the last-login-time column.</p>
<p>Only the entries for the current users of the system are displayed. Other entries may exist for users that have meanwhile been deleted.</p>
<p>Compared to <b><a href="/docs/linux/man/8-lastlog/">lastlog</a></b>(8), this command is Y2038-safe, and uses SQLite3 instead of a sparse file to store the information.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--active</b></p>
<p>Do not print entries for users who have never logged in.</p>
<p><b>-b</b>, <b>--before</b> <i>days</i></p>
<p>Print only the last-login records older than <i>days</i>.</p>
<p><b>-C</b>, <b>--clear</b></p>
<p>Clear the last-login record of a user. This option can only be used together with <b>-u</b> (<b>--user</b>).</p>
<p><b>-d</b>, <b>--database</b> <i>file</i></p>
<p>Use <i>file</i> as <b>lastlog2</b> database.</p>
<p><b>-i</b>, <b>--import</b> <i>file</i></p>
<p>Import data from an old lastlog file named <i>file</i>. Existing entries in the lastlog2 database will be overwritten.</p>
<p><b>-r</b>, <b>--rename</b> <i>newname</i></p>
<p>Rename the user given with <b>-u</b> to this <i>newname</i>. This option can only be used together with <b>-u</b> (<b>--user</b>).</p>
<p><b>-s</b>, <b>--service</b></p>
<p>Display the PAM service used to login in the last column.</p>
<p><b>-S</b>, <b>--set</b></p>
<p>Set the last-login record of a user to the current time. This option can only be used together with <b>-u</b> (<b>--user</b>).</p>
<p><b>-t</b>, <b>--time</b> <i>days</i></p>
<p>Print only last-login records more recent than <i>days</i>.</p>
<p><b>-u</b>, <b>--user</b> <i>login</i></p>
<p>Print (or modify) the last-login record of the user <i>login</i>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>FILES</h2>
<p><b>/var/lib/lastlog/lastlog2.db</b></p>
<p>Lastlog2 logging database file</p> <h2>AUTHORS</h2>
<p>lastlog2 was written by Thorsten Kukuk for <b>liblastlog2</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>liblastlog2</b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>lastlog2</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
