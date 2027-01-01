---
title: "Alien::Package::Deb(3)"
name: "alien-package-deb"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-package-deb/"
description: "Alien::Package::Deb – an object that represents a deb package"
---

<p>Alien::Package::Deb – an object that represents a deb package</p> <h2>DESCRIPTION</h2>
<p>This is an object class that represents a deb package. It is derived from Alien::Package.</p> <h2>FIELDS</h2>
<dl> 
<dt>have_dpkg_deb</dt> 
<dd>Set to a true value if dpkg-deb is available.</dd> 
<dt>deb_member_list</dt> 
<dd>Set to the list of member names in the deb package.</dd> 
<dt>dirtrans</dt> 
<dd>After the build stage, set to a hash reference of the directories we moved files from and to, so these moves can be reverted in the cleantree stage.</dd> 
<dt>fixperms</dt> 
<dd>If this is set to true, the generated debian/rules will run dh_fixperms.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>init</dt> 
<dd>Sets have_dpkg_deb if dpkg-deb is in the path. I prefer to use dpkg-deb, if it is available since it is a lot more future-proof.</dd> 
<dt>checkfile</dt> 
<dd>Detect deb files by their extension.</dd> 
<dt>install</dt> 
<dd>Install a deb with dpkg. Pass in the filename of the deb to install.</dd> 
<dt>test</dt> 
<dd>Test a deb with lintian. Pass in the filename of the deb to test.</dd> 
<dt>get_deb_member_list</dt> 
<dd>Helper method. Pass it the name of the deb and it will return the list of ar members.</dd> 
<dt>getcontrolfile</dt> 
<dd>Helper method. Pass it the name of a control file, and it will pull it out of the deb and return it.</dd> 
<dt>get_datamember_cmd</dt> 
<dd>Helper method. Pass it the name of the deb and it will return the raw command needed to extract the data.tar member.</dd> 
<dt>scan</dt> 
<dd>Implement the scan method to read a deb file.</dd> 
<dt>unpack</dt> 
<dd>Implement the unpack method to unpack a deb file.</dd> 
<dt>getpatch</dt> 
<dd>This method tries to find a patch file to use in the prep stage. If it finds one, it returns it. Pass in a list of directories to search for patches in.</dd> 
<dt>prep</dt> 
<dd>Adds a populated debian directory the unpacked package tree, making it ready for building. This can either be done automatically, or via a patch file.</dd> 
<dt>build</dt> 
<dd>Build a deb.</dd> 
<dt>cleantree</dt> 
<dd>Delete the entire debian/ directory.</dd> 
<dt>package</dt> 
<dd>Set/get package name. <p>Always returns the package name in lowercase with all invalid characters rmoved. The name is however, stored unchanged.</p> </dd> 
<dt>version</dt> 
<dd>Set/get package version. <p>When the version is set, it will be stripped of any epoch. If there is a release, the release will be stripped away and used to set the release field as a side effect. Otherwise, the release will be set to 1.</p> <p>More sanitization of the version is done when the field is retrieved, to make sure it is a valid debian version field.</p> </dd> 
<dt>release</dt> 
<dd>Set/get package release. <p>Always returns a sanitized release version. The release is however, stored unchanged.</p> </dd> 
<dt>description</dt> 
<dd>Set/get description <p>Although the description is stored internally unchanged, this will always return a sanitized form of it that is compliant with Debian standards.</p> </dd> 
<dt>date</dt> 
<dd>Returns the date, in rfc822 format.</dd> 
<dt>email</dt> 
<dd>Returns an email address for the current user.</dd> 
<dt>username</dt> 
<dd>Returns the user name of the real uid.</dd> 
<dt>savescript</dt> 
<dd>Saves script to debian directory.</dd> 
<dt>gen_postinst</dt> 
<dd>Modifies or creates a postinst. This may include generated shell code to set owners and groups from the owninfo field, and update modes from the modeinfo field.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@kitenet.net&gt;</p>
