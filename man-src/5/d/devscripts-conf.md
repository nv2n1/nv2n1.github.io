---
title: "devscripts.conf(5)"
name: "devscripts-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-devscripts-conf/"
description: "devscripts.conf – configuration file for the devscripts package"
---

<p>devscripts.conf – configuration file for the devscripts package</p> <h2>DESCRIPTION</h2>
<p>The <b>devscripts</b> package provides a collection of scripts which may be of use to Debian developers and others wishing to build Debian packages. Many of these have options which can be configured on a system-wide and per-user basis.</p>
<p>Every script in the <b>devscripts</b> package which makes use of values from these configuration files describes the specific settings recognised in its own manpage. (For a list of the scripts, either see <i>/usr/share/doc/devscripts/README.gz</i> or look at the output of <i>dpkg -L devscripts | grep /usr/bin</i>.)</p>
<p>The two configuration files are <i>/etc/devscripts.conf</i> for system-wide defaults and <i>~/.devscripts</i> for per-user settings. They are written with <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) syntax, but should only have comments and simple variable assignments in them; they are both sourced (if present) by many of the <b>devscripts</b> scripts. Variables corresponding to simple switches should have one of the values <i>yes</i> and <i>no</i>; any other setting is regarded as equivalent to the default setting.</p>
<p>All variable names are written in uppercase, and begin with the script name. Package-wide variables begin with &quot;DEVSCRIPTS&quot;, and are listed below, as well as in the relevant manpages.</p>
<p>For a list of all of the available options variables, along with their default settings, see the example configuration file <i>/usr/share/doc/devscripts/devscripts.conf.ex</i>. This is copied to <i>/etc/devscripts.conf</i> when the <b>devscripts</b> package is first installed. Information about configuration options introduced in newer versions of the package will be appended to <i>/etc/devscripts.conf</i> when the package is upgraded.</p>
<p>Every script which reads the configuration files can be forced to ignore them by using <b>--no-conf</b> as the <i>first</i> command-line option.</p> <h2>PACKAGE-WIDE VARIABLES</h2>
<p>The currently recognised package-wide variables are:</p>
<dl> 
<dt><b>DEVSCRIPTS_CHECK_DIRNAME_LEVEL</b>, <b>DEVSCRIPTS_CHECK_DIRNAME_REGEX</b></dt> 
<dd>These variables control scripts which change directory to find a <i>debian/changelog</i> file or suchlike, and some other miscellaneous cases. In order to prevent unwanted, even possibly dangerous, behaviour, these variables control when actions will be performed. The scripts which currently make use of these variables are: <b>debc</b>, <b>debchange</b>/<b>dch</b>, <b>debclean</b>, <b>debi</b>, <b>debrelease</b>, <b>debuild</b> and <b>uscan</b>, but this list may change with time (and I may not remember to update this manpage). Please see the manpages of individual scripts for details of the specific behaviour for each script.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>devscripts</b>(1) and <i>/usr/share/doc/devscripts/README.gz.</i></p> <h2>AUTHOR</h2>
<p>This manpage was written for the <b>devscripts</b> package by the package maintainer Julian Gilbey &lt;jdg@debian.org&gt;.</p>
