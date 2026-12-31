---
title: "flatpak-installation(5)"
name: "flatpak-installation"
section: "5"
letter: "f"
url: "/docs/linux/man/5-flatpak-installation/"
description: "flatpak-installation – Configuration for an installation location"
---

<p>flatpak-installation – Configuration for an installation location</p> <h2>DESCRIPTION</h2>
<p>flatpak can operate in system-wide or per-user mode. The system-wide data is located in $prefix/var/lib/flatpak/, and the per-user data is in $HOME/.local/share/flatpak/.</p>
<p>In addition to the default installation locations, more system-wide installations can be defined via configuration files /etc/flatpak/installations.d/, which must have the .conf extension and follow the format described below.</p> <h2>FILE FORMAT</h2>
<p>The installation config file format is using the same .ini file format that is used for systemd unit files or application .desktop files.</p> <h3>[Installation ...]</h3>
<p>All the configuration for the the installation location with name NAME is contained in the [Installation &quot;NAME&quot;] group.</p>
<p>The following keys are recognized:</p>
<p><b>Path</b> (string)</p>
<p>The path for this installation. This key is mandatory.</p>
<p><b>DisplayName</b> (string)</p>
<p>The name to use when showing this installation in the UI.</p>
<p><b>Priority</b> (integer)</p>
<p>A priority for this installation.</p>
<p><b>StorageType</b> (string)</p>
<p>The type of storage used for this installation. Possible values include: network, mmc, sdcard, harddisk.</p> <h2>EXAMPLES</h2> <pre>[Installation &quot;extra&quot;]
Path=/location/of/sdcard
DisplayName=Extra Installation
StorageType=sdcard</pre>
