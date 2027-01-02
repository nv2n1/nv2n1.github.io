---
title: "Config::Model::Backend::Dpkg::Meta(3)"
name: "config-model-backend-dpkg-meta"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-dpkg-meta/"
description: "Config::Model::Backend::Dpkg::Meta – R/W backend for my_config data"
---

<p>Config::Model::Backend::Dpkg::Meta – R/W backend for my_config data</p> <h2>SYNOPSIS</h2>
<p>No synopsis. Internal class for cme dpkg</p><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of Dpkg my_config parameter written with YAML syntax.</p>
<p>This file handles the move from legacy config files (&quot;~/.dpkg-meta.yml&quot; and &quot;~/.local/share/.dpkg-meta.yml&quot;) to &quot;$ENV{XDG_CONFIG_HOME}/config-model/dpkg-meta.yml&quot; or &quot;~/.config/config-model/dpkg-meta.yml&quot;.</p>
<p>This module uses YAML::PP.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::BackendMgr, Config::Model::Backend::Any</p>
