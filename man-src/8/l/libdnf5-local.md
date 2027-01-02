---
title: "libdnf5-local(8)"
name: "libdnf5-local"
section: "8"
letter: "l"
url: "/docs/linux/man/8-libdnf5-local/"
description: "libdnf5-local – Local Plugin"
---

<p>libdnf5-local – Local Plugin</p> <h2>DESCRIPTION</h2>
<p>After each libdnf5 transaction copy all downloaded packages to local repositories on the filesystem and generate repository metadata.</p>
<p>The plugin creates two repositories:</p> <ul> <li><b>_dnf_local</b> for packages from repositories with <b>pkg_gpgcheck</b> enabled. The <b>pkg_gpgcheck</b> setting is inherited from the main configuration. The repository doesn't specify any <b>gpgkey</b>, it assumes all required keys were already imported.</li> <li><b>_dnf_local_nogpgcheck</b> for packages from repositories with <b>pkg_gpgcheck</b> disabled. This repository has <b>pkg_gpgcheck</b> set to <b>false</b>.</li>
</ul><p>Each repository is only created when there are cached packages in it.</p>
<p>Both repositories are configured with the following options:</p> 
<pre>skip_if_unavailable = true
metadata_expire = 0
</pre>
<p>The <b>_dnf_local</b> repository has <b>cost = 500</b> and the <b>_dnf_local_nogpgcheck</b> repository has <b>cost = 501</b>, so the gpgcheck-enabled repository is preferred when both contain the same package.</p>
<p>To generate the metadata <i>createrepo_c</i> is required.</p> <h2>CONFIGURATION</h2>
<p>The plugin configuration is in <b>/etc/dnf/libdnf5-plugins/local.conf</b>. The minimal content of the conf file should contain <b>main</b> and <b>createrepo</b> sections.</p>
<p>The <b>main</b> section requires:</p> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>string <p>The plugin's name is <b>local</b></p> </dd> 
<dt><b><b>enabled</b></b></dt> 
<dd>Whether or where the plugin is enabled: <b>true</b>, <b>false</b>, <b>host-only</b>, <b>installroot-only</b>.</dd>
</dl> <ul> <li>For <b>host-only</b> the plugin will run only on transactions in the default installroot <b>/</b>.</li> <li>For <b>installroot-only</b> the plugin will run only on transactions in installroots different from <b>/</b>.</li>
</ul>
<p>It can also contain:</p> <dl> 
<dt><b><b>repodir</b></b></dt> 
<dd>string <p>Path where the local repository is located. By default it is in persistdir in <b>plugins/local</b> subdirectory.</p> </dd> 
<dt><b><b>repodir_nogpgcheck</b></b></dt> 
<dd>string <p>Path where the local repository for packages from repos with <b>pkg_gpgcheck</b> disabled is located. By default it is in persistdir in <b>plugins/local-nogpgcheck</b> subdirectory.</p> </dd>
</dl><p>The <b>createrepo</b> section requires:</p> <dl> 
<dt><b><b>enabled</b></b></dt> 
<dd>boolean <p>Whether running <b>createrepo</b> to generate repodata is enabled: <b>true</b> or <b>false</b>.</p> </dd>
</dl><p>Additionally it can contain:</p> <dl> 
<dt><b><b>cachedir</b></b></dt> 
<dd>string <p>If you want to speed up <b>createrepo</b> with the <b>--cachedir</b> option. Not used by default.</p> </dd> 
<dt><b><b>quiet</b></b></dt> 
<dd>boolean <p>Whether to run <b>createrepo</b> with <b>--quiet</b> option. On by default.</p> </dd> 
<dt><b><b>verbose</b></b></dt> 
<dd>boolean <p>Whether to run <b>createrepo</b> with <b>--verbose</b> option. Off by default.</p> </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
