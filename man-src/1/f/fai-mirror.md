---
title: "fai-mirror(1)"
name: "fai-mirror"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fai-mirror/"
description: "fai-mirror – create and manage a partial mirror for FAI"
---

<p>fai-mirror – create and manage a partial mirror for FAI</p>
 <h2>SYNOPSIS</h2>
<pre><code>fai-mirror [OPTION]... DIRECTORY</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a partial mirror of Debian packages. It can be used to create the fai CD or as a local mirror when you can't download the whole Debian mirror. By default the mirror will contain all packages of all classes used in the configuration space (/srv/fai/config/package_config).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a ARCH</b></dt> 
<dd>Download packages from architecture ARCH. If not specified, use native architecture of host.</dd> 
<dt><b>-B</b></dt> 
<dd>Do not add packages included in base.tar.xz and packages defined in /etc/fai/NFSROOT to the mirror. By default all these packages are included in the mirror. This will explicitly remove packages from the mirror that are already in base.tar.xz. You should not this flag if your nfsroot is old and newer versions of the packages included in base.tar.xz should be included into the mirror.</dd> 
<dt><b>-b</b></dt> 
<dd>Create the mirror only from packages names in /srv/fai/config. Do not include packages from /etc/fai/NFSROOT, but also do not remove packages that are in base.tar.xz. This is useful if your partial mirror does not match the Linux distribution of the nfsroot, or if you do not have a nfsroot yet.</dd> 
<dt><b>-C CFDIR</b></dt> 
<dd>Use CFDIR as the configuration directory. Default is /etc/fai. You can also set the environment variable FAI_ETC_DIR.</dd> 
<dt><b>-c </b><i>CLASS[,CLASS]</i></dt> 
<dd>Use only this list of classes for building the mirror. Can't be used in conjunction with -x.</dd> 
<dt><b>-h</b></dt> 
<dd>Show simple help and version.</dd> 
<dt><b>-G</b></dt> 
<dd>Create a generic mirror. This option is passed to install_packages. Often used with -I. Only omit -G if you need the package mirror for this exact list of FAI classes.</dd> 
<dt><b>-I</b></dt> 
<dd>Ignore conflicts in package dependencies. <p>This helps downloading packages in one go that define a conflict to each other (for e.g. grub-pc and grub-efi). Another way is to set -m1, which also avoids package conflicts but will be slower.</p> </dd> 
<dt><b>-m </b><i>MAX</i></dt> 
<dd>Set the number of packages to NUM. This overwrites the variable MAXPACKAGES.</dd> 
<dt><b>-x </b><i>CLASS[,CLASS]</i></dt> 
<dd>Exclude these classes. Do not add the packages of these classes to the mirror.</dd> 
<dt><b>-s DIRECTORY</b></dt> 
<dd>Override the value of FAI_CONFIGDIR set in nfsroot.conf.</dd> 
<dt><b>-P FILE</b></dt> 
<dd>Copy an APT preferences file into the cache config before creating the mirror. Using this you can set pin priority for packages to a certain release.</dd> 
<dt><b>-p</b></dt> 
<dd>Preserve existing sources.list. NOT YET IMPLEMENTED.</dd> 
<dt><b>-V</b></dt> 
<dd>Read variable definitions from class/*.var if used in package_config/&lt;classes&gt;.</dd> 
<dt><b>-v</b></dt> 
<dd>Create verbose output.  </dd>
</dl> <h2>EXAMPLES</h2><p> $ fai-mirror -v /files/scratch/mirror</p>
<p>Creates a partial mirror in the directory /files/scratch/mirror using all classes.</p>
<p> <br/> $ fai-mirror -v -cDEFAULT,DEMO /debmirror</p>
<p>Creates a partial mirror containing all packages used in the classes DEFAULT and DEMO.</p>
<p> <br/> $ fai-mirror -v -cDEFAULT,DEBIAN,DEMO,AMD64,GRUB_PC /srv/debmirror-amd64</p>
<p>This will create a mirror including packages for the amd64 architecture defined for the classes specified. You can also run this on a non amd64 host.</p>
<p> <br/> $ fai-mirror -v -xARM64,ROCKY,UBUNTU,NOBLE,LIVEISO,CLOUD,STANDARD /tmp/large</p>
<p>This builds a mirror that is used for the large FAI ISO that's available on the projects home page.</p>
 <h2>NOTES</h2>
<p>You only need root permissions if you access the official Debian mirror via NFS. By default, the variable MAXPACKAGES is set to 1, so conflicting packages can also be added to the mirror. Setting this to a higher number (e.g. 99999) reduces the time for creating the mirror, but some packages may be missing.</p>
 <h2>SEE ALSO</h2>
<p>This program is part of FAI (Fully Automatic Installation). The FAI homepage is https://fai-project.org.</p>
<dl> 
<dt><b>fai-make-nfsroot</b>(8), <b>install_packages</b>(8)</dt> 

</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/fai/fai.conf</i></dt> 
<dd>The FAI configuration file.  </dd> 
<dt><i>/etc/fai/nfsroot.conf</i></dt> 
<dd>The FAI configuration file for the nfsroot.</dd> 
<dt><i>/etc/fai/apt/sources.list</i></dt> 
<dd>Package resource definition for FAI.</dd> 
<dt><i>/srv/fai/config/package_config/</i></dt> 
<dd>The FAI package configuration directory. This directory is defined by the variable FAI_CONFIGDIR.</dd> 
<dt><i>$NFSROOT/var/tmp/base-pkgs.lis</i></dt> 
<dd>The list of packages included in base.tar.xz inside the nfsroot.</dd> 
<dt><i>$NFSROOT/var/tmp/packages.nfsroot</i></dt> 
<dd>Additional packages that were added to the nfsroot by the configuration file /etc/fai/NFSROOT.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
