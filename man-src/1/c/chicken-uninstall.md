---

title: "chicken-uninstall(1)"
name: "chicken-uninstall"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chicken-uninstall/"
description: "chicken-uninstall – uninstall extension library"
---

<p><code>chicken-uninstall</code> – uninstall extension library</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>chicken-uninstall</code></td> <td>[<var>OPTION ...</var>] [<var>NAME ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>chicken-uninstall</code> removes one or more already installed extension libraries for the CHICKEN Scheme system. <var>PATTERN</var> may be a regular expression naming multiple extensions or just an extension name.</p>
<p>The program accepts following arguments:</p>
<dl> 
<dt><code>-h</code>, <code>-help</code></dt> 
<dd>Show usage and exit.</dd> 
<dt><code>-version</code></dt> 
<dd>Show version and exit.</dd> 
<dt><code>-force</code></dt> 
<dd>Don't ask, just delete whatever matches.</dd> 
<dt><code>-match</code></dt> 
<dd>Treat <var>NAME</var> as a glob pattern.</dd> 
<dt><code>-s</code>, <code>-sudo</code></dt> 
<dd>Use external program to elevate privileges for deleting files. The program defaults to <a href="/docs/linux/man/8-sudo/">sudo</a>(8) but can be overridden with <code>SUDO</code> environment variable.</dd> 
<dt><code>-host</code></dt> 
<dd>When cross-compiling, only uninstall host extensions.</dd> 
<dt><code>-target</code></dt> 
<dd>When cross-compiling, only uninstall target extensions.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables change the behaviour of <code>chicken-uninstall</code>:</p>
<dl> 
<dt><code>CHICKEN_INSTALL_REPOSITORY</code></dt> 
<dd>The path where extension libraries are installed. Defaults to the package library path selected during configuration (usually /var/lib/chicken/&lt;binary-version&gt;).</dd> 
<dt><code>SUDO</code></dt> 
<dd>The command to execute when using <code>-s</code> flag in command. If not provided, defaults to <a href="/docs/linux/man/8-sudo/">sudo</a>(8).</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>chicken-uninstall</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chicken/">chicken</a>(1), <a href="/docs/linux/man/1-chicken-install/">chicken-install</a>(1), <a href="/docs/linux/man/1-chicken-status/">chicken-status</a>(1)</p>
<p>More information can be found in the <a href="http://wiki.call-cc.org/manual/index">CHICKEN User's Manual</a>.</p> <h2>AUTHORS</h2>
<p>The CHICKEN Team</p> <h2>BUGS</h2>
<p>Submit bug reports by e-mail to <a href="mailto:chicken-janitors@nongnu.org">chicken-janitors@nongnu.org</a></p>
