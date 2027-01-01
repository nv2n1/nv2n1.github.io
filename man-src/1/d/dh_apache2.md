---
title: "dh_apache2(1)"
name: "dh_apache2"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_apache2/"
description: "dh_apache2 – register configuration snippets to the Apache web server"
---

<p>dh_apache2 – register configuration snippets to the Apache web server</p> <h2>SYNOPSIS</h2>
<pre><code>dh_apache2 [debhelper options] [--conditional=expression] [--error-handler=function] [-n|--noscripts]
[-e|--noenable] [-r|--restart]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_apache2</b> is a debhelper program that is responsible for correctly installing Apache2 configuration snippets and setting postinst, prerm and dependencies in Apache2 web server modules and web applications.</p>
<p>It supports the following configuration types</p>
<ul> <li>Apache2 modules</li> <li>Apache2 configuration snippets for web applications</li> <li>Apache2 sites</li>
</ul>
<p><b>dh_apache2</b> supports two modes: A limited auto-configuration heuristic or alternatively a configuration file driven approach. If a file named debian/package.apache2 exists, actual actions are determined by that file.</p> <h2>OPERATION MODES</h2>
<p><b>dh_apache2</b> can be used in two modes: A configuration file driven approach and a heuristic approach. The configuration driven mode is fully documented in the <b>FILES</b> section below. This mode is activated by supplying a <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) configuration file (e.g. debian/<i>package</i>.apache2).</p>
<p>The alternative is a heuristic mode, in which no files are installed through <b>dh_apache2</b>. Instead the helper will scan the package installation directory for recognized files and guess their purpose depending on their installation path in the file system. Use with caution.</p> <h2>INVOCATION</h2>
<p><b>dh_apache2</b> is not part of debhelper and might require information available in the apache2-dev package. Packages making use of <b>dh_apache2</b> should declare a build-dependency against the virtual <b>dh-apache2</b> package.</p>
<p><b>dh_apache2</b> supports both, called directly from a debian/rules file or as <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) addon. In the former case the helper should run after <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1) or their respective counter parts in local implementations at earliest. Alternatively it can be used as dh addon by invoking it with</p>

<pre>  %:
     dh $@ --with apache2
</pre> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.apache2</dt> 
 
<dt>debian/apache2</dt> 

</dl>
<p>Lists files to be registered with the Apache 2 HTTP server. The file is interpreted as line separated list of installation stanzas, where each entry consists of whitespace separated values conforming to the file semantics below.</p> <h3>FILE SEMANTICS</h3>
<p>Each line consists of a triple</p>
<p><i>type</i> <i>file</i> [<i>arguments</i>]</p>
<p>where the values are interpreted as follows:</p>
<p><i>type</i></p>
<p>Denotes the type of file to be installed. Recognized values are <b>conf</b> for Apache2 global configuration snippets, <b>site</b> for virtual host configurations and <b>mod</b> for Apache2 modules.</p>
<p><i>file</i></p>
<p>Is interpreted as existing file name within the source package. No path expansion is effectuated. Just like <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1), <b>dh_apache2</b> can not rename files.</p>
<p><i>arguments</i></p>
<p>Is inrerpreted as optional arguments if any, currently used by <b>conf</b> stanzas only</p> <h3>GLOBAL CONFIGURATION FILES</h3>
<p>Global configuration files (determined by the <b>conf</b> type) must have a <i>.conf</i> suffix and are installed to <i>/etc/apache2/conf-available</i>. Moreover, the configuration is activated in the maintainer script at installation time.</p>
<p>Such global configuration snippets are supposed to be used by web applications. Such stanzas accept an optional third <i>arguments</i> which is interpreted as dependency line of alternative web servers the package supports. See <i>EXAMPLES</i> below.</p>
<p><b>dh_apache2</b> will set dependencies in <b>${misc:Recommends}</b> accordingly when this type of configuration is found. Alternatives from the optional <i>argument</i> is incorporated into this dependency line.</p> <h3>SITE CONFIGURATION FILES</h3>
<p>Site configuration files (determined by the <b>site</b> type) must have a <i>.conf</i> suffix and are installed to <i>/etc/apache2/sites-available</i>. Moreover, the configuration is activated in the maintainer script at installation time.</p>
<p>Such global configuration snippets are supposed to be used by web applications and third party packages which install virtual host configurations. This type of configuration sets the same dependencies as configuration files.</p> <h3>MODULES</h3>
<p>Modules are handled specially and are determined by the <b>mod</b> type. Modules can either have a <i>.conf</i> or <i>.load</i> suffix. In that case the file is interpreted as module load file or module configuration file respectively and is nstalled to <i>/etc/apache2/mods-available</i>. If the file is ending with a <i>.so</i> suffix it is interpreted as actual module shared object and is installed to the Apache module directory. Moreover, if a <i>.load</i> file is installed the configuration is activated in the maintainer script at installation time.</p>
<p>A typical module configuration has two lines, one for the <i>.load</i> file, and one for the <i>.so</i> file, albeit the latter could be installed by upstream's makefile, too.</p>
<p><b>dh_apache2</b> will set dependencies in <b>${misc:Depends}</b> accordingly when this type of configuration is found.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--error-handler=</b><i>function</i></dt> 
<dd>Call the named shell <i>function</i> if running the maintainer script fails. The function should be provided in the <i>prerm</i> and <i>postinst</i> scripts, before the <b>#DEBHELPER#</b> token.</dd> 
<dt><b>--conditional</b>=<i>function</i></dt> 
<dd>Only execute maintainer scripts if the named shell <i>function</i> evaluates to a true value at installation time. This is useful to web applications which want to install Apache configuration files depending on a user input, for example if they interface to the user through <b><a href="/docs/linux/man/1-debconf/">debconf</a></b>(1). <p>The defaults is to always execute the scripts. The named function should be provided in the <i>prerm</i>, <i>postrm</i> and <i>postinst</i> scripts, before the <b>#DEBHELPER#</b> token.</p> </dd> 
<dt><b>--restart</b> <b>-r</b></dt> 
<dd>In maintainer scripts, do not try to reload the web server, but restart it. Otherwise the default action is used, which means global configuration and sites make the web server to be reloaded on success, modules are restarted.</dd> 
<dt><b>-e</b>, <b>--noenable</b></dt> 
<dd>Install maintainer scripts accordingly, but do not enable the scripts or configuration by default.</dd> 
<dt><b>-n</b>, <b>--noscripts</b></dt> 
<dd>Do not modify <i>postinst</i>/<i>postrm</i>/<i>prerm</i> maintainer scripts.</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>EXAMPLES</h2>
<p>The examples below lists valid entries for a debian/<i>package</i>.apache2 file. For example, the two lines below install a fictional <i>mod_foo</i> Apache module along a Debian specific <i>.load</i> file:</p>

<pre> mod src/foo/mod_foo.so
 mod debian/foo.load
</pre>
<p>The example below installs a fictional web application called phpmyfoo supplied in a package which also supports Lighttpd and nginx:</p>

<pre> conf debian/phpmyfoo.conf lighttpd (&gt;= 1.4.30) | nginx-full
</pre>
<p>Or, the same example again this time without support for other web servers:</p>

<pre> conf debian/phpmyfoo.conf
</pre>
<p>As a final example, install a module called <i>mod_foo</i> along with a site configuration for a fictional site configuration for the site <i>example.com</i>:</p>

<pre> mod  src/foo/mod_foo.so
 mod  debian/foo.load
 mod  debian/foo.conf
 site debian/example_com.conf
</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-apache2ctl/">apache2ctl</a>(8), a2query(8), <a href="/docs/linux/man/7-debhelper/">debhelper</a>(7), <a href="/docs/linux/man/1-dh/">dh</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual and dh_apache2 was written by Arno Toell &lt;debian@toell.net&gt;.</p>
