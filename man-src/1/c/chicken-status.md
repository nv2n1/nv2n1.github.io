---

title: "chicken-status(1)"
name: "chicken-status"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chicken-status/"
description: "chicken-status – list information about installed libraries"
---

<p><code>chicken-status</code> – list information about installed libraries</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>chicken-status</code></td> <td>[OPTION ...] <var>NAME ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>chicken-status</code> lists information about installed CHICKEN Scheme extension libraries.</p>
<p>If <var>NAME</var> is given, information is limited to the specified extension(s). Otherwise, all extensions are shown.</p>
<p>The program accepts following arguments:</p>
<dl> 
<dt><code>-h</code>, <code>-help</code></dt> 
<dd>Show usage and exit.</dd> 
<dt><code>-version</code></dt> 
<dd>Show version and exit.</dd> 
<dt><code>-c</code>, <code>-components</code></dt> 
<dd>List installed components.</dd> 
<dt><code>-f</code>, <code>-files</code></dt> 
<dd>List installed files.</dd> 
<dt><code>-list</code></dt> 
<dd>List installed egg versions in a format suitable for use with <a href="/docs/linux/man/1-chicken-install/">chicken-install</a>(1)'s <code>-override</code> or <code>-from-list</code> options.</dd> 
<dt><code>-match</code></dt> 
<dd>Treat <var>NAME</var> as a glob pattern.</dd> 
<dt><code>-host</code></dt> 
<dd>When cross-compiling, only show host extensions.</dd> 
<dt><code>-target</code></dt> 
<dd>When cross-compiling, only show target extensions. “override” format.</dd> 
<dt><code>-cached</code></dt> 
<dd>List eggs that are currently cached.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables change the behaviour of <code>chicken-status</code>:</p>
<dl> 
<dt><code>CHICKEN_INSTALL_REPOSITORY</code></dt> 
<dd>The path where extension libraries are installed. Defaults to the package library path selected during configuration (usually /var/lib/chicken/&lt;binary-version&gt;).</dd> 
<dt><code>CHICKEN_REPOSITORY_PATH</code></dt> 
<dd>One or more directories holding extension libraries. Defaults to the installation repository.</dd> 
<dt><code>CHICKEN_EGG_CACHE</code></dt> 
<dd>Location where eggs are retrieved and built.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XDG_CACHE_HOME/chicken-install/</dt> 
<dd>Default directory for cached eggs. ( <code>$XDG_CACHE_HOME</code> defaults to $HOME/.cache )</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>chicken-status</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chicken/">chicken</a>(1), <a href="/docs/linux/man/1-chicken-install/">chicken-install</a>(1), <a href="/docs/linux/man/1-chicken-uninstall/">chicken-uninstall</a>(1)</p>
<p>More information can be found in the <a href="http://wiki.call-cc.org/manual/index">CHICKEN User's Manual</a>.</p> <h2>AUTHORS</h2>
<p>The CHICKEN Team</p> <h2>BUGS</h2>
<p>Submit bug reports by e-mail to <a href="mailto:chicken-janitors@nongnu.org">chicken-janitors@nongnu.org</a></p>
