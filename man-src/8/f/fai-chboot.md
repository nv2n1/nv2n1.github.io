---
title: "fai-chboot(8)"
name: "fai-chboot"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fai-chboot/"
description: "fai-chboot – manage the network boot configuration files"
---

<p>fai-chboot – manage the network boot configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>fai-chboot [OPTION]... KERNELNAME HOST...
fai-chboot -l[e|d|t|o|g] [PATTERN]
fai-chboot -e HOST...
fai-chboot -d HOST...
fai-chboot -c HOST|TEMPLATE HOST|TEMPLATE...
fai-chboot -i [OPTION]... HOST...
fai-chboot -I [OPTION]... HOST...
fai-chboot -a [ACTION]... HOST...</code></pre><h2>DESCRIPTION</h2>
<p>This command creates the configuration files for network booting using pxelinux and DHCP.</p>
<p>KERNELNAME is the file name of the kernel that will be booted. This kernel will mount the root filesystem via NFS. You can add additional kernel parameters and define some FAI specific flags. For each host one configuration file is created. The file name of the configuration file is its IP address in upper case hexadecimal or its MAC address with the prefix &quot;01-&quot;. HOST can be a host name, an IP or a MAC address or the keyword &quot;default&quot;.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a </b><i>action</i></dt> 
<dd>Same as -i but also sets FAI_ACTION.</dd> 
<dt><b>-B</b></dt> 
<dd>Set default values for FAI_FLAGS. This is the same as -f verbose,sshd,reboot</dd> 
<dt><b>-c</b></dt> 
<dd>Copy an existing config file (called template) to one or more hosts and enable them for network booting. fai-chboot performs these substitutions if you use $IP or $HOST in your template: <p>$IP : the IP address as dotted decimal</p> <p>$HOST : the assigned hostname</p>  </dd> 
<dt><b>-C </b><i>CFDIR</i></dt> 
<dd>Use CFDIR as the configuration directory. Default is /etc/fai. You can also set the environment variable FAI_ETC_DIR.</dd> 
<dt><b>-D </b><i>DIR</i></dt> 
<dd>Set the directory for the network boot configuration to DIR. The default value is /srv/tftp/fai/pxelinux.cfg/.</dd> 
<dt><b>-d</b></dt> 
<dd>Disable the PXE configuration for the specific HOST. This renames the config file adding the suffix .disable to it, making PXE boot fall back to the default.</dd> 
<dt><b>-e</b></dt> 
<dd>Re-enable network booting for HOST. This renames the config file removing the suffix .disable from it, so the next time it uses its own PXE configuration.</dd> 
<dt><b>-E</b></dt> 
<dd>Add FAI_FLAG initial. This causes setup-storage to disable preserving partitions. This may erase (therefore option E) data on the disk.</dd> 
<dt><b>-f </b><i>fai_flags</i></dt> 
<dd>Set FAI_FLAGS. The flags must be comma separated.</dd> 
<dt><b>-F</b></dt> 
<dd>Set default values for FAI_FLAGS. This is the same as -f verbose,sshd,createvt</dd> 
<dt><b>-h</b></dt> 
<dd>Show simple help and version.</dd> 
<dt><b>-i</b></dt> 
<dd>Set parameters for booting the FAI install kernel (proper initrd, boot from nfs). This does not set FAI_ACTION</dd> 
<dt><b>-I</b></dt> 
<dd>Same as -i but also sets FAI_ACTION=install. So a fully automatic installation will be performed. ATTENTION! This will erase most of the data on the local disks of the install clients.</dd> 
<dt><b>-k </b><i>parameters</i></dt> 
<dd>Set kernel append parameters.</dd> 
<dt><b>-l</b></dt> 
<dd>List the configuration for all hosts in short format. If PATTERN is given, list only hosts matching PATTERN. Lists hostname, FAI_ACTION, kernel name and IP address in hex. Use <b>-le</b>, to list only enabled hosts, <b>-ld</b> to list only disabled hosts, <b>-lt</b> to list only templates, <b>-lo</b> to list only hosts that do not match any of the previous categories, and <b>-lg</b> to list the configuration for all hosts, sorted and ordered by groups (enabled, disabled, templates, others). Note that a combination of multiple <b>-l</b> options is not supported and that in listing mode no other action will be performed.</dd> 
<dt><b>-L</b></dt> 
<dd>List the configuration for all hosts. Also list the kernel append parameters. If PATTERN is given, list only hosts matching PATTERN.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not create configuration but show what would be done. This also enables the verbose flag.</dd> 
<dt><b>-o</b></dt> 
<dd>Do localboot via PXE. Do not boot via network card, but use next boot device which is specified in the BIOS. Normally this is the local disk.</dd> 
<dt><b>-p</b></dt> 
<dd>Preserve existing config files. The default is to overwrite an existing config file.</dd> 
<dt><b>-P</b></dt> 
<dd>Add the pxelinux option IPAPPEND 6 to the config file. This will add the two variables BOOTIF and SYSUUID to the kernel command line, that are also defined as variables inside FAI. <p>Example: BOOTIF=01-08-00-27-12-34-56 SYSUUID=00234567-1111-2222-3333-123456789000</p> </dd> 
<dt><b>-q</b></dt> 
<dd>Query the absolute path and filename of the PXE configuration file for a host or a list of hosts.</dd> 
<dt><b>-s </b><i>PATTERN</i></dt> 
<dd>Match PATTERN to determine which kernel and initrd to use. Useful if multiple kernel versions are available.</dd> 
<dt><b>-S</b></dt> 
<dd>Same as -i but also sets FAI_ACTION=sysinfo.</dd> 
<dt><b>-u </b><i>URL</i></dt> 
<dd>Set FAI_CONFIG_SRC to URL. Setting this variable is mandatory for the operation of FAI. See fai.conf(5) for the format of this variable.</dd> 
<dt><b>-U </b><i>URL</i></dt> 
<dd>Add URL to kernel and initrd file names. lpxelinux.0 can use FTP and HTTP for getting these files.</dd> 
<dt><b>-v</b></dt> 
<dd>Create verbose output.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>fai-chboot -l</dt> 
<dd>List the configuration for all hosts.</dd> 
<dt>fai-chboot -FSPv -u nfs://faiserver/srv/fai/config atom02</dt> 
<dd>The host atom02 will boot the FAI install kernel but with FAI_ACTION sysinfo.</dd> 
<dt>fai-chboot -l tmpl</dt> 
<dd>All templates are listed.</dd> 
<dt>fai-chboot -IBPv -u nfs://faiserver/srv/fai/config atom02</dt> 
<dd>The host atom02 will be installed. ATTENTION! All data on the local hard disks are lost in most cases, because we want to install a new system. After the installation the host automatically reboots.</dd> 
<dt>fai-chboot -vSP -s6.1 atom04</dt> 
<dd>Booting kernel vmlinuz-6.1.0-22-amd64 <br/> append initrd=initrd.img-6.1.0-22-amd64 ip=dhcp <p>atom04 has 1.2.3.4 in hex 01020304 <br/> Writing file /srv/tftp/fai/pxelinux.cfg/01020304 for faiserver</p> </dd> 
<dt>fai-chboot -IFv -u nfs://faiserver/srv/fai/clusterconf node03</dt> 
<dd>node03 will be installed using the configuration space /srv/fai/clusterconf, which is mounted from faiserver via NFS.</dd> 
<dt>fai-chboot memtest86+ atom02</dt> 
<dd>The host atom02 will boot the memory test. Install the package memtest86+ and copy the executable memtest86+.bin to /srv/tftp/fai without the .bin suffix.</dd> 
<dt>fai-chboot -o default</dt> 
<dd>All hosts, that do not have a PXE configuration for their IP-address will do a localboot, i.e. booting from local disk.</dd> 
<dt>fai-chboot -vc lenny64 james007</dt> 
<dd>This command will tell the host james007 to use the template called lenny64. Beforehand, you have to manually create the template and save it to /srv/tftp/fai/pxelinux.cfg/lenny64.tmpl.</dd> 
<dt>fai-chboot -iFPv atom02 atom03 dom kueppers</dt> 
<dd>The hosts atom02, atom03, dom and kueppers will boot the FAI install kernel. FAI_ACTION will not be set unless specified with option -k or -I. You can also use the script class/LAST.var on the install server to set FAI_ACTION.</dd> 
<dt>fai-chboot -IFv -U http://faiserver/fai -u nfs://faiserver/srv/fai/config demohost</dt> 
<dd>The host demohost will receive the kernel and initrd via the HTTP (which is much faster than using tftp). On the faiserver you have to run a web server and create a symlink using: <br/> $ ln -s /srv/tftp/fai /var/www/html/fai</dd>
</dl> <h2>NOTES</h2>
<p>Currently only PXE boot is supported but also with UEFI.</p>
 <h2>SEE ALSO</h2>
<p><i>/usr/share/doc/syslinux/pxelinux.doc.gz</i> The pxelinux documentation.</p>
<dl> 
<dt>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use fai-chboot. The FAI homepage is https://fai-project.org.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
