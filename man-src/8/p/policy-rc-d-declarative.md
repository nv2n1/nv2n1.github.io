---
title: "policy-rc.d-declarative(8)"
name: "policy-rc-d-declarative"
section: "8"
letter: "p"
url: "/docs/linux/man/8-policy-rc-d-declarative/"
description: "policy-rc.d-declarative – define system service policies declaratively"
---

<p>policy-rc.d-declarative – define system service policies declaratively</p> <h2>SYNOPSIS</h2>
<pre><code>policy-rc.d</code></pre><h2>DESCRIPTION</h2>
<p>Debian policy states that packages providing system services need to start those services by default, and that the starting of the service should be done by way of the <i>/usr/sbin/invoke-rc.d</i> script. This script will execute a program <i>/usr/sbin/policy-rc.d</i> if it exists, allowing the local system administrator to override behaviour if wanted by creating a policy script according to the interface specified and installing it as <i>/usr/sbin/policy-rc.d</i>.</p>
<p>This interface, however, has some downsides:</p>
<ul> <li>While the definition of the <i>policy-rc.d</i> interface specifies that policy scripts should be installed by way of the alternatives system, there are various cases (e.g., the initial installation of Debian from the Debian installer) where installing a policy script is desirable before the alternatives system is available for use. The result is that the installer creates a <i>policy-rc.d</i> script <i>without</i> going through the alternatives system, which it then removes at the end of the installation. A side effect of this is that any creation of a policy script in the installer will be blown away at the end of an installation. <p>As a result of this, at least one derivative distribution believed they were installing a policy script into all their installations when in fact they weren't.</p> </li> <li>Because the default state is for there to be no policy script on the system, the fact that the interface exists in the first place is something that is unknown to many long-time Debian users. Having something that can be configured through a (set of) configuration files in /etc instead makes the system discoverable, and allows for better documentation of the interface.</li>
</ul>
<p>Moreover, a scripted interface is far more powerful than necessary; in most cases, all that is needed is a default policy for all services, which does not require a turing-complete language.</p>
<p>This policy script attempts to solve these issues by allowing system administrators to provide init script policies by way of a declarative interface, rather than a scripted one. It does this by way of a directory <i>/etc/service-policy.d</i> in which packages and/or system administrators may place files describing the policy to be followed. For more information on how these files should be structured, please see the <b>service-policy.d</b>(5) man page.</p> <h2>BUGS</h2>
<p>The policy script interface definition states that policy scripts must support &quot;--quiet&quot; and &quot;--list&quot; arguments. This policy script does not (yet) implement those.</p>
<p>The list of allowed actions may be somewhat small at present. Future versions of this policy script are likely to add more, or to add a way to create custom actions. Wishlist bugs (or patches) welcome!</p>
<p>The policy script interface also specifies a runlevel argument to the script. This policy script does not currently use or read that argument, because it is believed to be not helpful. This may change in the future.</p> <h2>SEE ALSO</h2>
<p><i>/usr/share/doc/init-system-helpers/README.policy-rc.d.gz</i>, <b><a href="/docs/linux/man/8-invoke-rc-d/">invoke-rc.d</a></b>(8), <b>service-policy.d</b>(5)</p>
