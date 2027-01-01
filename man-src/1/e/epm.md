---
title: "epm(1)"
name: "epm"
section: "1"
letter: "e"
url: "/docs/linux/man/1-epm/"
description: "epm – create software packages."
---

<p>epm – create software packages.</p> <h2>SYNOPSIS</h2>
<pre><code>epm [ -a architecture ] [ -f format ] [ -g ] [ -k ] [ -m name ] [ -n[mrs] ] [ -s setup.ext ] [ --depend ] [ --help ] [ --keep-files ] [ --output-dir directory ] [ --setup-image setup.ext ] [ --setup-program /foo/bar/setup ] [ --setup-types setup.types ] [ --uninstall-program /foo/bar/uninst ] [ -v ] [ name=value name=value ] product [ listfile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>epm</b>(1) generates software packages complete with installation, removal, and (if necessary) patch scripts. Unless otherwise specified, the files required for <i>product</i> are read from a file named &quot;<i>product</i>.list&quot;.</p> <h2>OPTIONS</h2>
<p>The following options are recognized:</p>
<dl> 
<dt><b>-a </b><i>architecture</i></dt> 
<dd>Specifies the actual architecture for the software. Without this option the generic processor architecture is used (&quot;intel&quot;, &quot;sparc&quot;, &quot;mips&quot;, etc.)</dd> 
<dt><b>-f bsd</b></dt> 
<dd>Generate a BSD distribution suitable for installation on a FreeBSD, NetBSD, or OpenBSD system.</dd> 
<dt><b>-f deb</b></dt> 
<dd>Generate a Debian distribution suitable for installation on a Debian-based Linux system.</dd> 
<dt><b>-f native</b></dt> 
<dd>Generate a native distribution. This uses <i>deb</i> or <i>rpm</i> for Linux, <i>bsd</i> for FreeBSD, NetBSD, and OpenBSD, and <i>macos</i> for macOS. All other operating systems default to the <i>portable</i> format.</dd> 
<dt><b>-f macos</b></dt> 
 
<dt><b>-f macos-signed</b></dt> 
<dd>Generate a macOS software package. The <i>macos-signed</i> format uses the signing identity in the EPM_SIGNING_IDENTITY environment variable.</dd> 
<dt><b>-f portable</b></dt> 
<dd>Generate a portable distribution based on shell scripts and tar files. The resulting distribution is installed and removed the same way on all operating systems. [default]</dd> 
<dt><b>-f rpm</b></dt> 
 
<dt><b>-f rpm-signed</b></dt> 
<dd>Generate a Red Hat Package Manager (&quot;RPM&quot;) distribution suitable for installation on an RPM-based Linux system. The <i>rpm-signed</i> format uses the GPG private key you have defined in the ~/.rpmmacros file.</dd> 
<dt><b>-g</b></dt> 
<dd>Disable stripping of executable files in the distribution.</dd> 
<dt><b>-k</b></dt> 
<dd>Keep intermediate (spec, etc.) files used to create the distribution in the distribution directory.</dd> 
<dt><b>-m </b><i>name</i></dt> 
<dd>Specifies the platform name as a string. The default is to use the auto-generated name from the <i>-n</i> option.</dd> 
<dt><b>-n</b>[<i>mrs</i>]</dt> 
<dd>Specifies the operating system and machine information that is included in the package name. Distributions normally are named &quot;product-version-system-release-machine.ext&quot; and &quot;product-version-system-release-machine-patch.ext&quot; for patch distributions. The &quot;system-release-machine&quot; information can be customized or eliminated using the appropriate trailing letters. Using <i>-n</i> by itself will remove the &quot;system-release-machine&quot; string from the filename entirely. The letter 'm' includes the architecture (machine). The letter 'r' includes the operating system version (release). The letter 's' includes the operating system name.</dd> 
<dt><b>-v</b></dt> 
<dd>Increases the amount of information that is reported. Use multiple v's for more verbose output.</dd> 
<dt><b>--depend</b></dt> 
<dd>Lists the dependent (source) files for all files in the package.</dd> 
<dt><b>--output-dir </b><i>directory</i></dt> 
<dd>Specifies the directory for output files. The default directory is based on the operating system, version, and architecture.</dd> 
<dt><b>-s </b><i>setup.ext</i></dt> 
 
<dt><b>--setup-image </b><i>setup.ext</i></dt> 
<dd>Include the ESP Software Wizard with the specified image file with the distribution. This option is currently only supported by portable distributions.</dd> 
<dt><b>--setup-program </b><i>/foo/bar/setup</i></dt> 
<dd>Specifies the setup executable to use with the distribution. This option is currently only supported by portable distributions.</dd> 
<dt><b>--setup-types </b><i>setup.types</i></dt> 

</dl>
<p>Specifies the <i>setup.types</i> file to include with the distribution. This option is currently only supported by portable distributions.</p>
<dl> 
<dt><b>--uninstall-program </b><i>/foo/bar/uninst</i></dt> 
<dd>Specifies the uninst executable to use with the distribution. This option is currently only supported by portable distributions.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables are supported by <b>epm</b>:</p>
<dl> 
<dt><b>EPM_SIGNING_IDENTITY</b></dt> 
<dd>The common name that should be used when signing a package.</dd>
</dl> <h2>LIST FILES</h2>
<p>The EPM list file format is now described in the <i>epm.list(5)</i> man page.</p> <h2>SEE ALSO</h2>
<p><b>epminstall</b>(1), <b>mkepmlist</b>(1), <b>epm.list</b>(5), <b><a href="/docs/linux/man/1-setup/">setup</a></b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2020 by Michael R Sweet, All Rights Reserved. Copyright © 2020 by Jim Jagielski, All Rights Reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>
<p> <br/> http://www.apache.org/licenses/LICENSE-2.0</p>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p>
