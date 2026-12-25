---
title: "applygnupgdefaults(8)"
name: "applygnupgdefaults"
section: "8"
letter: "a"
url: "/docs/linux/man/8-applygnupgdefaults/"
description: "applygnupgdefaults – Run gpgconf --apply-defaults for all users."
---

<p><b>applygnupgdefaults</b> - Run gpgconf --apply-defaults for all users.</p> <h2>SYNOPSIS</h2>
<pre><code>applygnupgdefaults</code></pre><h2>DESCRIPTION</h2>
<p>This is a legacy script. Modern application should use the per component global configuration files under ‘<i>/etc/gnupg/</i>’.</p>
<p>This script is a wrapper around <b>gpgconf</b> to run it with the command <b>--apply-defaults</b> for all real users with an existing GnuPG home directory. Admins might want to use this script to update he GnuPG configuration files for all users after ‘<i>/etc/gnupg/gpgconf.conf</i>’ has been changed. This allows enforcing certain policies for all users. Note, that this is not a bulletproof way to force a user to use certain options. A user may always directly edit the configuration files and bypass gpgconf.</p>

<p><b>applygnupgdefaults</b> is invoked by root as:</p>
 <pre>applygnupgdefaults</pre>
