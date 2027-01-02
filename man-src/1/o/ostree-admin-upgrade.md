---
title: "ostree-admin-upgrade(1)"
name: "ostree-admin-upgrade"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-upgrade/"
description: "ostree-admin-upgrade – Construct new tree from current origin and deploy it, if it changed"
---

<p>ostree-admin-upgrade – Construct new tree from current origin and deploy it, if it changed</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin upgrade [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>Downloads the latest version of the current ref from the build server and deploys it, if it changed. Reboot the machine for the changes to take effect. These phases can be split via <b>--pull-only</b> and <b>--deploy-only</b>.</p> <h2>OPTIONS</h2>
<p><b>--os</b>=&quot;STATEROOT&quot;</p>
<p>Use a different operating system root than the current one.</p>
<p><b>--pull-only</b></p>
<p>Only perform a pull into the repository; do not create a deployment. This option can hence safely be used in a background scheduled job with the assurance of not changing system state.</p>
<p><b>--deploy-only</b></p>
<p>Create a new deployment from the latest commit in the tracked origin refspec. This option is intended to be used by a scheduled system that detected changes via <b>--pull-only</b>, and is ready to deploy them.</p>
<p><b>--stage</b></p>
<p>Perform deployment finalization at shutdown time. Recommended, and will likely become the default in the future.</p>
<p><b>--reboot</b>,<b>-r</b></p>
<p>Reboot after a successful upgrade.</p>
<p><b>--kexec</b>,<b>-k</b></p>
<p>Load new deployment into kexec after a successful upgrade.</p>
<p><b>--allow-downgrade</b></p>
<p>Permit deployment of chronologically older trees.</p>
<p><b>--override-commit</b>=&quot;CHECKSUM&quot;</p>
<p>Deploy CHECKSUM instead of the latest tree.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree admin upgrade</b></p>
 <pre>        No update available.</pre>
