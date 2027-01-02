---
title: "upgrade-system.conf(5)"
name: "upgrade-system-conf"
section: "5"
letter: "u"
url: "/docs/linux/man/5-upgrade-system-conf/"
description: "upgrade-system.conf – Configuration file for upgrade-system(8)"
---

<p>upgrade-system.conf – Configuration file for <b>upgrade-system</b>(8)</p> <h2>DESCRIPTION</h2>
<p><b>upgrade-system.conf</b> is the configuration file for the <b>upgrade-system</b>(8) Debian administration utility. This file specifies command options used for calling <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) and <b>deborphan</b>(1) within <b>upgrade-system</b>(8).</p>
<p>Lines starting with a hash mark (&quot;#&quot;) and empty lines are ignored.</p> <h2>ENVIRONMENT</h2>
<p>The configuration file may contain any of these environment variables:</p> <h3>UPDATEOPTS</h3>
<p>This variable specifies the <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) options to use with the <b>update</b> command. Built-in defaults are:</p>
<p>UPDATEOPTS=&quot;--quiet --quiet --yes --allow-releaseinfo-change-codename --allow-releaseinfo-change-version&quot;</p>
<p>Consult the <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) manual page to check which options are available for any particular version, before setting this variable.</p> <h3>UPGRADEOPTS</h3>
<p>This variable specifies which one of <b>dist-upgrade</b> or <b>upgrade</b> to execute as the <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) upgrade command and the command options. Built-in defaults are:</p>
<p>UPGRADEOPTS=&quot;--purge --option APT::Get::Build-Dep-Automatic=true --auto-remove --fix-broken dist-upgrade&quot;</p>
<p>Consult the <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) manual page to check which options are available for any particular version, before setting this variable.</p> <h3>ORPHANOPTS</h3>
<p>This variable specifies <b>deborphan</b>(1) command options. Built-in defaults are:</p>
<p>ORPHANOPTS=&quot;--libdevel --guess-all --no-guess-debug&quot;</p>
<p>Consult the <b>deborphan</b>(1) manual page to check which options are available for any particular version, before setting this variable.</p> <h3>CLEANOPTS</h3>
<p>This variable selects which one of <b>autoclean</b> or <b>clean</b> to execute as the <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) cleaning command. Built-in default is:</p>
<p>CLEANOPTS=&quot;clean&quot;</p>
<p>Consult the <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) manual page to check which options are available for any particular version, before setting this variable.</p> <h3>FLAUSCH</h3>
<p>Setting this variable enables various extremely pedantic purge options.</p>
<p>This variable has no default value.</p>
<p>This feature is totally experimental; usage is strongly discouraged and should only be attempted by truly experienced Debian administrators. It can be used to sanitize a Debian system after a distribution upgrade or to detect packages that don't conform to the Debian Policy. Setting the variable as a command line environment, only when needed, is considered a safer approach than adding it to <b>upgrade-system.conf</b> variables.</p>
<p><b>sudo FLAUSCH=jawohl upgrade-system</b></p> <h2>NOTES</h2>
<p>In the absence of a configuration file, <b>upgrade-system</b>(8) will use the above built-in default values.</p>
<p><b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) --purge --option APT::Get::Build-Dep-Automatic=true options roughly correspond to <b>deborphan</b>(1) --find-config --libdevel.</p>
<p>Because <b>upgrade-system</b>(8) is an APT front-end, all precautions relating to APT configuration should be observed. Pay special attention to:</p>
<dl> 
<dt><i>/etc/apt/preferences</i></dt> 

</dl>
<p>To prevent untested packages from overwriting stable ones, setting this combination of APT preferences is recommended:</p>
 <pre>Package: *
Pin: release a=stable
Pin-Priority: 990
Package: *
Pin: release a=testing
Pin-Priority: 500
Package: *
Pin: release a=unstable
Pin-Priority: 100
Package: *
Pin: release a=experimental
Pin-Priority: 1</pre> <p>This enforces a priority on packages from Stable, yet still allows ones from Testing, Unstable or Experimental to get installed via appropriate <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) options to override the default release.</p> <h2>BUGS</h2>
<p>Certain combinations of <b>deborphan</b>(1) options purge a dangerous quantity of packages, potentially leaving a system in a severely crippled state.</p> <h2>AUTHORS</h2>
<p>Copyright © 2004-2026 Martin-Éric Racine &lt;martin-eric.racine@iki.fi&gt; <br/> Copyright © 2004,2012 Christoph Schindler &lt;hop@30hopsmax.at&gt; <br/> Copyright © 2003-2004 Martin Zdrahal &lt;martin.zdrahal@konflux.at&gt;</p> <h2>LICENSE</h2>
<p>SPDX-License-Identifier: GPL-2.0-or-later</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5), <b>deborphan</b>(1), <b>upgrade-system</b>(8).</p>
