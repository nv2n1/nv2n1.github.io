---

title: "yumdownloader(1)"
name: "yumdownloader"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yumdownloader/"
description: "yumdownloader – redirecting to DNF download Plugin"
---

<p>yumdownloader – redirecting to DNF download Plugin</p>
<p>Download binary or source packages.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf download [options] &lt;pkg-spec&gt;...</code></pre><h2>ARGUMENTS</h2> <dl> 
<dt><b><b>&lt;pkg-spec&gt;</b></b></dt> 
<dd>Package specification for the package to download. Local RPMs can be specified as well. This is useful with the <b>--source</b> option or if you want to download the same RPM again.</dd>
</dl><h2>OPTIONS</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>--help-cmd</b></b></dt> 
<dd>Show this help.</dd> 
<dt><b><b>--arch &lt;arch&gt;[,&lt;arch&gt;...]</b></b></dt> 
<dd>Limit the query to packages of given architectures (default is all compatible architectures with your system). To download packages with arch incompatible with your system use <b>--forcearch=&lt;arch&gt;</b> option to change basearch.</dd> 
<dt><b><b>--source</b></b></dt> 
<dd>Download the source rpm. Enables source repositories of all enabled binary repositories.</dd> 
<dt><b><b>--debuginfo</b></b></dt> 
<dd>Download the debuginfo rpm. Enables debuginfo repositories of all enabled binary repositories.</dd> 
<dt><b><b>--downloaddir</b></b></dt> 
<dd>Download directory, default is the current directory (the directory must exist).</dd> 
<dt><b><b>--url</b></b></dt> 
<dd>Instead of downloading, print list of urls where the rpms can be downloaded.</dd> 
<dt><b><b>--urlprotocol</b></b></dt> 
<dd>Limit the protocol of the urls output by the –url option. Options are http, https, rsync, ftp.</dd> 
<dt><b><b>--resolve</b></b></dt> 
<dd>Resolves dependencies of specified packages and downloads missing dependencies in the system.</dd> 
<dt><b><b>--alldeps</b></b></dt> 
<dd>When used with <b>--resolve</b>, download all dependencies (do not skip already installed ones).</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf download dnf</b></b></dt> 
<dd>Download the latest dnf package to the current directory.</dd> 
<dt><b><b>dnf download --url dnf</b></b></dt> 
<dd>Just print the remote location url where the dnf rpm can be downloaded from.</dd> 
<dt><b><b>dnf download --url --urlprotocols=https --urlprotocols=rsync dnf</b></b></dt> 
<dd>Same as above, but limit urls to https or rsync urls.</dd> 
<dt><b><b>dnf download dnf --destdir /tmp/dnl</b></b></dt> 
<dd>Download the latest dnf package to the /tmp/dnl directory (the directory must exist).</dd> 
<dt><b><b>dnf download dnf --source</b></b></dt> 
<dd>Download the latest dnf source package to the current directory.</dd> 
<dt><b><b>dnf download rpm --debuginfo</b></b></dt> 
<dd>Download the latest rpm-debuginfo package to the current directory.</dd> 
<dt><b><b>dnf download btanks --resolve</b></b></dt> 
<dd>Download the latest btanks package and the uninstalled dependencies to the current directory.</dd>
</dl><h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
