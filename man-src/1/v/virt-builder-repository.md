---
title: "virt-builder-repository(1)"
name: "virt-builder-repository"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-builder-repository/"
description: "virt-builder-repository – Build virt-builder source repository easily"
---

<p>virt-builder-repository – Build virt-builder source repository easily</p> <h2>SYNOPSIS</h2>
<pre><code> virt-builder-repository /path/to/repository
    [-i|--interactive] [--gpg-key KEYID]</code></pre><h2>DESCRIPTION</h2>
<p>Virt-builder is a tool for quickly building new virtual machines. It can be configured to use template repositories. However creating and maintaining a repository involves many tasks which can be automated. virt-builder-repository is a tool helping to manage these repositories.</p>
<p>Virt-builder-repository loops over the files in the directory specified as argument, compresses the files with a name ending by &quot;qcow2&quot;, &quot;raw&quot;, &quot;img&quot; or without extension, extracts data from them and creates or updates the &quot;index&quot; file.</p>
<p>Some of the image-related data needed for the index file can’t be computed from the image file. virt-builder-repository first tries to find them in the existing index file. If data are still missing after this, they are prompted in interactive mode, otherwise an error will be triggered.</p>
<p>If a &quot;KEYID&quot; is provided, the generated index file will be signed with this GPG key.</p> <h2>EXAMPLES</h2> <h3>Create the initial repository</h3>
<p>Create a folder and copy the disk image template files in it. Then run a command like the following one:</p>

<pre> virt-builder-repository --gpg-key &quot;joe@hacker.org&quot; -i /path/to/folder
</pre>
<p>Note that this example command runs in interactive mode. To run in automated mode, a minimal index file needs to be created before running the command containing sections like this one:</p>

<pre> [template_id]
 file=template_filename.qcow.xz
</pre>
<p>The file value needs to match the image name extended with the &quot;.xz&quot; suffix if the <i>--no-compression</i> parameter is not provided or the image name if no compression is involved. Other optional data can be prefilled. Default values are computed by inspecting the disk image. For more information, see &quot;Creating and signing the index file&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1).</p> <h3>Update images in an existing repository</h3>
<p>In this use case, a new image or a new revision of an existing image needs to be added to the repository. Place the corresponding image template files in the repository folder.</p>
<p>To update the revision of an image, the file needs to have the same name than the existing one (without the &quot;xz&quot; extension).</p>
<p>As in the repository creation use case, a minimal fragment can be added to the index file for the automated mode. This can be done on the signed index even if it may sound a strange idea: the index will be signed again by the tool.</p>
<p>To remove an image from the repository, just remove the corresponding image file before running virt-builder-repository.</p>
<p>Then running the following command will complete and update the index file:</p>

<pre> virt-builder-repository --gpg-key &quot;joe@hacker.org&quot; -i /path/to/folder
</pre>
<p>virt-builder-repository works in a temporary folder inside the repository one. If anything wrong happens when running the tool, the repository is left untouched.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>--gpg</b> GPG</dt> 
<dd>Specify an alternate <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) (GNU Privacy Guard) binary. You can also use this to add gpg parameters, for example to specify an alternate home directory:  <pre> virt-builder-repository --gpg &quot;gpg --homedir /tmp&quot; [...]
    </pre> <p>This can also be used to avoid gpg asking for the key passphrase:</p>  <pre> virt-builder-repository --gpg &quot;gpg --passphrase-file /tmp/pass --batch&quot; [...]
    </pre> </dd> 
<dt><b>-K</b> KEYID</dt> 
 
<dt><b>--gpg-key</b> KEYID</dt> 
<dd>Specify the GPG key to be used to sign the repository index file. If not provided, the index will left unsigned. &quot;KEYID&quot; is used to identify the GPG key to use. This value is passed to gpg’s <i>--default-key</i> option and can thus be an email address or a fingerprint. <p><b>NOTE</b>: by default, virt-builder-repository searches for the key in the user’s GPG keyring.</p> </dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--interactive</b></dt> 
<dd>Prompt for missing data. Default values are computed from the disk image. <p>When prompted for data, inputting &quot;-&quot; corresponds to leaving the value empty. This can be used to avoid setting the default computed value.</p> </dd> 
<dt><b>--no-compression</b></dt> 
<dd>Don’t compress the template images.</dd> 
<dt><b>--machine-readable</b></dt> 
 
<dt><b>--machine-readable</b>=format</dt> 
<dd>This option is used to make the output more machine friendly when being parsed by other programs. See &quot;MACHINE READABLE OUTPUT&quot; below.</dd> 
<dt><b>--colors</b></dt> 
 
<dt><b>--colours</b></dt> 
<dd>Use ANSI colour sequences to colourize messages. This is the default when the output is a tty. If the output of the program is redirected to a file, ANSI colour sequences are disabled unless you use this option.</dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Don’t print ordinary progress messages.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable debug messages and/or produce verbose output. <p>When reporting bugs, use this option and attach the complete output to your bug report.</p> </dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>--wrap</b></dt> 
<dd>Wrap error, warning, and informative messages. This is the default when the output is a tty. If the output of the program is redirected to a file, wrapping is disabled unless you use this option.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd>
</dl> <h2>MACHINE READABLE OUTPUT</h2>
<p>The <i>--machine-readable</i> option can be used to make the output more machine friendly, which is useful when calling virt-builder-repository from other programs, GUIs etc.</p>
<p>Use the option on its own to query the capabilities of the virt-builder-repository binary. Typical output looks like this:</p>

<pre> $ virt-builder-repository --machine-readable
 virt-builder-repository
</pre>
<p>A list of features is printed, one per line, and the program exits with status 0.</p>
<p>It is possible to specify a format string for controlling the output; see &quot;ADVANCED MACHINE READABLE OUTPUT&quot; in <b>guestfs</b>(3).</p> <h2>EXIT STATUS</h2>
<p>This program returns 0 if successful, or non-zero if there was an error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) http://libguestfs.org/.</p> <h2>AUTHOR</h2>
<p>Cédric Bosdonnat mailto:cbosdonnat@suse.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2025 SUSE Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
