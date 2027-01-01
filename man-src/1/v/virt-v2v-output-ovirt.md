---
title: "virt-v2v-output-ovirt(1)"
name: "virt-v2v-output-ovirt"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-v2v-output-ovirt/"
description: "virt-v2v-output-ovirt – Using virt-v2v to convert guests to oVirt"
---

<p>virt-v2v-output-ovirt – Using virt-v2v to convert guests to oVirt</p> <h2>SYNOPSIS</h2>
<pre><code> virt-v2v [-i* options] -o ovirt-upload [-oc ENGINE_URL] -os STORAGE
                        [-op PASSWORD] [-of raw]
                        [-oo ovirt-cafile=FILE]
                        [-oo ovirt-cluster=CLUSTER]
                        [-oo ovirt-proxy]
                        [-oo ovirt-disk-uuid=UUID ...]
                        [-oo ovirt-verifypeer]
 virt-v2v [-i* options] -o ovirt -os [esd:/path|/path]
 virt-v2v [-i* options] -o vdsm
                        [-oo vdsm-image-uuid=UUID]
                        [-oo vdsm-vol-uuid=UUID]
                        [-oo vdsm-vm-uuid=UUID]
                        [-oo vdsm-ovf-output=DIR]</code></pre><h2>DESCRIPTION</h2>
<p>This page documents how to use <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) to convert guests to an oVirt management instance. There are three output modes that you can select, but only <i>-o ovirt-upload</i> should be used normally, the other two are deprecated:</p>
<dl> 
<dt><b>-o ovirt-upload</b> <b>-os</b> STORAGE</dt> 
<dd>Full description: &quot;OUTPUT TO OVIRT&quot; <p>This is the modern method for uploading to oVirt via the REST API. It requires oVirt ≥ 4.2.</p> </dd> 
<dt><b>-o ovirt</b> <b>-os</b> esd:/path</dt> 
 
<dt><b>-o ovirt</b> <b>-os</b> /path</dt> 
<dd>Full description: &quot;OUTPUT TO EXPORT STORAGE DOMAIN&quot; <p>This is the old method for uploading to oVirt via the Export Storage Domain (ESD). The ESD can either be accessed over NFS (using the <i>-os esd:/path</i> form) or if you have already NFS-mounted it somewhere specify the path to the mountpoint as <i>-os /path</i>.</p> <p>The Export Storage Domain was deprecated in oVirt 4, and so we expect that this method will stop working at some point in the future.</p> </dd> 
<dt><b>-o vdsm</b></dt> 
<dd>This is the old method used internally by the oVirt user interface. It is never intended to be used directly by end users.</dd>
</dl> <h2>OUTPUT TO OVIRT</h2>
<p>This new method to upload guests to oVirt directly via the REST API requires oVirt ≥ 4.2.</p>
<p>You need to specify <i>-o ovirt-upload</i> as well as the following extra parameters:</p>
<dl> 
<dt><i>-oc</i> &quot;https://ovirt-engine.example.com/ovirt-engine/api&quot;</dt> 
<dd>The URL of the REST API which is usually the server name with &quot;/ovirt-engine/api&quot; appended, but might be different if you installed oVirt Engine on a different path. <p>You can optionally add a username and port number to the URL. If the username is not specified then virt-v2v defaults to using &quot;admin@internal&quot; which is the typical superuser account for oVirt instances.</p> </dd> 
<dt><i>-of raw</i></dt> 
<dd>Currently you must use <i>-of raw</i> and you cannot use <i>-oa preallocated</i>. <p>These restrictions will be loosened in a future version.</p> </dd> 
<dt><i>-op</i> <i>password-file</i></dt> 
<dd>A file containing a password to be used when connecting to the oVirt engine. Note the file should contain the whole password, <b>without</b> <b>any trailing newline</b>, and for security the file should have mode 0600 so that others cannot read it.</dd> 
<dt><i>-os</i> &quot;ovirt-data&quot;</dt> 
<dd>The storage domain.</dd> 
<dt><i>-oo ovirt-cafile=</i><i>ca.pem</i></dt> 
<dd>The <i>ca.pem</i> file (Certificate Authority), copied from <i>/etc/pki/ovirt-engine/ca.pem</i> on the oVirt engine. <p>If <i>-oo ovirt-verifypeer</i> is enabled then this option can be used to control which CA is used to verify the client’s identity. If this option is not used then the system’s global trust store is used.</p> </dd> 
<dt><i>-oo ovirt-cluster=</i>&quot;CLUSTERNAME&quot;</dt> 
<dd>Set the oVirt Cluster Name. If not given it uses &quot;Default&quot;.</dd> 
<dt><i>-oo ovirt-disk-uuid=</i>&quot;UUID&quot;</dt> 
<dd>This option can used to manually specify UUIDs for the disks when creating the virtual machine. If not specified, the oVirt engine will generate random UUIDs for the disks. Please note that:</dd>
</dl> <ul> <li>you <b>must</b> pass as many <i>-oo ovirt-disk-uuid=UUID</i> options as the amount of disks in the guest</li> <li>the specified UUIDs must not conflict with the UUIDs of existing disks</li>
</ul> 
<dl> 
<dt><i>-oo ovirt-proxy</i></dt> 
<dd>Proxy the upload through oVirt Engine. This is slower than uploading directly to the oVirt node but may be necessary if you do not have direct network access to the nodes.</dd> 
<dt><i>-oo ovirt-verifypeer</i></dt> 
<dd>Verify the oVirt server’s identity by checking the server‘s certificate against the Certificate Authority.</dd>
</dl> <h2>OUTPUT TO EXPORT STORAGE DOMAIN</h2>
<p>This section only applies to the <i>-o ovirt</i> output mode. If you use virt-v2v from the oVirt user interface, then behind the scenes the import is managed by VDSM using the <i>-o vdsm</i> output mode (which end users should not try to use directly).</p>
<p>You have to specify <i>-o ovirt</i> and an <i>-os</i> option that points to the oVirt Export Storage Domain. You can either specify the NFS server and mountpoint, eg. &quot;-os ovirt-storage:/ovirt/export&quot;, or you can mount that first and point to the directory where it is mounted, eg. &quot;-os /tmp/mnt&quot;. Be careful not to point to the Data Storage Domain by accident as that will not work.</p>
<p>On successful completion virt-v2v will have written the new guest to the Export Storage Domain, but it will not yet be ready to run. It must be imported into oVirt using the UI before it can be used.</p>
<p>In oVirt ≥ 2.2 this is done from the Storage tab. Select the export domain the guest was written to. A pane will appear underneath the storage domain list displaying several tabs, one of which is &quot;VM Import&quot;. The converted guest will be listed here. Select the appropriate guest an click &quot;Import&quot;. See the oVirt documentation for additional details.</p>
<p>If you export several guests, then you can import them all at the same time through the UI.</p> <h3>Testing oVirt conversions</h3>
<p>If you do not have an oVirt instance to test against, then you can test conversions by creating a directory structure which looks enough like a oVirt Export Storage Domain to trick virt-v2v:</p>

<pre> uuid=`uuidgen`
 mkdir /tmp/ovirt
 mkdir /tmp/ovirt/$uuid
 mkdir /tmp/ovirt/$uuid/images
 mkdir /tmp/ovirt/$uuid/master
 mkdir /tmp/ovirt/$uuid/master/vms
 touch /tmp/ovirt/$uuid/dom_md
 virt-v2v [...] -o ovirt -os /tmp/ovirt
</pre> <h3>Debugging oVirt import failures</h3>
<p>When you export to the oVirt Export Storage Domain, and then import that guest through the oVirt UI, you may encounter an import failure. Diagnosing these failures is infuriatingly difficult as the UI generally hides the true reason for the failure.</p>
<p>There are several log files of interest:</p>
<dl> 
<dt><i>/var/log/vdsm/import/</i></dt> 
<dd>In oVirt ≥ 4.1.0, VDSM preserves the virt-v2v log file for 30 days in this directory. <p>This directory is found on the host which performed the conversion. The host can be selected in the import dialog, or can be found under the &quot;Events&quot; tab in oVirt administration.</p> </dd> 
<dt><i>/var/log/vdsm/vdsm.log</i></dt> 
<dd>As above, this file is present on the host which performed the conversion. It contains detailed error messages from low-level operations executed by VDSM, and is useful if the error was not caused by virt-v2v, but by VDSM.</dd> 
<dt><i>/var/log/ovirt-engine/engine.log</i></dt> 
<dd>This log file is stored on the oVirt server. It contains more detail for any errors caused by the oVirt GUI.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>AUTHOR</h2>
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
