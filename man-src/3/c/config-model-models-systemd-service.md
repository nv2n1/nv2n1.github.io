---
title: "Config::Model::models::Systemd::Service(3)"
name: "config-model-models-systemd-service"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-systemd-service/"
description: "Config::Model::models::Systemd::Service – Configuration class Systemd::Service"
---

<p>Config::Model::models::Systemd::Service – Configuration class Systemd::Service</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p> <h2>Elements</h2> <h3>disable - disable configuration file supplied by the vendor</h3>
<p>When true, cme will disable a configuration file supplied by the vendor by placing place a symlink to /dev/null with the same filename as the vendor configuration file. See systemd-system.conf for details. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>0</dd>
</dl> <h3>Service</h3>
<p><i> Optional. Type warped_node of class Systemd::Section::Service . </i></p> <h3>Unit</h3>
<p><i> Optional. Type warped_node of class Systemd::Section::ServiceUnit . </i></p> <h3>Install</h3>
<p><i> Optional. Type warped_node of class Systemd::Section::Install . </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Systemd::Section::Install</li> <li>Config::Model::models::Systemd::Section::Service</li> <li>Config::Model::models::Systemd::Section::ServiceUnit</li>
</ul>
