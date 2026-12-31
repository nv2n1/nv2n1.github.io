---

title: "debuginfo-install(1)"
name: "debuginfo-install"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debuginfo-install/"
description: "debuginfo-install – redirecting to DNF debuginfo-install Plugin"
---

<p>debuginfo-install – redirecting to DNF debuginfo-install Plugin</p>
<p>Install the associated debuginfo packages for a given package specification.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf debuginfo-install &lt;pkg-spec&gt;...</code></pre><h2>ARGUMENTS</h2> <dl> 
<dt><b><b>&lt;pkg-spec&gt;</b></b></dt> 
<dd>The package to install the associated debuginfo package for.</dd>
</dl><h2>OPTIONS</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <h2>CONFIGURATION</h2>
<p><b>/etc/dnf/plugins/debuginfo-install.conf</b></p>
<p>The minimal content of conf file should contain <b>main</b> sections with <b>enabled</b> and <b>autoupdate</b> parameter.</p> <dl> 
<dt><b><b>autoupdate</b></b></dt> 
<dd>A boolean option which controls updates of debuginfo packages. If options is enabled and there are debuginfo packages installed it automatically enables all configured debuginfo repositories. (Disabled by default.)</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf debuginfo-install foobar</b></b></dt> 
<dd>Install the debuginfo packages for the foobar package.</dd> 
<dt><b><b>dnf upgrade --enablerepo=*-debuginfo &lt;package-name&gt;-debuginfo</b></b></dt> 
<dd>Upgrade debuginfo package of a &lt;package-name&gt;.</dd> 
<dt><b><b>dnf upgrade --enablerepo=*-debuginfo &quot;*-debuginfo&quot;</b></b></dt> 
<dd>Upgrade all debuginfo packages.</dd>
</dl><h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
