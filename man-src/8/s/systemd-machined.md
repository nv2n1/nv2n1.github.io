---
title: "systemd-machined(8)"
name: "systemd-machined"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-machined/"
description: "systemd-machined.service, systemd-machined – Virtual machine and container registration manager"
---

<p>systemd-machined.service, systemd-machined – Virtual machine and container registration manager</p> <h2>SYNOPSIS</h2>
<p>systemd-machined.service</p><p>/usr/lib/systemd/systemd-machined</p><h2>DESCRIPTION</h2>
<p><b>systemd-machined</b> is a system service that keeps track of locally running virtual machines and containers.</p>
<p><b>systemd-machined</b> is useful for registering and keeping track of both OS containers (containers that share the host kernel but run a full init system of their own and behave in most regards like a full virtual operating system rather than just one virtualized app) and full virtual machines (virtualized hardware running normal operating systems and possibly different kernels).</p>
<p><b>systemd-machined</b> should <i>not</i> be used for registering/keeping track of application sandbox containers. A <i>machine</i> in the context of <b>systemd-machined</b> is supposed to be an abstract term covering both OS containers and full virtual machines, but not application sandboxes.</p>
<p>Machines registered with machined are exposed in various ways in the system. For example:</p>

<p>•Tools like <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) will show to which machine a specific process belongs in a column of its own, and so will <b>gnome-system-monitor</b>[1] or <b><a href="/docs/linux/man/1-systemd-cgls/">systemd-cgls</a></b>(1).</p>

<p>•systemd's various tools (<b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1), <b><a href="/docs/linux/man/1-loginctl/">loginctl</a></b>(1), <b><a href="/docs/linux/man/1-hostnamectl/">hostnamectl</a></b>(1), <b><a href="/docs/linux/man/1-timedatectl/">timedatectl</a></b>(1), <b><a href="/docs/linux/man/1-localectl/">localectl</a></b>(1), <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1), ...) support the <b>-M</b> switch to operate on local containers instead of the host system.</p>

<p>•<b>systemctl list-machines</b> will show the system state of all local containers, connecting to the container's init system for that.</p>

<p>•systemctl's <b>--recursive</b> switch has the effect of not only showing the locally running services, but recursively showing the services of all registered containers.</p>

<p>•The <b>machinectl</b> command provides access to a number of useful operations on registered containers, such as introspecting them, rebooting, shutting them down, and getting a login prompt on them.</p>

<p>•The <b>sd-bus</b>(3) library exposes the <b>sd_bus_open_system_machine</b>(3) call to connect to the system bus of any registered container.</p>

<p>•The <b><a href="/docs/linux/man/8-nss-mymachines/">nss-mymachines</a></b>(8) module makes sure all registered containers can be resolved via normal glibc <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3) or <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3) calls.</p>
<p>See <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1) for some examples on how to run containers with OS tools.</p>
<p>If you are interested in writing a VM or container manager that makes use of machined, please have look at <b>Writing Virtual Machine or Container Managers</b>[2]. Also see the <b>New Control Group Interfaces</b>[3].</p>
<p>The daemon provides both a C library interface (which is shared with <b><a href="/docs/linux/man/8-systemd-logind-service/">systemd-logind.service</a></b>(8)) as well as a D-Bus interface and a Varlink interface. The library interface may be used to introspect and watch the state of virtual machines/containers. The bus interface provides the same but in addition may also be used to register or terminate machines. The Varlink interface may be used to register machines with optional extensions, e.g. with an SSH key / address; it can be queried with <b>varlinkctl introspect /run/systemd/machine/io.systemd.Machine io.systemd.Machine</b>. For more information please consult <b><a href="/docs/linux/man/3-sd-login/">sd-login</a></b>(3) and <b><a href="/docs/linux/man/5-org-freedesktop-machine1/">org.freedesktop.machine1</a></b>(5) and <b><a href="/docs/linux/man/5-org-freedesktop-logcontrol1/">org.freedesktop.LogControl1</a></b>(5).</p>
<p>A small companion daemon <b><a href="/docs/linux/man/8-systemd-importd-service/">systemd-importd.service</a></b>(8) is also available, which implements importing, exporting, and downloading of container and VM images.</p>
<p>For each container registered with systemd-machined.service that employs user namespacing, users/groups are synthesized for the used UIDs/GIDs. These are made available to the system using the <b>User/Group Record Lookup API via Varlink</b>[4], and thus may be resolved with <b>userdbctl</b>(1) or the usual glibc NSS calls.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1), <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b><a href="/docs/linux/man/8-nss-mymachines/">nss-mymachines</a></b>(8), <b><a href="/docs/linux/man/7-systemd-special/">systemd.special</a></b>(7), <b><a href="/docs/linux/man/5-org-freedesktop-machine1/">org.freedesktop.machine1</a></b>(5), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>gnome-system-monitor</dd>
</dl>
<p>https://help.gnome.org/users/gnome-system-monitor/</p>
<dl> 
<dt> 2.</dt> 
<dd>Writing Virtual Machine or Container Managers</dd>
</dl>
<p>https://systemd.io/WRITING_VM_AND_CONTAINER_MANAGERS</p>
<dl> 
<dt> 3.</dt> 
<dd>New Control Group Interfaces</dd>
</dl>
<p>https://systemd.io/CONTROL_GROUP_INTERFACE</p>
<dl> 
<dt> 4.</dt> 
<dd>User/Group Record Lookup API via Varlink</dd>
</dl>
<p>https://systemd.io/USER_GROUP_API</p>
