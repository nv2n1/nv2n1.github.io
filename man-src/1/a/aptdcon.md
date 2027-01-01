---

title: "aptdcon(1)"
name: "aptdcon"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aptdcon/"
description: "aptdcon – command line client for aptdaemon"
---

<p>aptdcon – command line client for aptdaemon</p> <h2>SYNOPSIS</h2>
<pre><code>aptdcon [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>aptdcon</b> allows to perform package management tasks, e.g. installing or removing software, using aptdaemon. There isn't any need to be root to run this programme.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v, --version</dt> 
<dd>Show the version number of the aptdcon.</dd> 
<dt>-h, --help</dt> 
<dd>Show information about the usage of the command.</dd> 
<dt>-d, --debug</dt> 
<dd>Show additional information on the command line.</dd> 
<dt>-i, --install PACKAGES</dt> 
<dd>Install the list of PACKAGES. If you want to install more than one package you have to put the package names into quotation marks.</dd> 
<dt>--reinstall PACKAGES</dt> 
<dd>Reinstall the list of PACKAGES. If you want to reinstall more than one package you have to put the package names into quotation marks.</dd> 
<dt>-r, --remove PACKAGES</dt> 
<dd>Remove the list of PACKAGES. If you want to remove more than one package you have to put the package names into quotation marks.</dd> 
<dt>-p, --purge PACKAGES</dt> 
<dd>Purge the list of PACKAGES. If you want to purge more than one package you have to put the package names into quotation marks.</dd> 
<dt>-u, --upgrade PACKAGES</dt> 
<dd>Upgrade the list of PACKAGES. If you want to upgrade more than one package you have to put the package names into quotation marks.</dd> 
<dt>--upgrade-system</dt> 
<dd>Upgrade the whole system.</dd> 
<dt>--fix-install</dt> 
<dd>Try to complete a previously cancelled installation by calling &quot;dpkg --configure -a&quot;.</dd> 
<dt>--fix-depends</dt> 
<dd>Try to resolve unsatisified dependencies. Attention: Currently you don't get a confirmation of the changes, which makes this method quite dangerous since it could remove a lot of packages.</dd> 
<dt>--add-repository ´DEB_LINE´</dt> 
<dd>Allow to install software from the repository specified by the given DEB_LINE. You have to put quotation marks around the DEB_LINE since it normally contains spaces: <i>´deb http://ftp.de.debian.org/debian unstable main´</i></dd> 
<dt>--sources-file SOURCES_FILE</dt> 
<dd>Specify an alternative sources file to which the new repository should be written. SOURCES_FILE should be only the basename: <i>backports.list</i></dd> 
<dt>--hide-terminal</dt> 
<dd>Do not attach to the interactive terminal of the underlying dpkg call.</dd> 
<dt>--allow-unauthenticated</dt> 
<dd>Allow to install packages which are not from a trusted vendor.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command will install the package xterm and remove the package eterm in the same run:</p>
<p>$ aptdcon --install &quot;xterm&quot; --remove &quot;eterm&quot;</p>
<p>To handle more than one package the names have to be put into quotation marks. The following command will install xterm and eterm:</p>
<p>$ aptdcon --install &quot;xterm eterm&quot;</p>
<p>The following command will add the backport repository to the sources.list in a separate file <i>/etc/apt/sources.list.d/backports.list</i> :</p>
<p>$ aptdcon --sources-file backports.list \
<br/> --add-repostiry &quot;deb http://archive.backports.org/debian stable main&quot;</p> <h2>DIAGNOSTICS</h2>
<p>By default aptdaemon logs to the syslog facility AptDaemon. Furthermore you can use the -d option to get additional information on the command line.</p> <h2>HOMEPAGE</h2>
<p>https://launchpad.net/aptdaemon</p> <h2>BUGS</h2>
<p>You can report bugs at the Launchpad site of aptdaemon: https://bugs.launchpad.net/aptdaemon/+filebug</p> <h2>AUTHOR</h2>
<p>Sebastian Heinlein &lt;devel at glatzor dot de&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aptd/">aptd</a></b>(1), <b><a href="/docs/linux/man/7-org-debian-apt/">org.debian.apt</a></b>(7), <b><a href="/docs/linux/man/7-org-debian-apt-transaction/">org.debian.apt.transaction</a></b>(7)</p>
