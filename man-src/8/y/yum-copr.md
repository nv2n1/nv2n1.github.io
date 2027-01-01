---
title: "yum-copr(8)"
name: "yum-copr"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yum-copr/"
description: "yum-copr – redirecting to DNF copr Plugin"
---

<p>yum-copr – redirecting to DNF copr Plugin</p>
<p>Work with Copr &amp; Playground repositories on the local system.</p> <ul> <li>The <b>copr</b> command is used to add or remove Copr repositories to the local system</li> <li>The <b>playground</b> is used to enable or disable the Playground repository</li>
</ul><h2>SYNOPSIS</h2>
<p>dnf copr [enable|disable|remove|list|search] &lt;parameters&gt;</p><p>dnf playground [enable|disable|upgrade]</p><h2>ARGUMENTS (COPR)</h2> <dl> 
<dt><b><b>enable name/project [chroot]</b></b></dt> 
<dd>Enable the <b>name/project</b> Copr repository with the optional <b>chroot</b>.</dd> 
<dt><b><b>disable name/project</b></b></dt> 
<dd>Disable the <b>name/project</b> Copr repository.</dd> 
<dt><b><b>remove name/project</b></b></dt> 
<dd>Remove the <b>name/project</b> Copr repository.</dd> 
<dt><b><b>list --installed</b></b></dt> 
<dd>List installed Copr repositories (default).</dd> 
<dt><b><b>list --enabled</b></b></dt> 
<dd>List enabled Copr repositories.</dd> 
<dt><b><b>list --disabled</b></b></dt> 
<dd>List disabled Copr repositories.</dd> 
<dt><b><b>list --available-by-user=name</b></b></dt> 
<dd>List available Copr repositories for a given <b>name</b>.</dd> 
<dt><b><b>search project</b></b></dt> 
<dd>Search for a given <b>project</b>.</dd> 
<dt><b><b>enable hub/name/project</b></b></dt> 
<dd>Enable the <b>name/project</b> Copr repository from the specified Copr <b>hub</b>, Hub is be specified either by its hostname (eg. <i>copr.fedorainfracloud.org</i>) or by an ID that’s defined in a configuration file.</dd>
</dl><h2>OPTIONS (COPR)</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>--hub Copr</b></b></dt> 
<dd>Specify a Copr hub to use. Default is the Fedora Copr: <b>https://copr.fedorainfracloud.org</b>.</dd>
</dl><h2>CONFIGURATION (COPR)</h2>
<p><b>/etc/dnf/plugins/copr.conf</b> <b>/etc/dnf/plugins/copr.d/</b> <b>/usr/share/dnf/plugins/copr.vendor.conf</b></p> <dl> 
<dt><b>Configuration file should contain a section for each hub, each section having <b>hostname</b></b></dt> 
<dd>(mandatory), <b>protocol</b> (default <b>https</b>) and <b>port</b> (default <b>443</b>) parameters.:</dd>
</dl> 
<pre>[fedora]
hostname = copr.fedorainfracloud.org
protocol = https
port = 443
</pre>
<p>There is also a vendor configuration that allows a vendor to specify the distro ID that copr should use by default. This is useful for vendors that want to use Copr for their own distro. The vendor configuration is in <b>/usr/share/dnf/plugins/copr.vendor.conf</b> (optional) or <b>/etc/dnf/plugins/copr.conf</b>:</p> 
<pre>[main]
distribution = fedora
releasever = 37
</pre>
<h2>ARGUMENTS (PLAYGROUND)</h2> <dl> 
<dt><b><b>enable</b></b></dt> 
<dd>Enable the Playground repository.</dd> 
<dt><b><b>disable</b></b></dt> 
<dd>Disable the Playground repository.</dd> 
<dt><b><b>upgrade</b></b></dt> 
<dd>Upgrade the Playground repository settings (same as <b>disable</b> and then <b>enable</b>).</dd>
</dl><h2>OPTIONS (PLAYGROUND)</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <h2>EXAMPLES</h2> <dl> 
<dt><b><b>copr enable rhscl/perl516 epel-6-x86_64</b></b></dt> 
<dd>Enable the <b>rhscl/perl516</b> Copr repository, using the <b>epel-6-x86_64</b> chroot.</dd> 
<dt><b><b>copr disable rhscl/perl516</b></b></dt> 
<dd>Disable the <b>rhscl/perl516</b> Copr repository</dd> 
<dt><b><b>copr list --available-by-user=rita</b></b></dt> 
<dd>List available Copr projects for user <b>rita</b>.</dd> 
<dt><b><b>copr search tests</b></b></dt> 
<dd>Search for Copr projects named <b>tests</b>.</dd>
</dl><h2>KNOWN ISSUES</h2>
<p>Copr plugin does not respect <i>-4</i> and <i>-6</i> options of <i>dnf</i> command when enabling a Copr respository. Users are advised to configure a global address preference in /etc/gai.conf.</p> <h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
