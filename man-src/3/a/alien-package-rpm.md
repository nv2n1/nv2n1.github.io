---
title: "Alien::Package::Rpm(3)"
name: "alien-package-rpm"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-package-rpm/"
description: "Alien::Package::Rpm – an object that represents a rpm package"
---

<p>Alien::Package::Rpm – an object that represents a rpm package</p> <h2>DESCRIPTION</h2>
<p>This is an object class that represents a rpm package. It is derived from Alien::Package.</p> <h2>FIELDS</h2>
<dl> 
<dt>prefixes</dt> 
<dd>Relocatable rpm packages have a prefixes field.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>checkfile</dt> 
<dd>Detect rpm files by their extension.</dd> 
<dt>install</dt> 
<dd>Install a rpm. If RPMINSTALLOPT is set in the environment, the options in it are passed to rpm on its command line.</dd> 
<dt>scan</dt> 
<dd>Implement the scan method to read a rpm file.</dd> 
<dt>unpack</dt> 
<dd>Implement the unpack method to unpack a rpm file. This is a little nasty because it has to handle relocatable rpms and has to do a bit of permissions fixing as well.</dd> 
<dt>prep</dt> 
<dd>Prepare for package building by generating the spec file.</dd> 
<dt>cleantree</dt> 
<dd>Delete the spec file.</dd> 
<dt>build</dt> 
<dd>Build a rpm. If RPMBUILDOPT is set in the environment, the options in it are passed to rpm on its command line. <p>An optional parameter, if passed, can be used to specify the program to use to build the rpm. It defaults to rpmbuild.</p> </dd> 
<dt>version</dt> 
<dd>Set/get version. <p>When retreiving the version, remove any dashes in it.</p> </dd> 
<dt>postinst</dt> 
 
<dt>postrm</dt> 
 
<dt>preinst</dt> 
 
<dt>prerm</dt> 
<dd>Set/get script fields. <p>When retrieving a value, we have to do some truly sick mangling. Since debian/slackware scripts can be anything -- perl programs or binary files -- and rpm is limited to only shell scripts, we need to encode the files and add a scrap of shell script to make it unextract and run on the fly.</p> <p>When setting a value, we do some mangling too. Rpm maintainer scripts are typically shell scripts, but often lack the leading shebang line. This can confuse dpkg, so add the shebang if it looks like there is no shebang magic already in place.</p> <p>Additionally, it's not uncommon for rpm maintainer scripts to contain bashisms, which can be triggered when they are ran on systems where /bin/sh is not bash. To work around this, the shebang line of the scripts is changed to use bash.</p> <p>Also, if the rpm is relocatable, the script could refer to RPM_INSTALL_PREFIX, which is set by rpm at run time. Deal with this by adding code to the script to set RPM_INSTALL_PREFIX.</p> </dd> 
<dt>arch</dt> 
<dd>Set/get arch field. When the arch field is set, some sanitizing is done first to convert it to the debian format used internally. When it's retrieved it's converted back to rpm form from the internal form.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@kitenet.net&gt;</p>
