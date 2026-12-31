---

title: "zeitgeist-daemon(1)"
name: "zeitgeist-daemon"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zeitgeist-daemon/"
description: "zeitgeist-daemon – D-Bus interface providing a log of activities"
---

<p>zeitgeist-daemon – D-Bus interface providing a log of activities</p>
 <h2>SYNOPSIS</h2>
<pre><code>zeitgeist-daemon [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>zeitgeist-daemon</b> is daemon providing an activity log. That is, it consists of a central database for events such as file usage, browser history, calendar entries, etc.</p>
<p>All this information is made available to external applications which communicate with <b>zeitgeist-daemon</b> over D-Bus. Interested applications can request information, insert new events or delete existing events.</p>
<p>Zeitgeist is also capable of establishing relationships between activities. Its purpose is enabling an activity-aware desktop with adaptive user interfaces.</p>
<p>By default, <b>zeitgeist-daemon</b> will also start the bundled logging application <b>zeitgeist-datahub</b>.</p>
 <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with options starting with two dashes (`--'). A summary of options is included below.</p>
<dl> 
<dt><b>--no-datahub</b></dt> 
<dd>Do not start <b>zeitgeist-datahub</b> together with this daemon.</dd> 
<dt><b>-r, --replace</b></dt> 
<dd>Replace any existing Zeitgeist instance if there is one already running. If this option isn't used, <b>zeitgeist-daemon</b> will refuse to start if another running instance is found.</dd> 
<dt><b>--log-level=<i>LOG_LEVEL</i></b></dt> 
<dd>Specifies how much information should be printed to the standard output. Possible values are: DEBUG, INFO, WARNING, ERROR, CRITICAL.</dd> 
<dt><b>--log-file=<i>LOG_FILE</i></b></dt> 
<dd>Specifies a file to which log output will be appended.</dd> 
<dt><b>-q, --quit</b></dt> 
<dd>Stop a currently running Zeitgeist instance and exit. This lets Zeitgeist finish any operation it may currently be doing.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Shows which version of Zeitgeist is being executed.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Shows a short help message listing all supported options.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>ZEITGEIST_DATA_PATH</b></dt> 
<dd>Overrides the directory where user data files are placed. The default value is that of XDG's data dir (usually ~/.local/share/zeitgeist).</dd> 
<dt><b>ZEITGEIST_DATABASE_PATH</b></dt> 
<dd>This variable lets you specify an override for the filename of the main database. The default value is $ZEITGEIST_DATA_PATH/activity.sqlite.</dd> 
<dt><b>ZEITGEIST_DATABASE_BACKUP_PATH</b></dt> 
<dd>This variable lets you specify an override for the filename of a possible database backup. The default value is $ZEITGEIST_DATA_PATH/activity.sqlite.bck.</dd> 
<dt><b>ZEITGEIST_DISABLED_EXTENSIONS</b></dt> 
<dd>This variable lets you specify comma separated list of extension names which shouldn't be loaded. The names are extracted from type names of the extensions, so to disable extension with type name ZeitgeistDataSourceRegistry, value of the variable should be DataSourceRegistry.  </dd>
</dl> <h2>SIGNALS</h2>
<p><i>SIGHUP</i>: zeitgeist-daemon will shut itself down in a clean way.</p>
<p>It is recommended that system updates of Zeitgeist send this signal to all running instances of zeitgeist-daemon. DBus activation will make sure the updated software is automatically restarted when needed.</p> <h2>EXIT CODES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Zeitgeist terminated normally.</dd> 
<dt><b>1</b></dt> 
<dd>An unspecified error occurred.</dd> 
<dt><b>10</b></dt> 
<dd>There is already a running Zeitgeist instance.</dd> 
<dt><b>21</b></dt> 
<dd>Could not access the database file.</dd> 
<dt><b>22</b></dt> 
<dd>The database file is locked.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>zeitgeist-datahub</b>, <b>gnome-activity-journal</b></p>
 <h2>BUGS</h2>
<p>Please report any bugs on https://gitlab.freedesktop.org/zeitgeist/zeitgeist/issues.</p>
 <h2>AUTHORS</h2>
<p>Please see the AUTHORS file bundled with this application for a complete list of contributors.</p>
 <h2>LICENSE</h2>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 2.1 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
