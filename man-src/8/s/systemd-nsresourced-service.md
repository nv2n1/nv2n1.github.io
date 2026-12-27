---
title: "systemd-nsresourced.service(8)"
name: "systemd-nsresourced-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-nsresourced-service/"
description: "systemd-nsresourced.service, systemd-nsresourced – User Namespace Resource Delegation Service"
---

<p>systemd-nsresourced.service, systemd-nsresourced – User Namespace Resource Delegation Service</p> <h2>SYNOPSIS</h2>
<p>systemd-nsresourced.service</p><p>/usr/lib/systemd/systemd-nsresourced</p><h2>DESCRIPTION</h2>
<p><b>systemd-nsresourced</b> is a system service that permits transient delegation of a UID/GID range to a user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)) allocated by a client, via a Varlink IPC API.</p>
<p>Unprivileged clients may allocate a user namespace, and then request a UID/GID range to be assigned to it via this service. The user namespace may then be used to run containers and other sandboxes, and/or apply it to an id-mapped mount.</p>
<p>Allocations of UIDs/GIDs this way are transient: when a user namespace goes away, its UID/GID range is returned to the pool of available ranges. In order to ensure that clients cannot gain persistency in their transient UID/GID range a BPF-LSM based policy is enforced that ensures that user namespaces set up this way can only write to file systems they allocate themselves or that are explicitly allowlisted via <b>systemd-nsresourced</b>.</p>
<p><b>systemd-nsresourced</b> automatically ensures that any registered UID ranges show up in the system's NSS database via the <b>User/Group Record Lookup API via Varlink</b>[1].</p>
<p>Currently, only UID/GID ranges consisting of either exactly 1 or exactly 65536 UIDs/GIDs can be registered with this service. Moreover, UIDs and GIDs are always allocated together, and symmetrically.</p>
<p>The allocation API supports <i>delegated ranges</i>: additional UID/GID ranges that are mapped 1:1 into the user namespace rather than being translated to a target UID/GID. These delegated ranges enable nested user namespace scenarios where a container needs to create child user namespaces with their own transient UID ranges. Normally, the kernel restricts which UIDs can be mapped into a user namespace to those that are also mapped in the parent. Delegated ranges solve this by pre-allocating additional ranges that are visible inside the user namespace and can be used by nested <b>AllocateUserRange()</b> calls. Up to 16 delegated ranges can be requested per user namespace, each of size 65536. The ranges are allocated from the container UID ranges as per <b>Users, Groups, UIDs and GIDs on systemd Systems</b>[2].</p>
<p>The allocation API also supports <i>identity mappings</i>: instead of allocating a transient UID/GID range, the user namespace can be configured to map the caller's UID/GID to root (UID 0) inside the namespace, or to itself. Identity mappings can be combined with delegated ranges to enter a privileged user namespace from which the container can be set up after which the container can run in one of the delegated ranges. Identity mapped users are not subject to BPF-LSM write restrictions unlike the transient ranges.</p>
<p>Additionally, the allocation API supports mapping the <i>foreign UID range</i> into the user namespace. When this option is enabled, the foreign UID range is mapped 1:1 into the user namespace, allowing processes inside to access and manipulate files owned by the foreign UID range.</p>
<p>The service provides API calls to allowlist mounts (referenced via their mount file descriptors as per Linux <b>fsmount()</b> API), to pass ownership of a cgroup subtree to the user namespace and to delegate a virtual Ethernet device pair to the user namespace. When used in combination this is sufficient to implement fully unprivileged container environments, as implemented by <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), fully unprivileged <i>RootImage=</i> (see <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5)) or fully unprivileged disk image tools such as <b>systemd-dissect</b>(1).</p>
<p>This service provides one <b>Varlink</b>[3] service: <b>io.systemd.NamespaceResource</b> allows registering user namespaces, and assign mounts, cgroups and network interfaces to it.</p>
<p>Note that combining usage of <b>systemd-nsresourced</b> and systems based on /etc/subuid and /etc/subgid might result in undefined behavior if UID or GID ranges defined in those files overlap with the UID or GID ranges used by nsresourced (the foreign UID range).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-mountfsd.service</b>(8), <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5), <b>systemd-dissect</b>(1), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>User/Group Record Lookup API via Varlink</dd>
</dl>
<p>https://systemd.io/USER_GROUP_API</p>
<dl> 
<dt> 2.</dt> 
<dd>Users, Groups, UIDs and GIDs on systemd Systems</dd>
</dl>
<p>https://systemd.io/UIDS-GIDS</p>
<dl> 
<dt> 3.</dt> 
<dd>Varlink</dd>
</dl>
<p>https://varlink.org/</p>
