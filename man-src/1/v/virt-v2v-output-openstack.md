---
title: "virt-v2v-output-openstack(1)"
name: "virt-v2v-output-openstack"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-v2v-output-openstack/"
description: "virt-v2v-output-openstack – Using virt-v2v to convert guests to OpenStack"
---

<p>virt-v2v-output-openstack – Using virt-v2v to convert guests to OpenStack</p> <h2>SYNOPSIS</h2>
<pre><code> virt-v2v [-i* options] -o openstack
                        -oo server-id=SERVER
                        [-oo guest-id=GUEST]
                        [-oo verify-server-certificate=false]
                        [-oo os-username=admin] [-oo os-*=*]
 virt-v2v [-i* options] -o glance</code></pre><h2>DESCRIPTION</h2>
<p>This page documents how to use <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) to convert guests to run on OpenStack.</p>
<p>There are two output modes you can select, but only <i>-o openstack</i> should be used normally.</p>
<dl> 
<dt><b>-o openstack</b> <b>-oo server-id=</b>SERVER [...]</dt> 
<dd>Full description: &quot;OUTPUT TO OPENSTACK&quot; <p>This is the modern method for uploading to OpenStack via the REST API. Guests can be directly converted into Cinder volumes.</p> </dd> 
<dt><b>-o glance</b></dt> 
<dd>Full description: &quot;OUTPUT TO GLANCE&quot; <p>This is the old method for uploading to Glance. Unfortunately Glance is not well suited to storing converted guests (since virt-v2v deals with &quot;pets&quot; not templated &quot;cattle&quot;), so this method is not recommended unless you really know what you are doing.</p> </dd>
</dl> <h2>OUTPUT TO OPENSTACK</h2>
<p>To output to OpenStack, use the <i>-o openstack</i> option.</p> <h3>OpenStack: Setting up a conversion appliance</h3>
<p>When virt-v2v is converting to OpenStack, it is unusual in that virt-v2v <b>must</b> be running inside a virtual machine running on top of the OpenStack overcloud. This virtual machine is called the &quot;conversion appliance&quot;. Note this virtual machine is unrelated to the guest which is being converted.</p>
<p>The reason for this is because to create Cinder volumes that will contain the guest data (for the converted guest) we must attach those Cinder volumes to an OpenStack virtual machine.</p>
<p>The &quot;openstack&quot; command must be installed in the appliance. We use it for communicating with OpenStack.</p>
<p>When virt-v2v is running in the conversion appliance, you must supply the name or UUID of the conversion appliance to virt-v2v, eg:</p>

<pre> $ openstack server list
 +--------------------------------------+-----------+--------+
 | ID                                   | Name      | Status |
 +--------------------------------------+-----------+--------+
 | bbb0147a-44b9-4d19-9a9d-10ca9a984744 | test1     | ACTIVE |
 +--------------------------------------+-----------+--------+
 # virt-v2v [...] \
       -o openstack -oo server-id=bbb0147a-44b9-4d19-9a9d-10ca9a984744
</pre>
<p>or:</p>

<pre> # virt-v2v [...] -o openstack -oo server-id=test1
</pre>
<p>You can run many parallel conversions inside a single conversion appliance if you want, subject to having enough resources available. However OpenStack itself imposes a limit that you should be aware of: OpenStack cannot attach more than around 25 disks [the exact number varies with configuration] to a single appliance, and that limits the number of guests which can be converted in parallel, because each guest's disk must be attached to the appliance while being copied.</p> <h3>OpenStack: Authentication</h3>
<p>Converting to OpenStack requires access to the tenant (non-admin) API endpoints. You will need to either set up your &quot;$OS_*&quot; environment variables or use output options on the virt-v2v command line to authenticate with OpenStack.</p>
<p>For example:</p>

<pre> export OS_USERNAME=admin
</pre>
<p>or:</p>

<pre> virt-v2v [...] -o openstack -oo os-username=admin
</pre>
<p>are equivalent, and have the same effect as using <i>--os-username</i> on the command line of OpenStack tools.</p>
<p>Normally there is a file called <i>overcloudrc</i> or <i>keystonerc_admin</i> which you can simply &quot;source&quot; to set everything up.</p>
<p>If you need to copy <i>overcloudrc</i> to another machine, check if it references the &quot;OS_CLOUD&quot; environment variable. If so, you may have to copy the <i>clouds.yaml</i> file from <i>/etc/openstack/</i> or <i>$HOME</i><i>/.config/openstack/</i> to the other machine as well. See the section &quot;CLOUD CONFIGURATION&quot; in the openstack CLI manual.</p> <h3>OpenStack: Running as root</h3>
<p>Because virt-v2v must access Cinder volumes which are presented as <i>/dev</i> devices to the conversion appliance, virt-v2v must usually run as root in <i>-o openstack</i> mode.</p>
<p>If you use &quot;sudo&quot; to start virt-v2v and you are using environment variables for authentication, remember to use the &quot;sudo -E&quot; option to preserve the environment.</p> <h3>OpenStack: Guest ID</h3>
<pre> virt-v2v [...] -o openstack -oo guest-id=123-456-7890
</pre>
<p>You may optionally specify <i>-oo guest-id=...</i> on the command line. The ID (which can be any string) is saved on each Cinder volume in the &quot;virt_v2v_guest_id&quot; volume property.</p>
<p>This can be used to find disks associated with a guest, or to associate which disks are related to which guests when converting many guests.</p> <h3>OpenStack: Ignore server certificate</h3>
<p>Using <i>-oo verify-server-certificate=false</i> you can tell the openstack client to ignore the server certificate when connecting to the OpenStack API endpoints. This has the same effect as passing the <i>--insecure</i> option to the &quot;openstack&quot; command.</p> <h3>OpenStack: Converting a guest</h3>
<p>The final command to convert the guest, running as root, will be:</p>

<pre> # virt-v2v [-i options ...] \
       -o openstack -oo server-id=NAME|UUID [-oo guest-id=ID]
</pre>
<p>If you include authentication options on the command line then:</p>

<pre> # virt-v2v [-i options ...] \
       -o openstack -oo server-id=NAME|UUID -oo os-username=admin [etc]
</pre> <h3>OpenStack: Booting the guest</h3>
<p>Guests are converted as Cinder volume(s) (one volume per disk in the original guest). To boot them use the &quot;openstack server create --volume&quot; option:</p>

<pre> $ openstack volume list
 +--------------------------------------+---------------+-----------+
 | ID                                   | Name          | Status    |
 +--------------------------------------+---------------+-----------+
 | c4d06d15-22ef-462e-9eff-ab54ab285a1f | fedora-27-sda | available |
 +--------------------------------------+---------------+-----------+
 $ openstack server create \
       --flavor x1.small \
       --volume c4d06d15-22ef-462e-9eff-ab54ab285a1f \
       myguest
 $ openstack console url show myguest
</pre> <h3>OpenStack: Other conversion options</h3>
<p>To specify the Cinder volume type, use <i>-os</i>. If not specified then no Cinder volume type is used.</p>
<p>The following options are <b>not</b> supported with OpenStack: <i>-oa</i>, <i>-of</i>.</p> <h2>OUTPUT TO GLANCE</h2>
<p>Note this is a legacy option. In most cases you should use &quot;OUTPUT TO OPENSTACK&quot; instead.</p>
<p>To output to OpenStack Glance, use the <i>-o glance</i> option.</p>
<p>This runs the <b><a href="/docs/linux/man/1-glance/">glance</a></b>(1) CLI program which must be installed on the virt-v2v conversion host. For authentication to work, you will need to set &quot;OS_*&quot; environment variables. See &quot;OpenStack: Authentication&quot; above.</p>
<p>Virt-v2v adds metadata for the guest to Glance, describing such things as the guest operating system and what drivers it requires. The command &quot;glance image-show&quot; will display the metadata as &quot;Property&quot; fields such as &quot;os_type&quot; and &quot;hw_disk_bus&quot;.</p> <h3>Glance and sparseness</h3>
<p>Glance image upload doesn’t appear to correctly handle sparseness. For this reason, using qcow2 will be faster and use less space on the Glance server. Use the virt-v2v <i>-of qcow2</i> option.</p> <h3>Glance and multiple disks</h3>
<p>If the guest has a single disk, then the name of the disk in Glance will be the name of the guest. You can control this using the <i>-on</i> option.</p>
<p>Glance doesn’t have a concept of associating multiple disks with a single guest, and Nova doesn’t allow you to boot a guest from multiple Glance disks either. If the guest has multiple disks, then the first (assumed to be the system disk) will have the name of the guest, and the second and subsequent data disks will be called &quot;<i>guestname</i>-disk2&quot;, &quot;<i>guestname</i>-disk3&quot; etc. It may be best to leave the system disk in Glance, and import the data disks to Cinder.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), <b><a href="/docs/linux/man/1-glance/">glance</a></b>(1) https://docs.openstack.org/python-openstackclient/latest/cli/man/openstack.html.</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
