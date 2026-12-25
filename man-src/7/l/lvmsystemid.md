---
title: "lvmsystemid(7)"
name: "lvmsystemid"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lvmsystemid/"
description: "lvmsystemid – LVM system ID"
---

<p>lvmsystemid – LVM system ID</p> <h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) system ID restricts Volume Group (VG) access to one host. This is useful when a VG is placed on shared storage devices, or when local devices are visible to both host and guest operating systems. In cases like these, a VG can be visible to multiple hosts at once, and some mechanism is needed to protect it from being used by more than one host at a time.</p>
<p>A VG's system ID identifies one host as the VG owner. The host with a matching system ID can use the VG and its LVs, while LVM on other hosts will ignore it. This protects the VG from being accidentally used from other hosts.</p>
<p>The system ID is a string that uniquely identifies a host. It can be configured as a custom value, or it can be assigned automatically by LVM using some unique identifier already available on the host, e.g. machine-id or uname.</p>
<p>When a new VG is created, the system ID of the local host is recorded in the VG metadata. The creating host then owns the new VG, and LVM on other hosts will ignore it. When an existing, exported VG is imported (vgimport), the system ID of the local host is saved in the VG metadata, and the importing host owns the VG.</p>
<p>A VG without a system ID can be used by LVM on any host where the VG's devices are visible. When system IDs are not used, device filters should be configured on all hosts to exclude the VG's devices from all but one host.</p>
<p>A <b>foreign VG</b> is a VG seen by a host with an unmatching system ID, i.e. the system ID in the VG metadata does not match the system ID configured on the host. If the host has no system ID, and the VG does, the VG is foreign and LVM will ignore it. If the VG has no system ID, access is unrestricted, and LVM can access it from any host, whether the host has a system ID or not.</p>
<p>Changes to a host's system ID and a VG's system ID can be made in limited circumstances (see vgexport and vgimport). Improper changes can result in a host losing access to its VG, or a VG being accidentally damaged by access from an unintended host. Even limited changes to the VG system ID may not be perfectly reflected across hosts. A more coherent view of shared storage requires an inter-host locking system to coordinate access.</p>
<p>Valid system ID characters are the same as valid VG name characters. If a system ID contains invalid characters, those characters are omitted and remaining characters are used. If a system ID is longer than the maximum name length, the characters up to the maximum length are used. The maximum length of a system ID is 128 characters.</p>
<p>Print the system ID of a VG to check if it is set:</p>
<p><b>vgs -o systemid</b> <i>VG</i></p>
<p>Print the system ID of the local host to check if it is configured:</p>
<p><b>lvm systemid</b></p> <h3>Limitations and warnings</h3>
<p>To benefit fully from system ID, all hosts should have a system ID configured, and all VGs should have a system ID set. Without any method to restrict access, e.g. system ID or device filters, a VG that is visible to multiple hosts can be accidentally damaged or destroyed.</p>
<dl> 
<dt>•</dt> 
<dd>A VG without a system ID can be used without restriction from any host where it is visible, even from hosts that have a system ID.</dd> 
<dt>•</dt> 
<dd>Many VGs will not have a system ID set because LVM has not enabled it by default, and even when enabled, many VGs were created before the feature was added to LVM or enabled. A system ID can be assigned to these VGs by using vgchange --systemid (see below).</dd> 
<dt>•</dt> 
<dd>Two hosts should not be assigned the same system ID. Doing so defeats the purpose of distinguishing different hosts with this value.</dd> 
<dt>•</dt> 
<dd>Orphan PVs (or unused devices) on shared storage are unprotected by the system ID feature. Commands that use these PVs, such as vgcreate or vgextend, are not prevented from performing conflicting operations and corrupting the PVs. See the <b>orphans</b> section for more information.</dd> 
<dt>•</dt> 
<dd>The system ID does not protect devices in a VG from programs other than LVM.</dd> 
<dt>•</dt> 
<dd>A host using an old LVM version (without the system ID feature) will not recognize a system ID set in VGs. The old LVM can read a VG with a system ID, but is prevented from writing to the VG (or its LVs). The system ID feature changes the write mode of a VG, making it appear read-only to previous versions of LVM. <p>This also means that if a host downgrades to the old LVM version, it would lose access to any VGs it had created with a system ID. To avoid this, the system ID should be removed from local VGs before downgrading LVM to a version without the system ID feature.</p> </dd>
</dl> <h3>Types of VG access</h3>
<p>A local VG is meant to be used by a single host.</p>
<p>A shared or clustered VG is meant to be used by multiple hosts.</p>
<p>These can be further distinguished as:</p>
<dl> 
<dt><b>Unrestricted:</b></dt> 
<dd>A local VG that has no system ID. This VG type is unprotected and accessible to any host.</dd> 
<dt><b>Owned:</b></dt> 
<dd>A local VG that has a system ID set, as viewed from the host with a matching system ID (the owner). This VG type is accessible to the host.</dd> 
<dt><b>Foreign:</b></dt> 
<dd>A local VG that has a system ID set, as viewed from any host with an unmatching system ID (or no system ID). It is owned by another host. This VG type is not accessible to the host.</dd> 
<dt><b>Exported:</b></dt> 
<dd>A local VG that has been exported with vgexport and has no system ID. This VG type can only be accessed by vgimport which will change it to owned.</dd> 
<dt><b>Shared:</b></dt> 
<dd>A shared or &quot;lockd&quot; VG has the lock_type set and has no system ID. A shared VG is meant to be used on shared storage from multiple hosts, and is only accessible to hosts using lvmlockd. Applicable only if LVM is compiled with lvmlockd support.</dd> 
<dt><b>Clustered:</b></dt> 
<dd>A clustered or &quot;clvm&quot; VG has the clustered flag set and has no system ID. A clustered VG is meant to be used on shared storage from multiple hosts, and is only accessible to hosts using clvmd. Applicable only if LVM is compiled with clvm support.</dd>
</dl> <h3>Host system ID configuration</h3>
<p>A host's own system ID can be defined in a number of ways. lvm.conf global/system_id_source defines the method LVM will use to find the local system ID:</p>
<dl> 
<dt><b>none</b></dt> 
<dd>LVM will not use a system ID. LVM is allowed to access VGs without a system ID, and will create new VGs without a system ID. An undefined system_id_source is equivalent to none. <p><i>lvm.conf</i></p> <pre>global {
    system_id_source = &quot;none&quot;
}</pre> </dd> 
<dt><b>appmachineid</b></dt> 
<dd> <p>An LVM-specific derivation of /etc/machine-id is used as the system ID. See <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) to check if machine-id is available on the host.</p> <p><i>lvm.conf</i></p> <pre>global {
    system_id_source = &quot;appmachineid&quot;
}</pre>  </dd> 
<dt><b>machineid</b></dt> 
<dd>The content of /etc/machine-id is used as the system ID if available. (appmachineid is recommended to avoid exposing the confidential machine-id.) <p><i>lvm.conf</i></p> <pre>global {
    system_id_source = &quot;machineid&quot;
}</pre> </dd> 
<dt><b>uname</b></dt> 
<dd>The string utsname.nodename from <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2) is used as the system ID. A uname beginning with &quot;localhost&quot; is ignored and equivalent to none. <p><i>lvm.conf</i></p> <pre>global {
    system_id_source = &quot;uname&quot;
}</pre> </dd> 
<dt><b>lvmlocal</b></dt> 
<dd>The system ID is defined in lvmlocal.conf local/system_id. <p><i>lvm.conf</i></p> <pre>global {
    system_id_source = &quot;lvmlocal&quot;
}</pre> <p><i>lvmlocal.conf</i></p> <pre>local {
    system_id = &quot;example_name&quot;
}</pre> </dd> 
<dt><b>file</b></dt> 
<dd>The system ID is defined in a file specified by lvm.conf global/system_id_file. <p><i>lvm.conf</i></p> <pre>global {
    system_id_source = &quot;file&quot;
    system_id_file = &quot;/path/to/file&quot;
}</pre> </dd>
</dl>
<p>Changing system_id_source will likely cause the system ID of the host to change, which will prevent the host from using VGs that it previously used (see extra_system_ids below to handle this.)</p>
<p>If a system_id_source other than none fails to produce a system ID value, it is the equivalent of having none. The host will be allowed to access VGs with no system ID, but will not be allowed to access VGs with a system ID set.</p> <h3>Overriding system ID</h3>
<p>In some cases, it may be necessary for a host to access VGs with different system IDs, e.g. if a host's system ID changes, and it wants to use VGs that it created with its old system ID. To allow a host to access VGs with other system IDs, those other system IDs can be listed in lvmlocal.conf local/extra_system_ids.</p>
<p><i>lvmlocal.conf</i></p>
<pre>local {
    extra_system_ids = [ &quot;my_other_name&quot; ]
}</pre>
<p>A safer option may be configuring the extra values as needed on the command line as: <br/> <b>--config 'local/extra_system_ids=[&quot;</b><i>id</i><b>&quot;]'</b></p> <h3>vgcreate</h3>
<p>In vgcreate, the host running the command assigns its own system ID to the new VG. To override this and set another system ID:</p>
<p><b>vgcreate --systemid</b> <i>SystemID VG PVs</i></p>
<p>Overriding the host's system ID makes it possible for a host to create a VG that it may not be able to use. Another host with a system ID matching the one specified may not recognize the new VG without manually rescanning devices.</p>
<p>If the --systemid argument is an empty string (&quot;&quot;), the VG is created with no system ID, making it accessible to other hosts (see warnings above.)</p> <h3>report/display</h3>
<p>The system ID of a VG is displayed with the &quot;systemid&quot; reporting option.</p>
<p>Report/display commands ignore foreign VGs by default. To report foreign VGs, the --foreign option can be used. This causes the VGs to be read from disk.</p>
<p><b>vgs --foreign -o +systemid</b></p>
<p>When a host with no system ID sees foreign VGs, it warns about them as they are skipped. The host should be assigned a system ID, after which standard reporting commands will silently ignore foreign VGs.</p> <h3>vgexport/vgimport</h3>
<p>vgexport clears the VG system ID when exporting the VG.</p>
<p>vgimport sets the VG system ID to the system ID of the host doing the import.</p> <h3>vgchange</h3>
<p>A host can change the system ID of its own VGs, but the command requires confirmation because the host may lose access to the VG being changed:</p>
<p><b>vgchange --systemid</b> <i>SystemID VG</i></p>
<p>The system ID can be removed from a VG by specifying an empty string (&quot;&quot;) as the new system ID. This makes the VG accessible to other hosts (see warnings above.)</p>
<p>A host cannot directly change the system ID of a foreign VG.</p>
<p>To move a VG from one host to another, vgexport and vgimport should be used.</p>
<p>To forcibly gain ownership of a foreign VG, a host can temporarily add the foreign system ID to its extra_system_ids list, and change the system ID of the foreign VG to its own. See Overriding system ID above.</p> <h3>shared VGs</h3>
<p>A shared VG has no system ID set, allowing multiple hosts to use it via lvmlockd. Changing a VG to shared will clear the existing system ID. Applicable only if LVM is compiled with lvmlockd support.</p> <h3>clustered VGs</h3>
<p>A clustered/clvm VG has no system ID set, allowing multiple hosts to use it via clvmd. Changing a VG to clustered will clear the existing system ID. Changing a VG to not clustered will set the system ID to the host running the vgchange command.</p> <h3>creation_host</h3>
<p>In vgcreate, the VG metadata field creation_host is set by default to the host's uname. The creation_host cannot be changed, and is not used to control access. When system_id_source is &quot;uname&quot;, the system_id and creation_host fields will be the same.</p> <h3>orphans</h3>
<p>Orphan PVs are unused devices; they are not currently used in any VG. Because of this, they are not protected by a system ID, and any host can use them. Coordination of changes to orphan PVs is beyond the scope of system ID. The same is true of any block device that is not a PV.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-vgcreate/">vgcreate</a></b>(8), <b><a href="/docs/linux/man/8-vgchange/">vgchange</a></b>(8), <b><a href="/docs/linux/man/8-vgimport/">vgimport</a></b>(8), <b><a href="/docs/linux/man/8-vgexport/">vgexport</a></b>(8), <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8), <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5), <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2)</p>
