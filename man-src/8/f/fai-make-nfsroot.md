---
title: "fai-make-nfsroot(8)"
name: "fai-make-nfsroot"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fai-make-nfsroot/"
description: "fai-make-nfsroot – create the FAI nfsroot directory"
---

<p>fai-make-nfsroot – create the FAI nfsroot directory</p> <h2>SYNOPSIS</h2>
<pre><code>fai-make-nfsroot [options]</code></pre><h2>DESCRIPTION</h2>
<p>Create the FAI nfsroot directory as pointed by $NFSROOT in the config_file. This directory is necessary for the installation of Debian on remote clients using the FAI package. The config_file location is discussed in the OPTIONS below.</p>
<p>The exit code returned is 0 if all commands to build the root directory exited successfully and &gt;0 if an error occurs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Adjust a generic nfsroot. Add resolv.conf, add host entries, and/or set the root password.</dd> 
<dt><b>-B BASETGZ</b></dt> 
<dd>Use specified file as base file (can be base.tar.zst, base.tzst , base.tar.xz, base.txz) for the nfsroot. This avoids calling debootstrap and therefore reduces the buildtime for the nfsroot.</dd> 
<dt><b>-c, --class <i>CLASS</i>[,<i>CLASS</i>]</b></dt> 
<dd>Add these classes to the internal list of classes. This is usually not necessary.</dd> 
<dt><b>-C CFDIR</b></dt> 
<dd>Use CFDIR as configuration directory. Default is /etc/fai. You can also set the environment variable FAI_ETC_DIR.</dd> 
<dt><b>-f</b></dt> 
<dd>Force overwriting an existing nfsroot. By default fai-make-nfsroot aborts if the configuration variable NFSROOT points to a directory which already exists. To force overwriting (and therefore rebuilding) the existing nfsroot use this option. Note: To update and therefore preserve an existing nfsroot see option -k.</dd> 
<dt><b>-g</b></dt> 
<dd>Create a generic nfsroot. Remove most install server specific data from nfsroot. See also -a.</dd> 
<dt><b>-K</b></dt> 
<dd>Remove all kernels from NFSROOT.</dd> 
<dt><b>-k</b></dt> 
<dd>Install additional packages defined in /etc/fai/NFSROOT into the nfsroot. Also copies all kernels from the nfsroot to the directory $TFTPROOT. You can use this option, to upgrade all packages inside the nfsroot.</dd> 
<dt><b>-N</b></dt> 
<dd>Additionally install non-free packages defined in the NONFREE section of /etc/fai/NFSROOT.</dd> 
<dt><b>-P</b></dt> 
<dd>Preserve ssh configs including the keys of the root account and also the ssh host keys from inside the nfsroot when creating a new nfsroot.</dd> 
<dt><b>-p</b></dt> 
<dd>Preserve ssh configs including the keys of the root account. This will not preserve the ssh host keys inside the nfsroot when creating a new nfsroot.</dd> 
<dt><b>-s</b></dt> 
<dd>Create a smaller nfsroot. Do not install packages defined in /etc/fai/NFSROOT in the FULL section.</dd> 
<dt><b>-v</b></dt> 
<dd>Create verbose output on stdout.</dd> 
<dt><b>-h</b></dt> 
<dd>Show simple help.</dd> 
<dt><b>-z</b></dt> 
<dd>Use zstd for compressing the base.tar file which is much faster than xz. Default is to use xz.  </dd>
</dl> <h2>NOTES</h2>
<p>If you do not use NFS, you may still use the NFSROOT directory as a staging point for building the base installation tarball.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-exports/">exports</a></i>(5), <i><a href="/docs/linux/man/8-nfsd/">nfsd</a></i>(8), <i>fai-setup</i>(8)</p>
<p>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use fai-make-nfsroot. The FAI homepage is https://fai-project.org.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/fai/fai.conf</i></dt> 
<dd>The FAI configuration file.</dd> 
<dt><i>/etc/fai/nfsroot.conf</i></dt> 
<dd>The configuration file for fai-make-nfsroot.</dd> 
<dt><i>/etc/fai/nfsroot-hooks/</i></dt> 
<dd>Directory containing shell scripts (using LSB namespaces) to be sourced at the end of fai-make-nfsroot for additional configuration of the nfsroot. Can be changed with NFSROOT_HOOKS.</dd> 
<dt><i>/etc/fai/apt/sources.list</i></dt> 
<dd>Copy this file to the NFSROOT.</dd> 
<dt><i>/etc/fai/apt/keys/*.gpg</i></dt> 
<dd>Repository keys in .gpg format found here will be installed into the NFSROOT.</dd> 
<dt><i>/var/log/fai/variables</i></dt> 
<dd>The script will write the values of FAI_VERSION and NFSROOT to this file.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
