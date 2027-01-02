---
title: "Config::Model::models::Dpkg::Control::Binary(3)"
name: "config-model-models-dpkg-control-binary"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-control-binary/"
description: "Config::Model::models::Dpkg::Control::Binary – Configuration class Dpkg::Control::Binary"
---

<p>Config::Model::models::Dpkg::Control::Binary – Configuration class Dpkg::Control::Binary</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p> <h2>Elements</h2> <h3>Architecture</h3>
<p>If a program needs to specify an architecture specification string in some place, it should select one of the strings provided by dpkg-architecture -L. The strings are in the format os-arch, though the OS part is sometimes elided, as when the OS is Linux. A package may specify an architecture wildcard. Architecture wildcards are in the format any (which matches every architecture), os-any, or any-cpu. For more details, see Debian policy &lt;http://www.debian.org/doc/debian-policy/ch-customized-programs.html#s-arch-spec&gt; <i> Mandatory. Type string. </i></p> <h3>Multi-Arch</h3>
<p>This field is used to indicate how this package should behave on a multi-arch installations. This field should not be present in packages with the Architecture: all field. <i> Optional. Type enum. choice: 'no', 'same', 'foreign', 'allowed'. </i></p>
<p>Here are some explanations on the possible values:</p>
<dl> 
<dt>'allowed'</dt> 
<dd>allows reverse-dependencies to indicate in their Depends field that they need a package from a foreign architecture, but has no effect otherwise.</dd> 
<dt>'foreign'</dt> 
<dd>the package is not co-installable with itself, but should be allowed to satisfy the dependency of a package of a different arch from itself.</dd> 
<dt>'no'</dt> 
<dd>the package is not co-installable and it must not be used to satisfy the dependency of any package of another architecture than its own.</dd> 
<dt>'same'</dt> 
<dd>the package is co-installable with itself, but it must not be used to satisfy the dependency of any package of a different architecture from itself.</dd>
</dl> <h3>Section</h3>
<p><i> Optional. Type uniline. </i></p>
<p>Note: Section is computed with '$source' and with:</p>
<dl> 
<dt>•</dt> 
<dd>$source =&gt; &quot;- - source Section&quot;</dd>
</dl> <h3>Priority</h3>
<p><i> Optional. Type enum. choice: 'required', 'important', 'standard', 'optional', 'extra'. </i></p>
<p>Note: Priority is computed with '$source' and with:</p>
<dl> 
<dt>•</dt> 
<dd>$source =&gt; &quot;- - source Priority&quot;</dd>
</dl> <h3>Essential - The package is essential as defined by Debian Policy</h3>
<p>The package is an essential package as defined by Debian Policy. The following rules apply to the package:</p>
<ul> <li>Essential packages are considered essential for the system to work. The packaging system (APT and dpkg) will warn and refuse to uninstall them without some very insistent force options.</li> <li>Other packages are not required to declare explicit dependencies on essential packages as a side-effect of the above except as needed to ensure that the given essential package is upgraded to a given minimum version.</li> <li>Once installed, essential packages must function at all times no matter where dpkg is in its installation or upgrade process. During bootstrapping or installation, this requirement is relaxed.</li>
</ul>
<p>Note that if you are looking for a way to prevent accidental uninstallation, please consider using &quot;Protected: yes&quot; instead. <i> Optional. Type boolean. </i></p> <h3>XB-Important - Obsolete and incomplete variant of the Protected field</h3>
<p>This is the prototype field that led to `Protected`, which should be used instead.</p>
<p>It makes `apt` (but not `dpkg`) require extra confirmation before removing the package. <b>Deprecated</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>Protected - Mark as Protected (uninstall protection)</h3>
<p>Declare this package as a system critical package. When the field is set to &quot;yes&quot;, both &quot;apt&quot; and &quot;dpkg&quot; will assume that removing the package <b>may</b> break the system. As a consequence, they will require extra confirmation (or &quot;force&quot; options) before removing the package. This field basically provides &quot;uninstall&quot; protection similar to that of &quot;Essential&quot; packages without the other benefits and requirements that come with &quot;Essential&quot; packages. In a Debian context, this field is generally applicable to packages like bootloaders, kernels, and other packages that might be necessary for booting the system. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl>
<p>Here are some explanations on the possible values:</p>
<dl> 
<dt>'no'</dt> 
<dd>The package is a regular package. This is the default and recommended.</dd> 
<dt>'yes'</dt> 
<dd>The package is protected and attempts to uninstall it will cause strong warnings to the user that they might be breaking the system.</dd>
</dl>
<p>Note: Protected is migrated with '$xbi' and with:</p>
<dl> 
<dt>•</dt> 
<dd>$xbi =&gt; &quot;- XB-Important&quot;</dd>
</dl> <h3>Depends - declares an absolute dependency.</h3>
<p>The Depends field should be used if the depended-on package is required for the depending package to provide a significant amount of functionality. See also debian policy &lt;https://www.debian.org/doc/debian-policy/ch-relationships.html&gt; <i> Optional. Type list of uniline. </i></p> <h3>Recommends - declares a strong, but not absolute, dependency.</h3>
<p>This field should list packages that would be found together with this one in all but unusual installations. See also debian policy &lt;https://www.debian.org/doc/debian-policy/ch-relationships.html&gt; <i> Optional. Type list of uniline. </i></p> <h3>Suggests - declare that one package may be more useful with one or more others.</h3>
<p>Using this field tells the packaging system and the user that the listed packages are related to this one and can perhaps enhance its usefulness, but that installing this one without them is perfectly reasonable. See also debian policy &lt;https://www.debian.org/doc/debian-policy/ch-relationships.html&gt; <i> Optional. Type list of uniline. </i></p> <h3>Enhances - declare that a package can enhance the functionality of another package</h3>
<p>This field is similar to Suggests but works in the opposite direction. It is used to declare that a package can enhance the functionality of another package. See also debian policy &lt;https://www.debian.org/doc/debian-policy/ch-relationships.html&gt; <i> Optional. Type list of uniline. </i></p> <h3>Pre-Depends</h3>
<p>This field is like Depends, except that it also forces dpkg to complete installation of the packages named before even starting the installation of the package which declares the pre-dependency. See also debian policy &lt;https://www.debian.org/doc/debian-policy/ch-relationships.html&gt; <i> Optional. Type list of uniline. </i></p> <h3>Breaks</h3>
<p>When one binary package declares that it breaks another, dpkg will refuse to allow the package which declares Breaks to be unpacked unless the broken package is deconfigured first, and it will refuse to allow the broken package to be reconfigured. See also debian policy &lt;https://www.debian.org/doc/debian-policy/ch-relationships.html&gt; <i> Optional. Type list of uniline. </i></p> <h3>Conflicts</h3>
<p>When one binary package declares a conflict with another using a Conflicts field, dpkg will refuse to allow them to be unpacked on the system at the same time. This is a stronger restriction than Breaks, which prevents the broken package from being configured while the breaking package is in the &quot;Unpacked&quot; state but allows both packages to be unpacked at the same time. See also debian policy &lt;https://www.debian.org/doc/debian-policy/ch-relationships.html&gt; <i> Optional. Type list of uniline. </i></p> <h3>Provides</h3>
<p>declare the functionality brought by this package. Be sure to read the chapter about virtual package in debian policy &lt;https://www.debian.org/doc/debian-policy/ch-relationships.html&gt; before using this parameter. <i> Optional. Type list of uniline. </i></p> <h3>Replaces</h3>
<p>declare that this package should overwrite files in certain other packages, or completely replace other packages. Be sure to read the section 7.6 of debian policy &lt;https://www.debian.org/doc/debian-policy/ch-relationships.html&gt; before using this parameter. <i> Optional. Type list of uniline. </i></p> <h3>Built-Using - Additional source packages used to build the binary</h3>
<p>Some binary packages incorporate parts of other packages when built but do not have to depend on those packages. Examples include linking with static libraries or incorporating source code from another package during the build. In this case, the source packages of those other packages are a required part of the complete source (the binary package is not reproducible without them).</p>
<p>A Built-Using field must list the corresponding source package for any such binary package incorporated during the build, including an &quot;exactly equal&quot; (&quot;=&quot;) version relation on the version that was used to build that binary package.</p>
<p>A package using the source code from the gcc-4.6-source binary package built from the gcc-4.6 source package would have this field in its control file:</p>

<pre>     Built-Using: gcc-4.6 (= 4.6.0-11)
</pre>
<p>A package including binaries from grub2 and loadlin would have this field in its control file:</p>

<pre>     Built-Using: grub2 (= 1.99-9), loadlin (= 1.6e-1) I&lt; Optional. Type list of uniline.  &gt;
</pre> <h3>Package-Type - The type of the package, if not a regular Debian one</h3>
<p>If this field is present, the package is not a regular Debian package, but either a udeb generated for the Debian installer or a tdeb containing translated debconf strings. <i> Optional. Type enum. choice: 'tdeb', 'udeb'. </i></p>
<p>Note: Package-Type is migrated with '$xc' and with:</p>
<dl> 
<dt>•</dt> 
<dd>$xc =&gt; &quot;- XC-Package-Type&quot;</dd>
</dl> <h3>XC-Package-Type - The type of the package, if not a regular Debian one</h3>
<p>If this field is present, the package is not a regular Debian package, but either a udeb generated for the Debian installer or a tdeb containing translated debconf strings. <b>Deprecated</b> <i> Optional. Type enum. choice: 'tdeb', 'udeb'. </i></p> <h3>Synopsis</h3>
<p>In a source template control file or binary control file, the Description field contains a description of the binary package, consisting of two parts, the synopsis or the short description, and the long description.</p>
<p>Im cme, the 2 parts have their own entry: Synopsis and Description.</p>
<p>This is the Synopsis, i.e. the first part. <i> Mandatory. Type uniline. </i></p> <h3>Description</h3>
<p>In a source template control file or binary control file, the Description field contains a description of the binary package, consisting of two parts, the synopsis or the short description, and the long description.</p>
<p>Im cme, the 2 parts have their own entry: Synopsis and Description.</p>
<p>This is the long description, i.e. the 2nd part. <i> Mandatory. Type string. </i></p> <h3>Homepage</h3>
<p><i> Optional. Type uniline. </i></p> <h3>XB-Python-Version</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>XB-Ruby-Versions</h3>
<p>indicate the versions of the interpreter supported by the library. <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>X-DhRuby-Root - For multi-binary layout with the dh_ruby tool</h3>
<p>Used by &quot;dh_ruby&quot; to request &quot;multi-binary&quot; layout and where the root for the given package is.</p>
<p>Please refer to dh_ruby &lt;https://manpages.debian.org/dh_ruby&gt; documentation for more details. <i> Optional. Type uniline. </i></p> <h3>Build-Profiles</h3>
<p>Build-Profiles specifies the condition for which that binary package does or does not build.</p>
<p>This is expressed as a list of lists of (optionally negated) profile names, forming a conjunctive normal form expression in the same syntax as in the Build-Depends field.</p>
<p>For instance:</p>

<pre>    Build-Profiles: &lt;!cross&gt; &lt;!nocheck&gt;
</pre>
<p>See &lt;https://wiki.debian.org/BuildProfileSpec#The_Build-Profiles_field&gt; for more details. <i> Optional. Type uniline. </i></p> <h3>XB-Installer-Menu-Item - Package's order in the debian-installer menu (udeb-only)</h3>
<p>This field is only relevant for &quot;udeb&quot; packages (debian-installer).</p>
<p>The field is used to declare where in the installer menu this package's menu item should be placed (assuming it has any menu item). For packages targeting the Debian archive, any new package should have its menu item number aligned with the debian-installer team before upload.</p>
<p>A menu item is 4-5 digits (In the range &quot;1000 &lt;= X &lt;= 99999&quot;). In rare cases, the menu item can be architecture dependent. For architecture dependent menu item values, use a custom substvar.</p>
<p>See &lt;https://d-i.debian.org/doc/internals/apa.html&gt; for the full list of menu item ranges and for how to request a number. <i> Optional. Type uniline. </i></p> <h3>X-DH-Build-For-Type - For cross-compiling cross-compilers</h3>
<p><b>Special-purpose only</b>. <b>This field is a special purpose field and is rarely needed.</b> <b>Leave it out unless you know you need it or someone told you to use it.</b></p>
<p>This field is used when building a cross-compiling C-compiler (or similar cases). Some packages need to be built for the target (DEB_<b>TARGET</b>_ARCH) rather than the host (DEB_<b>HOST</b>_ARCH) architecture. <i> Optional. Type enum. choice: 'host', 'target'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>host</dd>
</dl>
<p>Here are some explanations on the possible values:</p>
<dl> 
<dt>'host'</dt> 
<dd>The package should be compiled for &quot;DEB_HOST_ARCH&quot;, which is the default behavior.</dd> 
<dt>'target'</dt> 
<dd>The package should be compiled for &quot;DEB_TARGET_ARCH&quot;. <p>For steps that look at the values from &quot;dpkg-architecture&quot; <b>and</b> that are specific to this package, the &quot;DEB_TARGET_&quot; variants are used instead of the &quot;DEB_HOST_&quot; variants. In &quot;debhelper&quot;, this usually affects &quot;dh_makeshlibs&quot; and &quot;dh_shlibdeps&quot;. In &quot;debputy&quot;, it affects the parts of the manifest that are run in a package specific context, such as the parts beneath the &quot;packages&quot; root-level keyword.</p> <p>This value is exceedingly rare to the point where if you do not know you need it, then you are not looking for this value (or the field in general).</p> </dd>
</dl> <h3>X-Time64-Compat - (Special purpose) Compat name for time64_t transition</h3>
<p>Special purpose field related to the 64-bit time transition.</p>
<p>It is used to inform packaging helpers what the original (non-transitioned) package name was when the auto-detection is inadequate. The non-transitioned package name is then conditionally provided in the &quot;${{t64:Provides}}&quot; substitution variable.</p>
<p>The field only works for architecture dependent packages. <i> Optional. Type uniline. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2010,2011 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
