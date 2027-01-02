---
title: "ubuntu-dev-tools(5)"
name: "ubuntu-dev-tools"
section: "5"
letter: "u"
url: "/docs/linux/man/5-ubuntu-dev-tools/"
description: "ubuntu-dev-tools – Configuration for the ubuntu-dev-tools package."
---

<p>ubuntu-dev-tools – Configuration for the ubuntu-dev-tools package.</p>
 <h2>DESCRIPTION</h2>
<p>The <b>ubuntu-dev-tools</b> package is similar in scope to the <b>devscripts</b>(1) package, providing a collection of scripts which may be of use to Ubuntu and Debian developers or others wishing to build Debian packages.</p>
<p>Some of these scripts have options which may be configured on a system-wide and per-user basis. These options are configured in <b><a href="/docs/linux/man/5-devscripts-conf/">devscripts.conf</a></b>(5).</p>
<p>All variables are described in the script's manpages. Package-wide variables begin with &quot;<i>UBUNTUTOOLS</i>&quot; and are listed below.</p>
<p>Every script which reads the configuration files can be forced to ignore them by using the <b>--no-conf</b> command-line option.</p>
 <h2>ENVIRONMENT</h2>
<p>All <b>ubuntu-dev-tools</b> configuration variables can be set (and overridden) by setting them in the environment (unlike <b>devscripts</b>).</p>
<p>In addition, several scripts use the following environment variables:</p>

<dl> 
<dt><b>UBUMAIL</b></dt> 
<dd>Overrides <b>DEBEMAIL</b> and <b>DEBFULLNAME</b> when the target is clearly Ubuntu. Can either contain an e-mail address or <b>Full Name</b> <b>&lt;email@example.org&gt;</b>.  </dd> 
<dt><b>DEBEMAIL</b>, <b>DEBFULLNAME</b></dt> 
<dd>As in <b>devscripts</b>(1).  </dd>
</dl> <h2>PACKAGE-WIDE VARIABLES</h2>
<p>The currently recognised package-wide variables are:</p>
<dl> 
<dt><b>UBUNTUTOOLS_BUILDER</b></dt> 
<dd>This specifies the preferred test-builder, one of <b>pbuilder</b> (default), <b>sbuild</b>, <b>pbuilder-dist</b>.</dd> 
<dt><b>UBUNTUTOOLS_DEBIAN_MIRROR</b></dt> 
<dd>The preferred Debian archive mirror. Should be of the form <b>http://ftp.debian.org/debian</b> (no trailing slash). If not specified, the master will be used.</dd> 
<dt><b>UBUNTUTOOLS_DEBSEC_MIRROR</b></dt> 
<dd>The preferred Debian security archive mirror. Should be of the form <b>http://security.debian.org</b> (no trailing slash). If not specified, the master will be used.</dd> 
<dt><b>UBUNTUTOOLS_UBUNTU_MIRROR</b></dt> 
<dd>The preferred Ubuntu archive mirror. Should be of the form <b>http://archive.ubuntu.com/ubuntu</b> (no trailing slash). If not specified, the master will be used.</dd> 
<dt><b>UBUNTUTOOLS_UBUNTU_PORTS_MIRROR</b></dt> 
<dd>The preferred Ubuntu archive mirror. Should be of the form <b>http://ports.ubuntu.com</b> (no trailing slash). If not specified, the master will be used.</dd> 
<dt><b>UBUNTUTOOLS_LPINSTANCE</b></dt> 
<dd>The launchpad instance to communicate with. e.g. <b>production</b> (default) or <b>staging</b>.</dd> 
<dt><b>UBUNTUTOOLS_MIRROR_FALLBACK</b></dt> 
<dd>Whether or not to fall-back to the master archive mirror. This is usually the desired behaviour, as mirrors can lag the masters. If on a private network with only a local mirror, you may want to set this to <b>no</b>. One of <b>yes</b> (default) or <b>no</b>.</dd> 
<dt><b>UBUNTUTOOLS_UPDATE_BUILDER</b></dt> 
<dd>Whether or not to update the test-builder before each test build. One of <b>yes</b> or <b>no</b> (default).</dd> 
<dt><b>UBUNTUTOOLS_WORKDIR</b></dt> 
<dd>The directory to use for preparing source packages etc. When unset, defaults to a directory in <i>/tmp/</i> named after the script.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>devscripts</b>(1), <b><a href="/docs/linux/man/5-devscripts-conf/">devscripts.conf</a></b>(5)</p>
 <h2>AUTHORS</h2>
<p>This manpage was written by Stefano Rivera &lt;stefanor@ubuntu.com&gt;.</p>
