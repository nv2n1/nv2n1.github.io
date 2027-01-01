---
title: "unattended-upgrades(8)"
name: "unattended-upgrades"
section: "8"
letter: "u"
url: "/docs/linux/man/8-unattended-upgrades/"
description: "unattended-upgrade – automatic installation of security (and other) upgrades"
---

<p>unattended-upgrade – automatic installation of security (and other) upgrades</p> <h2>SYNOPSIS</h2>
<pre><code>unattended-upgrade [options]</code></pre><h2>DESCRIPTION</h2>
<p>This program can download and install security upgrades automatically and unattended, taking care to only install packages from the configured APT source, and checking for dpkg prompts about configuration file changes. All operations are logged to /var/log/unattended-upgrades/unattended-upgrades.log and the package manager (dpkg) output is logged to /var/log/unattended-upgrades/unattended-upgrades-dpkg.log</p>
<p>This script is the backend for the APT::Periodic::Unattended-Upgrade option and designed to be run periodically by APT's systemd service (apt-daily-upgrade.service) or from cron (e.g. via /etc/cron.daily/apt).</p> <h2>OPTIONS</h2>
<p>unattended-upgrade accepts the following options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>help output</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>extra debug output into /var/log/unattended-upgrades/unattended-upgrades.log</dd> 
<dt><b>--apt-debug</b></dt> 
<dd>detailed APT/LibAPT output for debugging</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show verbose output</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Just simulate installing updates, do not actually do it</dd> 
<dt><b>--minimal-upgrade-steps</b></dt> 
<dd>perform upgrade in minimal steps (cancel with SIGINT). This is the default now.</dd> 
<dt><b>--no-minimal-upgrade-steps</b></dt> 
<dd>do not perform upgrade in minimal steps  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>The configuration is done via the apt configuration mechanism. The default configuration file can be found at /etc/apt/apt.conf.d/50unattended-upgrades</p> <h2>AUTHORS</h2>
<p>unattended-upgrade is written by Michael Vogt &lt;mvo@ubuntu.com&gt;</p>
<p>This manual page was originally written by Michael Vogt &lt;mvo@ubuntu.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Canonical</p>
<p>There is NO warranty. You may redistribute this software under the terms of the GNU General Public License. For more information about these matters, see the files named COPYING.</p>
