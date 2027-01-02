---
title: "pbuilder(8)"
name: "pbuilder"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pbuilder/"
description: "pbuilder – personal package builder"
---

<p>pbuilder – personal package builder</p> <h2>SYNOPSIS</h2>
<p>pbuilder create [options]</p><p>pbuilder update [options]</p><p>pbuilder build [options] .dsc-file</p><p>pbuilder clean</p><p>pbuilder login [options]</p><p>pbuilder execute [options] -- script [script options]</p><p>pbuilder dumpconfig</p><p>pbuilder debuild [options]</p><h2>DESCRIPTION</h2>
<p>Front end program to the <b>pbuilder</b> suite of programs, used for creating and maintaining chroot environment and building Debian package in the chroot environment.</p>
 <h2>COMMANDS</h2>
<p><b>create</b></p>
<p>Creates a <b>base.tgz</b> for the specified distribution.</p>

<p><b>update</b> <br/> <b>up</b> <br/> <b>u</b></p>
<p>Updates the <b>base.tgz</b> for the specified distribution. Also, by specifying the <b>--override-config</b> option, it is possible to install a new apt-line using the given options and settings in the configuration file for the base.tgz.</p><p>For example, to switch the distribution of an existing base.tgz to sid, specify the <b>--distribution sid --override-config</b> options to update.</p> 
<p><b>build</b> <br/> <b>b</b></p>
<p>Builds the package specified by <i>.dsc-file</i> in the chroot environment created using the <b>base.tgz</b></p>

<p><b>clean</b></p>
<p>Cleans up the directory specified by the configuration <b>BUILDPLACE</b> and <b>APTCACHE</b> specified in <i>/etc/pbuilderrc</i></p>

<p><b>login</b> <br/> <b>l</b></p>
<p>Logs into the chroot, and cleaned up afterwards. Any changes you make will not be kept. Only use this for temporary and debugging purposes. Do not bind-mount filesystems directly inside the chroot. Use <b>--bindmounts</b> option to mount.</p>

<p><b>execute</b> <br/> <b>e</b></p>
<p>Execute a script or command inside the chroot, in a similar manner to <b>login</b></p><p>The file specified in the command-line argument will be copied into the chroot, and invoked.</p>
<p>The remaining arguments are passed on to the script.</p> 
<p><b>dumpconfig</b></p>
<p>Dumps configuration information, used for debugging.</p>

<p><b>debuild</b></p>
<p>Builds a Debian package from the Debian source directory. The current directory should have the usual <i>debian/</i> directory.</p><p>Same as <b>pdebuild --use-pdebuild-internal</b></p>  <h2>OPTIONS</h2>
<p>The command is followed by options of the form <b>--</b><i>option name</i> which will modify the semantics as explained below. They are applied from left-to-right, and when there are conflicting options, the rightmost options will have effect.</p>

<dl> 
<dt><b>--basetgz [</b><i>basetgz-location</i><b>]</b></dt> 
<dd>Specifies the location of <b>base.tgz</b> <p>This option will define the default distribution and apt-lines when used in <b>pbuilder update</b> and <b>pbuilder create</b></p>  </dd> 
<dt><b>--buildplace [</b><i>location of build</i><b>]</b></dt> 
<dd>Specifies the location where building and <b>base.tgz</b> updating and creation takes place. This is a temporary work directory. <p>A subdirectory of that directory using the current PID of the process is used.</p>  </dd> 
<dt><b>--buildresult [</b><i>location to put build result</i><b>]</b></dt> 
<dd>Specifies the location the build result gets into after building. The deb files and other files that have resulted from build is copied there. Note that the default value is not the current directory, or <b>..</b> but another place, <b>/var/cache/pbuilder/result</b> This is to avoid overwriting already existing deb files with the newly generated ones.  </dd> 
<dt><b>--mirror [</b><i>mirror location</i><b>]</b></dt> 
<dd>Specifies the URL of Debian mirror to be specified in <b>sources.list</b> inside the chroot. This option is only valid when distribution is being specified, for <b>update</b> and <b>build</b> targets. The format is something like: <i>http://http.us.debian.org/debian</i> which should point to your favourite mirror. <p>This option can optionally be omitted, and left blank, in which case, this part is skipped.</p> <p>Note that these URLs specified to pbuilder will be used from within the chroot, and specifying <b>file:/somewhere/</b> will most probably fail.</p>  </dd> 
<dt><b>--othermirror [</b><i>deb http://xxx/xxx/ ./ </i><b>|</b><i> other deb lines... </i><b>]</b></dt> 
<dd>The lines which is added to the sources.list, delimited with <b>|</b> Like <b>deb http://local/mirror stable main|deb file:/usr/local/mirror ./</b> <p>The deb lines here are the ones that will appear at the top of the <b>sources.list</b> inside the chroot. Be sure to follow the syntax rules of <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5). These lines appear at the beginning of the constructed sources file, so this is the place to list your <b>local</b> mirror sites; apt will then use them in preference to the ones listed in <b>--mirror .</b></p>  </dd> 
<dt><b>--distribution [</b><i>distribution</i><b>]</b></dt> 
<dd>Specifies the distribution used. The supported values are the ones debootstrap supports, plus experimental which is special cased in pbuilder. For instance you may use: <b>sid</b> or <b>experimental .</b>  </dd> 
<dt><b>--architecture [</b><i>architecture</i><b>]</b></dt> 
<dd>Specifies the <b>build architecture</b> (as described in <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1)). It'll be the architecture used when creating the chroot, defaults to the system one. The supported values are the ones debootstrap supports.  </dd> 
<dt><b>--host-arch [</b><i>architecture</i><b>]</b></dt> 
<dd>Specifies the <b>host architecture</b> (as described in <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1)). Defaults to the build architecture. Use this flag if you are interested in doing a cross architecture build. pbuilder will make sure the environment is correctly set up, including adding <i>nocheck</i> to <b>DEB_BUILD_OPTIONS</b> and <b>DEB_BUILD_PROFILES</b>.  </dd> 
<dt><b>--no-auto-cross</b></dt> 
<dd>Suppress automatic addition of <i>nocheck</i> to <b>DEB_BUILD_OPTIONS</b> and <b>DEB_BUILD_PROFILES</b> in case of cross-building. All the other configuration (adding the architecture to dpkg, updating the apt cache, installing the cross toolchain, passing --host-arch to dpkg-buildpackage, etc) is done nonetheless; specify this flag twice to prevent that from happening too.  </dd> 
<dt><b>--components [</b><i>components</i><b>]</b></dt> 
<dd>Specifies the default distribution components to use. eg. &quot;main contrib non-free&quot;. Default is &quot;main&quot;.  </dd> 
<dt><b>--override-config</b></dt> 
<dd>Specify to use different apt set up inside the chroot than it was used for creating the base.tgz. Specify this when you want to do <b>pbuilder update</b> with a different distribution target set up. <p><b>--distribution , --components , --mirror , --othermirror</b> options are only valid when <b>--override-config</b> option is specified in <b>update</b> target, or when <b>pbuilder create</b> is being called.</p>  </dd> 
<dt><b>--http-proxy [</b><i>proxy</i><b>]</b></dt> 
<dd>Specifies the http proxy URL. Something like <b>http://xxx.xxx.xxx.xxx:8080/</b> should do.  </dd> 
<dt><b>--use-network [</b><i>yes</i><b>|</b><i>no</i><b>]</b></dt> 
<dd>Specify <b>yes</b> when you do not want to disable network access during build. Network is not available on a Debian buildd, so you might want to keep the default of <b>no</b>. Disabling network access currently only works on Linux.  </dd> 
<dt><b>--aptcache [</b><i>location of retrieved package files</i><b>]</b></dt> 
<dd>Specifies the location where the packages downloaded by apt should be cached. Use <b>--aptcache &quot;&quot;</b> if you want caching to be turned off.  </dd> 
<dt><b>--debdelta</b></dt> 
<dd>This option is used in the <b>update</b> target, and enable the use of debdelta (if it is already installed, otherwise will be installed the first time this option is used).  </dd> 
<dt><b>--configfile [</b><i>configuration file to load</i><b>]</b></dt> 
<dd>Additional configuration file to read after all other configuration files have been read.   </dd> 
<dt><b>--hookdir [</b><i>location of user scripts</i><b>]</b></dt> 
<dd>Specifies the location where scripts for user intervention during the <b>create</b> and <b>update</b> process are stored. Scripts are executed inside the chroot. The script names must be in the form <b>X&lt;digit&gt;&lt;digit&gt;&lt;whatever-else-you-want&gt;</b> much like boot scripts. The scripts must be executable and may be either binaries or interpreted scripts. If it is a script in other than Bourne Shell or Perl, it is up to the user to ensure the interpreter was previously installed in the chrooted environment. Files ending in ~ or .bak are ignored. <p>Although it may not seem necessary, <b>pbuilder --update</b> does not invoke the hooks if <b>--hookdir</b> is empty, so if you want to avoid running hooks, run pbuilder with <b>--hookdir &quot;&quot;</b></p> <p>If there is a distribution hook, for example, if there was a file <b>sid</b> inside the hook directory, and the script was creating the chroot for <b>sid</b> distribution, pbuilder will call debootstrap with that as the 4th parameter in the chroot creation process. This allows for use of custom debootstrap hook script.</p> <p><b>A&lt;digit&gt;&lt;digit&gt;&lt;whatever-else-you-want&gt;</b> is for <b>build</b> target. It is executed before build starts; after unpacking the build system, and unpacking the source, and satisfying the build-dependency.</p> <p><b>B&lt;digit&gt;&lt;digit&gt;&lt;whatever-else-you-want&gt;</b> is executed after build system finishes building, successfully, before copying back the build result.</p> <p><b>C&lt;digit&gt;&lt;digit&gt;&lt;whatever-else-you-want&gt;</b> is executed after build failure, before cleanup.</p> <p><b>D&lt;digit&gt;&lt;digit&gt;&lt;whatever-else-you-want&gt;</b> is executed before unpacking the source inside the chroot, after setting up the chroot environment. Create $TMP, and $TMPDIR if necessary.</p> <p>This is called before build-dependency is satisfied. Also useful for calling <b>apt-get update</b></p> <p><b>E&lt;digit&gt;&lt;digit&gt;&lt;whatever-else-you-want&gt;</b> is executed after <b>pbuilder update</b> <br/> and <b>pbuilder create</b> finishes apt-get work with the chroot, before umounting kernel file systems (/proc) and creating the tarball from the chroot.</p> <p><b>F&lt;digit&gt;&lt;digit&gt;&lt;whatever-else-you-want&gt;</b> is executed just before user logs in, or program starts executing, after chroot is created in <b>login</b> or <b>execute</b> target.</p> <p><b>G&lt;digit&gt;&lt;digit&gt;&lt;whatever-else-you-want&gt;</b> is executed just after debootstrap finishes, and configuration is loaded, and pbuilder starts mounting /proc and invoking <b>apt-get install</b> in <b>create</b> target.</p> <p><b>H&lt;digit&gt;&lt;digit&gt;&lt;whatever-else-you-want&gt;</b> is executed just after unpacking the chroot, mounting proc and any bind mount specified in BINDMOUNTS. It's executed for every target that requires the unpacked chroot. It's useful if you want to dynamically change the chroot guts before anything starts using it.</p> <p><b>I&lt;digit&gt;&lt;digit&gt;&lt;whatever-else-you-want&gt;</b> is executed after build system finishes building, successfully, after copying back the build results.</p> <p>In your hook the following environment variables are available:</p> </dd>
</dl>
<p><i>PBUILDER_OPERATION</i> a string indicating which of the pbuilder command has been called. Possible values are <b>build</b>, <b>clean</b>, <b>create</b>, <b>debuild</b>, <b>dumpconfig</b>, <b>execute</b>, <b>login</b>, <b>update</b>.</p>
<p><i>BUILDDIR</i> the place where the build happens, the sources are inside a directory named <b>&lt;package&gt;-&lt;version&gt;</b>.</p>
<p><i>DISTRIBUTION</i> the name of the used distribution, as provided by the DISTRIBUTION config value, or the --distribution command line flag.</p>
<p><i>BUILD_ARCH</i> contains the build architecture, the architecture the package is building on.</p>
<p><i>HOST_ARCH</i> contains the host architecture, the architecture the package is building for.</p>

<dl> 
<dt><b>--debbuildopts [</b><i>options</i><b>]</b></dt> 
<dd> <p>List of options that are passed on to dpkg-buildpackage. Multiple flags are additive and are appended to the value of DEBBUILDOPTS as specified in pbuilderrc. To clear the list of options, pass the empty string, e.g. --debbuildopts &quot;&quot;.</p> <p>Multiple options are delimited with spaces, like --debbuildopts &quot;-j100 -E&quot;</p>  </dd> 
<dt><b>--profiles [</b><i>profile1[,profile2]</i><b>]</b></dt> 
<dd>Comma-separated list of build profiles to use during the build. It overrides a possible <i>DEB_BUILD_PROFILES</i> environment variable already defined.  </dd> 
<dt><b>--logfile [</b><i>file to log</i><b>]</b></dt> 
<dd>Specifies the logfile to create. The messages generated during execution will be written to the specified file, and the standard output.  </dd> 
<dt><b>--loglevel </b><i>I</i></dt> 
<dd>Specify how much output you want from pbuilder, valid values are <b>E</b> (errors only), <b>W</b> (errors and warnings), <b>I</b> (errors, warnings and informational) and <b>D</b> (everything including some debug messages).  </dd> 
<dt><b>--binary-arch</b></dt> 
<dd> <p>Specify to build only architecture specific targets instead of all targets. This instructs pbuilder to respect only Build-Depends, Build-Depends-Arch, Build-Conflicts, Build-Conflicts-Arch source relationships, and calls <i>dpkg-buildpackage</i> with <b>-B</b>.</p> <p>Setting <b>--debbuildopts</b> after this option will re-set some parts of the effects.</p> <p>Use this option rather than using <b>--debbuildopts -B</b>.</p>  </dd> 
<dt><b>--binary-indep</b></dt> 
<dd> <p>Specify to build only architecture independent targets instead of all targets. This instructs pbuilder to respect only Build-Depends, Build-Depends-Indep, Build-Conflicts, Build-Conflicts-Indep source relationships, and calls <i>dpkg-buildpackage</i> with <b>-A</b>.</p> <p>Setting <b>--debbuildopts</b> after this option will re-set some parts of the effect.</p> <p>Use this option rather than using <b>--debbuildopts -A</b>.</p>  </dd> 
<dt><b>--source-only-changes</b>,<b> --no-source-only-changes</b></dt> 
<dd>Specify whether or not to generate an additional .changes file for a source-only upload, whilst still producing a full .changes file for any binary packages built.  </dd> 
<dt><b>--bin-nmu [</b><i>changelog message</i><b>]</b></dt> 
<dd>Specify to build a binary-NMU instead of a standard package. This option takes the changelog message to pass to the binary-NMU package as parameter.  </dd> 
<dt><b>--bin-nmu-maintainer [</b><i>maintainer</i><b>]</b></dt> 
<dd>Specify the maintainer name and email address to be displayed in the changes file. If no maintainer is provided, it defaults to the last uploader.  </dd> 
<dt><b>--bin-nmu-version [</b><i>version number</i><b>]</b></dt> 
<dd>Specify the number to append to the version in the binary-NMU package. If no number is provided, it defaults to 1.  </dd> 
<dt><b>--bin-nmu-timestamp [</b><i>timestamp</i><b>]</b></dt> 
<dd>Specify the timestamp to use in the generated chagnelog entry. If no timestamp is provided, it defaults to current time. If you want to specify the time as a number of seconds since 1970-01-01 00:00:00 UTC, prepend an at sign (<b>@</b>) like <b>@1478786376</b>.  </dd> 
<dt><b>--bindmounts </b><i>bind-mount-points</i></dt> 
<dd>Bind-mount the specified directories to inside the chroot. <i>bind-mount-points</i> is a space-delimited list of directories to bind-mount which should be specified in a space-delimited manner, surrounded in double quotations, like: <b>&quot;/srv /somedir /someotherdir&quot;</b>  </dd> 
<dt><b>--debootstrapopts </b><i>--variant=buildd</i><b> </b><i>--keyring</i><b> </b><i>/usr/share/keyrings/debian-archive-keyring.gpg</i></dt> 
<dd>Add extra command-line options to debootstrap. <p>Specify multiple options through multiple instance of this option, for example:</p> <p><b>--debootstrapopts --arch=arm --debootstrapopts --variant=buildd</b></p>  </dd> 
<dt><b>--debootstrap </b><i>debootstrap</i></dt> 
<dd>Use specified debootstrap implementation as debootstrap. Known implementations are <b>cdebootstrap</b>, <b>qemu-debootstrap</b> and <b>debootstrap</b> and default is to use <b>debootstrap.</b>  </dd> 
<dt><b>--allow-untrusted </b></dt> 
<dd>Allow untrusted (no key installed) and unsigned repositories. <b>Warning:</b> Enabling this option may allow remote attackers to compromise the system. Better use signed repositories and <b>--keyring</b> to add the key(s).  </dd> 
<dt><b>--keyring </b><i>path/to/keyring</i></dt> 
<dd>Additional keyrings to use for package verification with apt, not used for debootstrap (use <b>--debootstrapopts</b>). Use this to add (local) signed repositories. By default the debian-archive-keyring package inside the chroot is used. Can be specified multiple times. <p>Keyrings are copied into <i>/etc/apt/trusted.gpg.d</i> in the chroot. APT supports it since version 0.7.25.1, firstly available in the Debian release codenamed &quot;squeeze&quot; (released on 2011). For older chroots, use a <b>G</b> hook to run <b>apt-key</b> manually.</p>  </dd> 
<dt><b>--save-after-login </b></dt> 
 
<dt><b>--save-after-exec </b></dt> 
<dd>Save the chroot image after exiting from the chroot instead of deleting changes. Effective for <b>login</b> and <b>execute</b> session.  </dd> 
<dt><b>--autocleanaptcache</b></dt> 
<dd>Clean apt cache automatically, to run apt-get autoclean to only keep the packages which are required for the version of Debian. This is useful when you keep a aptcache directory for each distribution and want to keep the size of the aptcache down.  </dd> 
<dt><b>--help</b></dt> 
<dd> <p>Show a brief help message.</p>  </dd>
</dl> <h2>MORE SPECIFIC OPTIONS</h2>
<p>Some options are more involved to pbuilder internal than others. The following options are available.</p>

<dl> 
<dt><b>--removepackages [</b><i>packages to remove</i><b>]</b></dt> 
<dd>Removes the packages on creating the <b>base.tgz</b>. Use this option to remove potentially dangerous or undesirable packages, like <b>lilo</b> which nobody will need to have inside a chroot. <p>Packages should be specified in a space-delimited manner, surrounded in double quotations, like <b>&quot;lilo gcc mawk&quot;</b></p>  </dd> 
<dt><b>--extrapackages [</b><i>packages to add</i><b>]</b></dt> 
<dd>Adds packages specified as an addition to the default, which is <b>build-essential</b> by default. This is used in <b>build</b> and <b>create</b> (after successfully creating the initial chroot) and <b>update</b>. <p>The packages should be specified as a space-delimited list, or by specifying --extrapackages multiple times.</p>  </dd> 
<dt><b>--debemail [</b><i>maintainer-name &lt;email-address&gt;</i><b>]</b></dt> 
<dd> <p>Specifies that dpkg-buildpackage be called with <b>-m</b><i>maintainer-name &lt;email-address&gt;</i> instead of default value specified in the environment variable, or pbuilderrc</p> <p><b>This option is almost obsolete, use --debbuildopts instead</b></p>  </dd> 
<dt><b>--pkgname-logfile</b></dt> 
<dd>Alternative option to <b>--logfile</b> option. Automatically creates a logfile that is named by the .dsc file name, only really applicable for <b>build</b> target. <p>The file extension is specified by <b>PKGNAME_LOGFILE_EXTENSION</b> in <b>pbuilderrc</b></p>  </dd> 
<dt><b>--aptconfdir [</b><i>APT configuration directory to use</i><b>]</b></dt> 
<dd>Uses the apt configuration file found in the specified directory as the chroot configuration. <b>/etc/apt</b> is one example, so that the same configuration can be used inside the chroot. <p>This option overrides other options, and may cause some inconsistency problems.</p>  </dd> 
<dt><b>--timeout [</b><i>timeout in sleep time</i><b>]</b></dt> 
<dd>Time out building after sleeping set time. Specify something like <b>--timeout 10h</b> in the command line. Default is no timeout.  </dd> 
<dt><b>--no-targz</b></dt> 
<dd>Not using base.tgz for operation. The <b>--buildplace</b> will not be deleted and reconstructed from a <b>.tar.gz</b> file. Also, <b>pbuilder</b> will not add its process ID to the <b>--buildplace</b> as it usually would. <p>Useful when experimenting with chroots, or trying to create chroots outside control of <b>pbuilder.</b></p>  </dd> 
<dt><b>--compressprog</b></dt> 
<dd>Program to use for compression of the base.tgz. The default is to use gzip, and any program that can be used to compress data using a pipe can be used. <p>If set to &quot;pigz&quot;, compression and decompression is gzip compatible but will use all available CPUs. <br/> If set to &quot;cat&quot;, there will be no compression at all (so compression/decompression will be a lot faster but takes much more space on the disk).</p> </dd> 
<dt><b>--twice</b></dt> 
<dd>Build the package twice in a row. Useful to ensure the package cleans up properly. The resulting packages are the ones from the second build.  </dd> 
<dt><b>--preserve-buildplace</b></dt> 
<dd>Do not clean the <b>--buildplace</b> if it has the same contents as the <b>.tar.gz</b> file, and no modifications are done. <p>For preserving the build place for <b>create</b> and <b>update</b> targets, see <b>debug</b> option.</p> <p>As with <b>--no-targz</b>, suppresses appending <b>pbuilder</b>'s process ID to the <b>--buildplace</b>.</p> <p>This is useful if you want to attempt to build a large number of packages successively, but you expect that many of them cannot have their build dependencies satisfied.</p> <p>It will clean up the build place on failure, or after a successful build.</p>  </dd> 
<dt><b>--debug</b></dt> 
<dd> <p>Turn on Debug mode of pbuilder, to be verbose about errors, and try to avoid cleanup processing when error happens in <b>update</b> and <b>create</b> targets.</p>  </dd> 
<dt><b>--inputfile </b><i>filename</i></dt> 
<dd> <p>Add extra file to be copied to <i>BUILDDIR</i> inside the build environment.</p> <p>available in <b>build</b> and <b>login</b> and <b>execute</b> targets.</p>  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/pbuilderrc</i></dt> 
<dd>The system-wide configuration file for pbuilder.  </dd> 
<dt><i>/usr/share/pbuilder/pbuilderrc</i></dt> 
<dd>The default settings for pbuilder, used as fallback for all values that is not specified in <b>/etc/pbuilderrc.</b>  </dd> 
<dt><i>${HOME}/.pbuilderrc</i></dt> 
<dd>The personal configuration file for pbuilder, which overrides settings set in other configuration files. <p>Note that ${HOME} is usually /root (if you are running pbuilder through sudo).</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>pbuilder create</b></dt> 
<dd>  <pre># pbuilder create
Distribution is sid.
Building the build environment
 -&gt; running debootstrap
/usr/sbin/debootstrap
I: Retrieving Release
I: Retrieving Packages
I: Validating Packages
	.
	.
    </pre> </dd> 
<dt><b>pbuilder update</b></dt> 
<dd> <pre># pbuilder update
W: /home/dancer/.pbuilderrc does not exist
Building the build Environment
 -&gt; extracting base tarball [/var/cache/pbuilder/base.tgz]
	.
	.
    </pre> </dd> 
<dt><b>pbuilder build</b></dt> 
<dd> <pre># pbuilder build dsh_*.dsc
I: using fakeroot in build.
Current time: Sat Jan 20 12:03:34 JST 2007
pbuilder-time-stamp: 1169262214
Building the build Environment
 -&gt; extracting base tarball [/home/dancer/DEBIAN/pbuilder/pbuilder/testsuite/tmp.FeeAX18779/testimage]
 -&gt; creating local configuration
	.
	.
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>This program is starting to have too many options already.</p>
 <h2>AUTHOR</h2>
<p>Initial coding, and main maintenance is done by Junichi Uekawa &lt;dancer@debian.org&gt;. User hooks code added by Dale Amon &lt;amon@vnl.com&gt;</p>
<p>The homepage is available at <b>https://pbuilder.alioth.debian.org</b></p>

 <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/pbuilder/pbuilder-doc.html</b>, <b>pdebuild</b>(1), <b>pbuilderrc</b>(5)</p>
