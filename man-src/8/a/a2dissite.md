---
title: "a2dissite(8)"
name: "a2dissite"
section: "8"
letter: "a"
url: "/docs/linux/man/8-a2dissite/"
description: "a2ensite, a2dissite – enable or disable an apache2 site / virtual host"
---

<p>a2ensite, a2dissite – enable or disable an apache2 site / virtual host</p> <h2>SYNOPSIS</h2>
<p>a2ensite [-q|--quiet] [-m|--maintmode] [ site ]</p><p>a2dissite [-q|--quiet] [-m|--maintmode] [-p|--purge] [ site ]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>a2ensite</b> and <b>a2dissite</b> commands.</p>
<p><b>a2ensite</b> is a script that enables the specified site (which contains a &lt;VirtualHost&gt; block) within the <b>apache2</b> configuration. It does this by creating symlinks within <b>/etc/apache2/sites-enabled</b>. Likewise, <b>a2dissite</b> disables a site by removing those symlinks. It is not an error to enable a site which is already enabled, or to disable one which is already disabled.</p>
<p>Apache treats the very first virtual host enabled specially as every request not matching any actual directive is being redirected there. Thus it should be called <b>000-default</b> in order to sort before the remaining hosts to be loaded first.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Don't show informative messages.</dd> 
<dt><b>-m, --maintmode</b></dt> 
<dd>Enables the maintainer mode, that is the program invocation is effectuated automatically by a maintainer script. This switch should not be used by end users.</dd> 
<dt><b>-p, --purge</b></dt> 
<dd>When disabling a module, purge all traces of the module in the internal state data base.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>a2ensite</b> and <b>a2dissite</b> exit with status 0 if all <i>site</i>s are processed successfully, 1 if errors occur, 2 if an invalid option was used.</p> <h2>EXAMPLES</h2>
<p><b>a2dissite 000-default</b></p>
<p>Disables the <b>default</b> site.</p> <h2>ENVIRONMENT</h2>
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
<dt><b>/etc/apache2/sites-available</b></dt> 
<dd>Directory with files giving information on available sites.</dd> 
<dt><b>/etc/apache2/sites-enabled</b></dt> 
<dd>Directory with links to the files in <b>sites-available</b> for enabled sites.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apache2ctl/">apache2ctl</a></b>(8), <b><a href="/docs/linux/man/8-a2enmod/">a2enmod</a></b>(8), <b><a href="/docs/linux/man/8-a2dismod/">a2dismod</a></b>(8), <b><a href="/docs/linux/man/8-a2enconf/">a2enconf</a></b>(8), <b><a href="/docs/linux/man/8-a2disconf/">a2disconf</a></b>(8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Stefan Fritsch &lt;sf@debian.org&gt; (based on the a2enmod manual page by Daniel Stone &lt;daniel@sfarc.net&gt;) for the Debian GNU/Linux distribution.</p>
