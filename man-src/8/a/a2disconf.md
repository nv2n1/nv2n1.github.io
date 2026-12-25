---
title: "a2disconf(8)"
name: "a2disconf"
section: "8"
letter: "a"
url: "/docs/linux/man/8-a2disconf/"
description: "a2enconf, a2disconf – enable or disable an apache2 configuration file"
---

<p>a2enconf, a2disconf – enable or disable an apache2 configuration file</p> <h2>SYNOPSIS</h2>
<p>a2enconf [-q|--quiet] [-m|--maintmode] [ configuration ]</p><p>a2disconf [-q|--quiet] [-m|--maintmode] [-p|--purge] [ configuration ]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>a2enconf</b> and <b>a2disconf</b> commands.</p>
<p><b>a2enconf</b> is a script that enables the specified configuration file within the <b>apache2</b> configuration. It does this by creating symlinks within <b>/etc/apache2/conf-enabled</b>. Likewise, <b>a2disconf</b> disables a specific configuration part by removing those symlinks. It is not an error to enable a configuration which is already enabled, or to disable one which is already disabled.</p>
<p>Note that many configuration file may have a dependency to specific modules. Unlike module dependencies, these are not resolved automatically. Configuration fragments stored in the conf-available directory are considered non-essential or being installed and manged by reverse dependencies (e.g. web scripts).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Don't show informative messages.</dd> 
<dt><b>-m, --maintmode</b></dt> 
<dd>Enables the maintainer mode, that is the program invocation is effectuated automatically by a maintainer script. This switch should not be used by end users.</dd> 
<dt><b>-p, --purge</b></dt> 
<dd>When disabling a module, purge all traces of the module in the internal state data base.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>a2enconf</b> and <b>a2disconf</b> exit with status 0 if all <i>configuration</i>s are processed successfully, 1 if errors occur, 2 if an invalid option was used.</p> <h2>EXAMPLES</h2>
<p><b>a2enconf security</b>
<br/>
<b>a2disconf charset</b></p>
<p>Enables Apache security directives stored in the <b>security</b> configuration files, and disables the <b>charset</b> configuration.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables may be specified.</p>

<dl> 
<dt><b>dir_suffix</b></dt> 
<dd>Distinguish different instances of apache2. Suffixes /etc/apache2 to build a new APACHE_CONFDIR</dd> 
<dt><b>APACHE_CONFDIR</b></dt> 
<dd>Override the entire configuraation directory (/etc/apache2$dir_suffix)</dd> 
<dt><b>APACHE_ENVVARS</b></dt> 
<dd>Override the default envvars file (/etc/apache2$dir_suffix/envvars)</dd> 
<dt><b>APACHE_{MODS,CONF,SITES}_AVAIL</b></dt> 
<dd>Override the path to the directory holding the available snippets for modules, configuration and sites.</dd> 
<dt><b>APACHE_{MODS,CONF,SITES}_ENABLED</b></dt> 
<dd>Override the path to the directory holding the enabled snippets for modules, configuration and sites. For example, in a multi-instance setup, you can set dir_suffix=-myinstance and override APACHE_MODS_AVAIL back to /etc/apache2/mods-available to have a single store of snippets for all instances</dd> 
<dt><b>APACHE_STATE_DIRECTORY</b></dt> 
<dd>Override the path to the state directory (/var/lib/apache2)</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/apache2/conf-available</b></dt> 
<dd>Directory with files giving information on available configuration files.</dd> 
<dt><b>/etc/apache2/conf-enabled</b></dt> 
<dd>Directory with links to the files in <b>conf-available</b> for enabled configuration files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apache2ctl/">apache2ctl</a></b>(8), <b><a href="/docs/linux/man/8-a2enmod/">a2enmod</a></b>(8), <b><a href="/docs/linux/man/8-a2dismod/">a2dismod</a></b>(8), <b><a href="/docs/linux/man/8-a2ensite/">a2ensite</a></b>(8), <b><a href="/docs/linux/man/8-a2dissite/">a2dissite</a></b>(8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Arno Toell &lt;debian@toell.net&gt; for the Debian GNU/Linux distribution, as it is a Debian-specific script with the package.</p>
