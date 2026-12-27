---
title: "containers-registries.conf.d(5)"
name: "containers-registries-conf-d"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containers-registries-conf-d/"
description: "containers-registries.conf.d – directory for drop-in registries.conf files"
---

<p>Valentin Rothberg Mar 2020</p> <h2>NAME</h2>
<p>containers-registries.conf.d - directory for drop-in registries.conf files</p>

 <h2>DESCRIPTION</h2>
<p>CONTAINERS-REGISTRIES.CONF.D is a system-wide directory for drop-in configuration files in the <b>containers-registries.conf(5)</b> format.</p>

<p>By default, the directory is located at <b>/etc/containers/registries.conf.d</b>.</p>

 <h2>CONFIGURATION PRECEDENCE</h2>
<p>Once the main configuration at <b>/etc/containers/registries.conf</b> is loaded, the files in <b>/etc/containers/registries.conf.d</b> are loaded in alpha-numerical order. Then the conf files in <b>$HOME/.config/containers/registries.conf.d</b> are loaded in alpha-numerical order, if they exist. If the <b>$HOME/.config/containers/registries.conf</b> is loaded, only the conf files under <b>$HOME/.config/containers/registries.conf.d</b> are loaded in alpha-numerical order. Specified fields in a conf file will overwrite any previous setting. Note that only files with the <b>.conf</b> suffix are loaded, other files and sub-directories are ignored.</p>

<p>For instance, setting the <b>unqualified-search-registries</b> in <b>/etc/containers/registries.conf.d/myregistries.conf</b> will overwrite previous settings in <b>/etc/containers/registries.conf</b>. The <b>[[registry]]</b> tables merged by overwriting existing items if the prefixes are identical while new ones are added.</p>

<p>All drop-in configuration files must be specified in the version 2 of the <b>containers-registries.conf(5)</b> format.</p>

 <h2>SEE ALSO</h2>
<p><b>containers-registries.conf(5)</b></p>

 <h2>HISTORY</h2>
<p>Mar 2020, Originally compiled by Valentin Rothberg rothberg@redhat.com ⟨mailto:rothberg@redhat.com⟩</p>
