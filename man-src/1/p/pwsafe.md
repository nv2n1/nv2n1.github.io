---

title: "pwsafe(1)"
name: "pwsafe"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwsafe/"
description: "pwsafe – Secure Password Manager"
---

<p>pwsafe – Secure Password Manager</p> <h2>SYNOPSIS</h2>
<pre><code>pwsafe [-g config-file ] [-u user ] [ -h host ] [-r] [ database ]
pwsafe -v database
pwsafe [-e|-d] file
pwsafe [-c|-s|-m]</code></pre><h2>DESCRIPTION</h2>
<p><b>pwsafe</b> manages your passwords in a convenient yet secure manner.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-g</dt> 
<dd><i>config-file</i> This will cause the specified config-file to be used for loading and storing preferences, instead of the default pwsafe.cfg (see <b>FILES</b> ).</dd> 
<dt>-u</dt> 
<dd><i>user</i> This will cause the application to read and write preferences under the specified <i>user</i> instead of under the login name.</dd> 
<dt>-h</dt> 
<dd><i>host</i> This will cause the application to read and write preferences under the specified <i>host</i> , instead of under the machine's name.</dd> 
<dt>-r</dt> 
<dd><i>[database]</i> This will open the specified database in read-only mode. If a database is not specified, then the application will prompt the user for a database, which will be opened in read-only mode.</dd> 
<dt>-v</dt> 
<dd><i>database</i> This will validate the database after the correct passphrase is entered, correcting internal inconsistencies as necessary. Mostly useful when working with databases written by other applications.</dd> 
<dt>-c</dt> 
<dd>This will start the application closed, that is, with no database, and without the initial opening dialog (To access a database, use the File menu).</dd> 
<dt>-s</dt> 
<dd>This will start the application &quot;silently&quot;, that is, minimized and with no database (unless one is specified). When the application is unminimized, the user is presented with the opening dialog box. <b>Note:</b> This implicitly puts the application in the system tray.</dd> 
<dt>-m</dt> 
<dd>This is the same as the <b>-c</b> option, with the addition that the application is started as minimized.</dd>
</dl> <h2>FILES</h2>
<p><i>~/.pwsafe/pwsafe.cfg</i></p>
<p>The application's preference file. Note that all security-related preferences are stored as part of the password database. This file only stores preferences pertaining to appearance, such as last size &amp; location of the application's window, last files opened, etc.</p><p><i>~/.pwsafe/pwsafe.psafe3</i></p><p>The user's default password database. A different database may be specified via command line, the initial dialog box or the File-&gt;Open menu.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PWS_PREFSDIR</dt> 
<dd>If set, <b>pwsafe</b> will look for the preference file in this directory rather than in <i>~/.pwsafe.</i></dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>pwsafe</b> Will issue error messages if the database is damaged. If this occurs, invoking <b>pwsafe</b> with the <b>-v</b> option may help.</p> <h2>BUGS</h2>
<p>The <b>-s</b> , <b>-c</b> and <b>-m</b> options are currently unimplemented.</p> <h2>AUTHOR</h2>
<p>Rony Shapiro &lt;ronys at sf dot net&gt;</p>
