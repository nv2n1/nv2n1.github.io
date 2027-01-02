---
title: "install_packages(8)"
name: "install_packages"
section: "8"
letter: "i"
url: "/docs/linux/man/8-install_packages/"
description: "install_packages – install FAI configured packages"
---

<p>install_packages – install FAI configured packages</p> <h2>SYNOPSIS</h2>
<pre><code>install_packages</code></pre><h2>DESCRIPTION</h2>
<p>This command is only called internally by FAI and not directly by the user.</p>
<p>install_packages is a Perl script written for FAI to selectively install, hold, remove, or purge packages or tasks. Its function is to parse the package_config files based on the class definitions of the client. For example, if the client belonged to the SMTPSERVER class, install_packages would parse ../package_config/SMTPSERVER for instructions on what packages to install, hold, remove, or purge.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Check the list of packages if they are known, then exit. This only works for deb packages.</dd> 
<dt><b>-d</b></dt> 
<dd>Only download packages instead of installing them. Variable $aptoptions must be set.</dd> 
<dt><b>-h</b></dt> 
<dd>Show help, version and summary of options.</dd> 
<dt><b>-G</b></dt> 
<dd>Generic mode. Use when install_packages is called by fai-mirror (using -IG) to create a generic package mirror for different combinations of the class list. This option ignores the logical not operator on PACKAGES lines and ignores package with suffix - (like packagename-) and only makes sense in download mode.</dd> 
<dt><b>-H</b></dt> 
<dd>Show list of all available commands for the file in package_config.</dd> 
<dt><b>-l</b></dt> 
<dd>Print only the list of all packages that would be installed, then exit.</dd> 
<dt><b>-L</b></dt> 
<dd>Print the list of all packages with version number that would be installed, then exit.</dd> 
<dt><b>-m MAX</b></dt> 
<dd>Install only MAX packages at a time. Same as setting the shell environment variable MAXPACKAGES.</dd> 
<dt><b>-n </b></dt> 
<dd>Dry run. Do not execute installation commands, just print them.</dd> 
<dt><b>-N</b></dt> 
<dd>Do not check package names whether they are valid and remove unknown packages from the list. You can also set the variable FAI_DISABLE_PACKAGE_NAME_CHECK to 1.</dd> 
<dt><b>-P</b></dt> 
<dd>Print the URIs of all packages that needs download. Only usefull when also using -d.</dd> 
<dt><b>-p </b><i>DIRECTORY</i></dt> 
<dd>Read the configuration files from DIRECTORY instead of $FAI/packages_config.</dd> 
<dt><b>-s</b></dt> 
<dd>Download source of binary packages that are installed. Currently supported only for apt-get/aptitude based installations.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.   </dd>
</dl> <h2>NOTES</h2>
<p>install_packages expects to find the FAI_ROOT directory, the location of class definitions, package configurations, and custom install scripts, somewhere in the filesystem.</p> <h2>SEE ALSO</h2>
<p><i>apt</i>(1), <i>aptitude</i>(8), <i><a href="/docs/linux/man/8-apt-get/">apt-get</a></i>(8), <i>dpkg</i>(8), <i>tasksel</i>(1)</p>
<p>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use install_packages. The FAI homepage is https://fai-project.org.</p> <h2>FILES</h2>

<dl> 
<dt><i>/srv/fai/config/package_config/</i></dt> 
<dd>The FAI package configuration directory.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
