---
title: "capsule@.service(5)"
name: "capsule-service"
section: "5"
letter: "c"
url: "/docs/linux/man/5-capsule-service/"
description: "capsule@.service – System unit for the capsule service manager"
---

<p>capsule@.service – System unit for the capsule service manager</p> <h2>SYNOPSIS</h2>
<pre><code>capsule@NAME.service</code></pre><h2>DESCRIPTION</h2>
<p>Service managers for capsules run in capsule@<i>NAME</i>.service system units, with the capsule name as the instance identifier. Capsules are way to run additional instances of the service manager, under dynamic user IDs, i.e. UIDs that are allocated when the capsule service manager is started, and released when it is stopped.</p>
<p>In many ways capsule@.service is similar to the per-user user@.service service manager, but there are a few important distinctions:</p>

<p>•The capsule service manager utilizes <i>DynamicUser=</i> (see <b>systemd.exec</b>(5)) to allocate a new UID dynamically on invocation. The user name is automatically generated from the capsule name, by prefixing &quot;c-&quot;. The UID is released when the service is terminated. The user service manager on the other hand operates under a statically allocated user ID that must be pre-existing, before the user service manager is invoked.</p>

<p>•User service managers register themselves with <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8), capsule service managers do not.</p>

<p>•User service managers typically read their configuration from a <i>$HOME</i> directory below /home/, capsule service managers from a <i>$HOME</i> directory below /var/lib/capsules/.</p>

<p>•User service managers are collectively contained in the user.slice unit, capsule service managers in capsule.slice. Also see <b>systemd.special</b>(7).</p>

<p>•User service managers start the user unit default.target initially. Capsule service managers invoke the user unit capsule@.target instead.</p>
<p>The capsule service manager and the capsule's bus broker can be reached via the <b>--capsule=</b> switch to <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/1-systemd-run/">systemd-run</a></b>(1) and <b><a href="/docs/linux/man/1-busctl/">busctl</a></b>(1).</p>
<p>New capsules can be started via a simple <b>systemctl start capsule@</b><b></b><i>NAME</i><b>.service</b> command, and stopped via <b>systemctl stop capsule@</b><b></b><i>NAME</i><b>.service</b>. Starting a capsule will implicitly create a home directory /var/lib/capsules/<i>NAME</i>/, if missing. A runtime directory is created as /run/capsules/<i>NAME</i>/. To remove these resources use <b>systemctl clean capsule@</b><b></b><i>NAME</i><b>.service</b>, for example with the <b>--what=all</b> switch.</p>
<p>The capsule@.service unit invokes a <b>systemd --user</b> service manager process. This means unit files are looked for according to the sames rules as for regular user service managers, for example in /var/lib/capsules/<i>NAME</i>/.config/systemd/user/.</p>
<p>Capsule names may be chosen freely by the user, however, they must be suitable as UNIX filenames (i.e. 255 characters max, and contain no &quot;/&quot;), and when prefixed with &quot;c-&quot; be suitable as a user name matching strict POSIX rules, see <b>User/Group Name Syntax</b>[1] for details.</p>
<p>Added in version 256.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Create a new capsule, invoke two programs in it (one interactively), terminate it, and clean everything up</b></p>
 <pre># systemctl start capsule@tatze.service
# systemd-run --capsule=tatze --unit=sleeptest.service sleep 999
# systemctl --capsule=tatze status sleeptest.service
# systemd-run -t --capsule=tatze bash
# systemctl --capsule=tatze stop sleeptest.service
# systemctl stop capsule@tatze.service
# systemctl clean --all capsule@tatze.service</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>user@.service</b>(5), <b>systemd.service</b>(5), <b>systemd.slice</b>(5), <b>systemd.exec</b>(5), <b>systemd.special</b>(7), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/1-systemd-run/">systemd-run</a></b>(1), <b><a href="/docs/linux/man/1-busctl/">busctl</a></b>(1), <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>User/Group Name Syntax</dd>
</dl>
<p>https://systemd.io/USER_NAMES</p>
