---
title: "a2dismod(8)"
name: "a2dismod"
section: "8"
letter: "a"
url: "/docs/linux/man/8-a2dismod/"
description: "a2enmod, a2dismod – enable or disable an apache2 module"
---

<p>a2enmod, a2dismod – enable or disable an apache2 module</p> <h2>SYNOPSIS</h2>
<p>a2enmod [-q|--quiet] [-m|--maintmode] [ module ]</p><p>a2dismod [-q|--quiet] [-f|--force] [-m|--maintmode] [-p|--purge] [ module ]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>a2enmod</b> and <b>a2dismod</b> commands.</p>
<p><b>a2enmod</b> is a script that enables the specified module within the <b>apache2</b> configuration. It does this by creating symlinks within <b>/etc/apache2/mods-enabled</b>. Likewise, <b>a2dismod</b> disables a module by removing those symlinks. It is not an error to enable a module which is already enabled, or to disable one which is already disabled.</p>
<p>Note that many modules have, in addition to a .load file, an associated .conf file. Enabling the module puts the configuration directives in the .conf file as directives into the main server context of <b>apache2.</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Don't show informative messages.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>When disabling a module, also cascade disables all modules that depends on it.</dd> 
<dt><b>-m, --maintmode</b></dt> 
<dd>Enables the maintainer mode, that is the program invocation is effectuated automatically by a maintainer script. This switch should not be used by end users.</dd> 
<dt><b>-p, --purge</b></dt> 
<dd>When disabling a module, purge all traces of the module in the internal state data base.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>a2enmod</b> and <b>a2dismod</b> exit with status 0 if all <i>module</i>s are processed successfully, 1 if errors occur, 2 if an invalid option was used.</p> <h2>EXAMPLES</h2>
<p><b>a2enmod imagemap</b>
<br/>
<b>a2dismod mime_magic</b></p>
<p>Enables the <b>mod_imagemap</b> module, and disables the <b>mod_mime_magic</b> module.</p> <h2>ENVIRONMENT</h2>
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
<dt><b>/etc/apache2/mods-available</b></dt> 
<dd>Directory with files giving information on available modules.</dd> 
<dt><b>/etc/apache2/mods-enabled</b></dt> 
<dd>Directory with links to the files in <b>mods-available</b> for enabled modules.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apache2ctl/">apache2ctl</a></b>(8), <b><a href="/docs/linux/man/8-a2enconf/">a2enconf</a></b>(8), <b><a href="/docs/linux/man/8-a2disconf/">a2disconf</a></b>(8), <b><a href="/docs/linux/man/8-a2ensite/">a2ensite</a></b>(8), <b><a href="/docs/linux/man/8-a2dissite/">a2dissite</a></b>(8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Stone &lt;daniel@sfarc.net&gt; for the Debian GNU/Linux distribution, as it is a Debian-specific script with the package.</p>
