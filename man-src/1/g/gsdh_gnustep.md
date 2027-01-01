---
title: "gsdh_gnustep(1)"
name: "gsdh_gnustep"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsdh_gnustep/"
description: "dh_gnustep – perform various actions for GNUstep packages"
---

<p>dh_gnustep – perform various actions for GNUstep packages</p> <h2>SYNOPSIS</h2>
<pre><code>dh_gnustep [debhelper options] [--app] [--appsupport] [--bundle] [--bundle-dir=directory] [--bug-script] [--game] [--move-to=package] [--no-cleanup] [--no-move]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_gnustep</b> is a program based on <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) that is responsible for doing GNUstep-specific modifications, such as moving files in the GNUstep hierarchy to Filesystem Hierarchy Standard (FHS)-compliant locations. It also adds bug-script symlinks for GNUstep applications, removes some build system artifacts and adds additional dependencies to packages that need it.</p>
<p>For brevity and because the GNUstep directories discussed are fairly long and cause readability issues when this manpage is being displayed on a typical terminal, the standard GNUstep variables are used as placeholders as follows:</p>
<p><b>GNUSTEP_SYSTEM_LIBRARY</b> <br/> <i>/usr/lib/${DEB_HOST_MULTIARCH}/GNUstep</i></p>
<p><b>GNUSTEP_SYSTEM_HEADERS</b> <br/> <i>/usr/include/${DEB_HOST_MULTIARCH}/GNUstep</i></p>
<p><b>GNUSTEP_SYSTEM_APPS</b> <br/> <i>/usr/lib/${DEB_HOST_MULTIARCH}/GNUstep/Applications</i></p>
<p><b>GNUSTEP_SYSTEM_APPLICATION_SUPPORT</b> <br/> <i>/usr/lib/${DEB_HOST_MULTIARCH}/GNUstep/ApplicationSupport</i></p>
<p><b>GNUSTEP_SYSTEM_BUNDLES</b> <br/> <i>/usr/lib/${DEB_HOST_MULTIARCH}/GNUstep/Bundles</i></p>
<p><b>dh_gnustep</b> must be run after <b><a href="/docs/linux/man/1-dh_bugfiles/">dh_bugfiles</a></b>(1) but before <b><a href="/docs/linux/man/1-dh_link/">dh_link</a></b>(1). Normally you would use an &quot;override_dh_link&quot; target but you should remember to invoke <b><a href="/docs/linux/man/1-dh_link/">dh_link</a></b>(1) as the last command in the recipe. This is mandatory so that the created links are made policy-compliant. Using the &quot;execute_before_dh_link&quot; target avoids this extra step. This program makes the following changes (all move operations can be cancelled with the <b>--no-move</b> option):</p>
<dl> 
<dt>arch-indep directories:</dt> 
<dd>Moves architecture-independent directories in <b>GNUSTEP_SYSTEM_LIBRARY</b> to <i>/usr/share</i>.</dd> 
<dt>library resources:</dt> 
<dd>Moves library resources (<b>GNUSTEP_SYSTEM_LIBRARY/Libraries</b>) to <i>/usr/share/GNUstep/Libraries</i>.</dd> 
<dt>frameworks:</dt> 
<dd>Moves framework headers to <b>GNUSTEP_SYSTEM_HEADERS/Frameworks</b> and framework resources to <i>/usr/share/GNUstep/Frameworks</i>.</dd> 
<dt>applications:</dt> 
<dd>Moves application resource bundles to <i>/usr/share/GNUstep</i>. This is not done by default and requires specifying the <b>--app</b> option.</dd> 
<dt>application support:</dt> 
<dd>Moves application support (<b>GNUSTEP_SYSTEM_APPLICATION_SUPPORT</b>) bundles' resources to <i>/usr/share/GNUstep</i>. This is not done by default and requires specifying the <b>--appsupport</b> option.</dd> 
<dt>bundles:</dt> 
<dd>Moves bundles' (by default at <b>GNUSTEP_SYSTEM_BUNDLES</b>) resources to <i>/usr/share/GNUstep</i>. This is not done by default and requires specifying the <b>--bundle</b> option. The <b>--bundle-dir</b> option can be used for alternative non-standard directories.</dd> 
<dt>bug-script symlinks:</dt> 
<dd>By default, <b>dh_gnustep</b> will install a bug-script symlink for any package with a name ending with &quot;.app&quot;, pointing to <i>/usr/share/bug/gnustep-back-common</i>, so that the system and user GNUstep backends are reported as package-specific information to the BTS when submitting bugs. It will also add the appropriate dependency (via the <i>${misc:Depends}</i> substitution variable). <p>Note that <b>dh_gnustep</b> will not handle any other bug files and it expects <b><a href="/docs/linux/man/1-dh_bugfiles/">dh_bugfiles</a></b>(1) to have completed its job in order to handle the case when the bug-script symlink must be installed as <i>/usr/share/bug/package/script</i> (when there are <i>bug-control</i> or <i>bug-presubj</i> files). If an existing bug script is detected, <b>dh_gnustep</b> will emit a warning as a package can have only one bug-script file. In such situations the only solution is to integrate the contents of <i>/usr/share/bug/gnustep-back-common</i> into the existing script.</p> </dd> 
<dt>build system artifacts:</dt> 
<dd>By default, <b>dh_gnustep</b> will delete <i>stamp.make</i> files which are created and (unfortunately) installed by <i>gnustep-make</i> for many project types. Likewise, it will delete <i>dependencies</i> files created and installed for GNUstep documentation projects. The number and type of the deleted files are recorded in the build log if <b>DH_QUIET</b> is not set.</dd> 
<dt>additional dependencies:</dt> 
<dd>For packages providing files in either <b>GNUSTEP_SYSTEM_LIBRARY</b> or <b>GNUSTEP_SYSTEM_HEADERS</b>, <b>dh_gnustep</b> will automatically add the necessary dependency for the multiarch layout (via the <i>${misc:Depends}</i> substitution variable).</dd>
</dl> <h2>OPTIONS</h2>
<p><b>dh_gnustep</b> accepts the common <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) options, and some specific ones. If you use any of the options below, make sure to build-depend on gnustep-make (&gt;= 2.9.2-2) if that version is not already satisfied in the current stable/oldstable release. Some options are implemented in subsequent releases, as documented below.</p>
<dl> 
<dt><b>--app</b></dt> 
<dd>Move &quot;Resources&quot;, i.e. the resource bundle of a GNUstep application (<b>GNUSTEP_SYSTEM_APPS/Foo.app/Resources</b>) to the architecture-independent <i>/usr/share/GNUstep/Foo.app</i> and make the necessary symlink. The automatically generated <i>.desktop</i> file is deleted. If the binary package contains more than one app, they are processed independently. <p>Care should be taken when using this option because some apps contain architecture-dependent files in their resource bundle. Another important point to pay attention to: if this is an existing package which does not have its resources moved to <i>/usr/share</i>, a <i>maintscript</i> is required because dpkg will not switch a directory to a symlink (and vice-versa). <b>dh_gnustep</b> does not handle this, see <b><a href="/docs/linux/man/1-dpkg-maintscript-helper/">dpkg-maintscript-helper</a></b>(1).</p> <p>This option is incompatible with <b>--no-move</b> and for multi-binary packages sometimes should be used with the appropriate <b>-p</b> option.</p> </dd> 
<dt><b>--appsupport</b></dt> 
<dd>Move the &quot;Resources&quot; directories of all bundles found in <b>GNUSTEP_SYSTEM_APPLICATION_SUPPORT</b> to <i>/usr/share</i>, as subdirectories to the parent directory. If the package ships several bundles under <b>GNUSTEP_SYSTEM_APPLICATION_SUPPORT/Palettes</b>, they are moved as subdirectories to <i>/usr/share/GNUstep/Palettes</i>. <p>Note that bundles' resources sometimes contain architecture-dependent files in which case the best approach is to move the architecture-independent files manually.</p> <p>This option was introduced in gnustep-make/2.9.2-3 and like <b>--app</b> it is incompatible with <b>--no-move</b>.</p> </dd> 
<dt><b>--bundle</b></dt> 
 
<dt><b>--bundle-dir=</b><i>directory</i></dt> 
<dd>Move the &quot;Resources&quot; directory of all bundles found in <b>GNUSTEP_SYSTEM_BUNDLES</b> (or an alternative directory under <b>GNUSTEP_SYSTEM_LIBRARY</b> if the <b>--bundle-dir</b> option is specified) to <i>/usr/share</i>. If the package installs bundles in a subdirectory, the same subdirectory will be created under <i>/usr/share/GNUstep</i>. <p>This option was introduced in gnustep-make/2.9.2-4 and it is incompatible with <b>--no-move</b>. Furthermore, <b>--bundle</b> and <b>--bundle-dir</b> are mutually exclusive. If the package installs bundles in the standard Bundles directory and in another non-standard directory, you'll have to run <b>dh_gnustep</b> twice with different arguments if you need to move all of the resource bundles.</p> </dd> 
<dt><b>--bug-script</b></dt> 
<dd>Install bug-script symlink for the package even if its name does not end with &quot;.app&quot;. Typically this should be done for apps which are installed for some reason with tools or other stuff in a package with a different name (such as <i>gnustep-examples</i> or <i>gnustep-dl2</i>). It can also be done for GUI bundles, themes, palettes, etc. You probably want to use the <b>-p</b> option as well, otherwise <b>dh_gnustep</b> will add bug script symlinks for all binary packages.</dd> 
<dt><b>--game</b></dt> 
<dd>This option must be used together with <b>--app</b>. It does everything that <b>--app</b> does as described above, and additionally moves the symlink to the executable from <i>/usr/bin</i> to <i>/usr/games</i>. If <i>/usr/bin</i> is found empty afterwards, the directory is deleted.</dd> 
<dt><b>--move-to=</b><i>package</i></dt> 
<dd>This option must be used together with <b>--app</b>, <b>--appsupport</b> or <b>--bundle</b>/<b>--bundle-dir</b> (or any kind of combination of these options). If <b>--app</b> is specified, move the resource bundle of an application to another architecture-independent <i>package</i>. If <b>--appsupport</b> is given, move the &quot;Resources&quot; directories of all bundles found in <b>GNUSTEP_SYSTEM_APPLICATION_SUPPORT</b> to <i>/usr/share/GNUstep</i> in the specified <i>package</i>. If <b>--bundle</b> is specified, move the &quot;Resources&quot; directories of all bundles in <b>GNUSTEP_SYSTEM_BUNDLES</b> (or an alternative directory if <b>--bundle-dir</b> is used) to <i>/usr/share/GNUstep</i> in the specified <i>package</i>. <p>If <b>--app</b>, <b>--appsupport</b> and <b>--bundle</b> are used together, all resource bundles are moved to the package specified by the option's argument, there is no way to split them in different packages. The current implementation will handle more than one app per binary package but it will fail with a multi-binary source package containing more than one &quot;.app&quot; binary package. Likewise, if the package contains more than one ApplicationSupport directory, they will be processed independently as expected but the build is likely to fail if they are in different binary packages.</p> <p>Use with caution; see the EXAMPLES section for working examples.</p> </dd> 
<dt><b>--no-cleanup</b></dt> 
<dd>Do not delete <i>stamp.make</i> and <i>dependencies</i> files.</dd> 
<dt><b>--no-move</b></dt> 
<dd>Do not perform any move operations. Setting the DEB_GNUSTEP_NO_MOVE environment variable to a non-empty, non-zero value has the same effect.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  execute_before_dh_link:
          dh_gnustep -pgnustep-dl2 --no-move --bug-script
          dh_gnustep --remaining-packages
</pre>
<p>Do not move any files for the <i>gnustep-dl2</i> package (as that's already handled manually) but install a bug-script symlink because the package contains an application and a Gorm palette.</p>

<pre>  execute_before_dh_link:
          dh_gnustep --app --move-to=lynkeos.app-common
</pre>
<p>Move the <i>lynkeos.app</i> resource bundle to the architecture-independent package <i>lynkeos.app-common</i>.</p>

<pre>  override_dh_link:
          dh_gnustep --app --game
          dh_link
</pre>
<p>Move the app's resource bundle to <i>/usr/share</i> and the symlink to the executable from <i>/usr/bin</i> to <i>/user/games</i>. Additionally, assuming the binary package name ends with &quot;.app&quot;, create a bug-script symlink pointing to <i>/usr/share/bug/gnustep-back-common</i>. Finally, delete the <i>stamp.make</i> file from the app bundle.</p>

<pre>  execute_before_dh_link:
  ifneq (,$(filter gnustep-gui-runtime,$(shell dh_listpackages)))
          dh_gnustep -pgnustep-gui-runtime --app \
            --bundle-dir=ColorPickers --move-to=gnustep-gui-common
          dh_gnustep --remaining-packages
  else
          dh_gnustep --app --bundle-dir=ColorPickers \
            --move-to=gnustep-gui-common
  endif
</pre>
<p>Move the resource bundles of two apps and the resources of all ColorPickers' bundles to <i>/usr/share</i> in the <i>gnustep-gui-common</i> package. Note that <b>dh_gnustep</b> will automatically figure out that the package they are being moved from is <i>gnustep-gui-runtime</i> and there is no need to use debhelper's <b>-p</b> option. The conditional is only necessary to support full builds so that the symlinks are created in the <i>gnustep-gui-runtime</i> package.</p> <h2>BUGS</h2>
<p>Should implement <b>-X</b> option.</p>
<p>Should do something with Java classes -- make a jar file and move from Library/Libraries/Java to /usr/share/java -- to comply with Java policy.</p> <h2>CONFORMS TO</h2>
<p>Debian Policy, version 4.7.0</p>
<p>FHS, version 3.0</p>
<p>Multiarch specification, &lt;https://wiki.ubuntu.com/MultiarchSpec&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh_link/">dh_link</a></b>(1), <b><a href="/docs/linux/man/1-dh_bugfiles/">dh_bugfiles</a></b>(1)</p>
<p>This program is not part of debhelper.</p> <h2>AUTHORS</h2>
<p>Hubert Chan &lt;uhoreg@debian.org&gt;</p>
<p>Yavor Doganov &lt;yavor@gnu.org&gt;</p>
