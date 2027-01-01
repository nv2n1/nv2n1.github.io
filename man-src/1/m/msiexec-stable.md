---

title: "msiexec-stable(1)"
name: "msiexec-stable"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msiexec-stable/"
description: "msiexec – Wine MSI Installer"
---

<p>msiexec – Wine MSI Installer</p> <h2>SYNOPSIS</h2>
<pre><code>msiexec command {required parameter} [optional parameter]...</code></pre><h2>DESCRIPTION</h2>
<p><b>msiexec</b> is the Wine MSI installer, which is command line compatible with its Microsoft Windows counterpart.</p> <h2>INSTALL OPTIONS</h2>
<dl> 
<dt><b>/i </b>{<i>package</i>|<i>productcode</i>} [<i>property</i>=<i>foobar</i>]</dt> 
<dd>Install {package|productcode} with property=foobar.</dd> 
<dt><b>/a </b>{<i>package</i>|<i>productcode</i>} [<i>property</i>=<i>foobar</i>]</dt> 
<dd>Install {package|productcode} in administrator (network) mode.</dd> 
<dt><b>/x </b>{<i>package</i>|<i>productcode</i>} [<i>property</i>=<i>foobar</i>]</dt> 
<dd>Uninstall {package|productcode} with property=foobar.</dd> 
<dt><b>/uninstall </b>{<i>package</i>|<i>productcode</i>} [<i>property</i>=<i>foobar</i>]</dt> 
<dd>Same as <b>/x</b>.</dd>
</dl> <h2>REPAIR OPTIONS</h2>
<dl> 
<dt><b>/f</b> [<b>p</b>|<b>o</b>|<b>e</b>|<b>d</b>|<b>c</b>|<b>a</b>|<b>u</b>|<b>m</b>|<b>s</b>|<b>v</b>] {<i>package</i>|<i>productcode</i>}</dt> 
<dd>Repair an installation. Default options are 'omus'</dd> 
<dt><b>p</b></dt> 
<dd>Reinstall the file if it is missing.</dd> 
<dt><b>o</b></dt> 
<dd>Reinstall the file if it is missing or if any older version is installed.</dd> 
<dt><b>e</b></dt> 
<dd>Reinstall the file if it is missing, or if the installed version is equal or older.</dd> 
<dt><b>d</b></dt> 
<dd>Reinstall the file if it is missing or a different version is installed.</dd> 
<dt><b>c</b></dt> 
<dd>Reinstall the file if it is missing or the checksum does not match.</dd> 
<dt><b>a</b></dt> 
<dd>Reinstall all files.</dd> 
<dt><b>u</b></dt> 
<dd>Rewrite all required user registry entries.</dd> 
<dt><b>m</b></dt> 
<dd>Rewrite all required machine registry entries.</dd> 
<dt><b>s</b></dt> 
<dd>Overwrite any conflicting shortcuts.</dd> 
<dt><b>v</b></dt> 
<dd>Recache the local installation package from the source installation package.</dd>
</dl> <h2>PATCHING</h2>
<dl> 
<dt><b>/p </b>{<i>patch</i>} [<i>property</i>=<i>foobar</i>]</dt> 
<dd>Apply <i>patch</i>. This should not be used with any of the above options.</dd>
</dl> <h2>UI CONTROL</h2>
<dl> 
<dt><b>/q</b>[<b>n</b>|<b>b</b>|<b>r</b>|<b>f</b>]</dt> 
<dd>These options allow changing the behavior of the UI when installing MSI packages.</dd> 
<dt><b>/q</b></dt> 
<dd>Show no UI.</dd> 
<dt><b>/qn</b></dt> 
<dd>Same as <b>/q</b>.</dd> 
<dt><b>/qb</b></dt> 
<dd>Show a basic UI.</dd> 
<dt><b>/qr</b></dt> 
<dd>Shows a reduced user UI.</dd> 
<dt><b>/qf</b></dt> 
<dd>Shows a full UI.</dd>
</dl> <h2>LOGGING</h2>
<dl> 
<dt><b>/l</b>[<b>*</b>][<b>i</b>|<b>w</b>|<b>e</b>|<b>a</b>|<b>r</b>|<b>u</b>|<b>c</b>|<b>m</b>|<b>o</b>|<b>p</b>|<b>v</b>][<b>+</b>|<b>!</b>] {<i>logfile</i>}</dt> 
<dd>Enable logging to <i>logfile</i>. Defaults are 'iwearmo'.</dd> 
<dt><b>*</b></dt> 
<dd>Enable all logging options except 'v' and 'x'.</dd> 
<dt><b>i</b></dt> 
<dd>Log status messages.</dd> 
<dt><b>w</b></dt> 
<dd>Log nonfatal warnings.</dd> 
<dt><b>e</b></dt> 
<dd>Log all error messages.</dd> 
<dt><b>a</b></dt> 
<dd>Log start of actions.</dd> 
<dt><b>r</b></dt> 
<dd>Log action specific records.</dd> 
<dt><b>u</b></dt> 
<dd>Log user requests.</dd> 
<dt><b>c</b></dt> 
<dd>Log initial UI parameters.</dd> 
<dt><b>m</b></dt> 
<dd>Log out of memory errors.</dd> 
<dt><b>o</b></dt> 
<dd>Log out of diskspace messages.</dd> 
<dt><b>p </b></dt> 
<dd>Log terminal properties.</dd> 
<dt><b>v </b></dt> 
<dd>Verbose logging.</dd> 
<dt><b>x </b></dt> 
<dd>Log extra debugging messages.</dd> 
<dt><b>+ </b></dt> 
<dd>Append logging to existing file.</dd> 
<dt><b>! </b></dt> 
<dd>Flush each line to log.</dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>/h</b></dt> 
<dd>Show help.</dd> 
<dt><b>/j</b>[<b>u</b>|<b>m</b>] {<i>package</i>|<i>productcode</i>} [<b>/t </b><i>transform</i>] [<b>/g </b><i>languageid</i>]</dt> 
<dd>Advertise <i>package</i> optionally with <b>/t </b><i>transform</i> and <b>/g </b><i>languageid</i>.</dd> 
<dt><b>/y</b></dt> 
<dd>Register MSI service.</dd> 
<dt><b>/z</b></dt> 
<dd>Unregister MSI service.</dd> 
<dt><b>/?</b></dt> 
<dd>Same as <b>/h</b>.  </dd>
</dl> <h2>BUGS</h2>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AVAILABILITY</h2>
<p><b>msiexec</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>
