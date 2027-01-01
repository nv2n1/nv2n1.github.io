---
title: "Module::Build::Platform::MacOS(3)"
name: "module-build-platform-macos"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build-platform-macos/"
description: "Module::Build::Platform::MacOS – Builder class for MacOS platforms"
---

<p>Module::Build::Platform::MacOS – Builder class for MacOS platforms</p> <h2>DESCRIPTION</h2>
<p>The sole purpose of this module is to inherit from &quot;Module::Build::Base&quot; and override a few methods. Please see Module::Build for the docs.</p> <h3>Overridden Methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>MacPerl doesn't define $Config{sitelib} or $Config{sitearch} for some reason, but $Config{installsitelib} and $Config{installsitearch} are there. So we copy the install variables to the other location</dd> 
<dt><b>make_executable()</b></dt> 
<dd>On MacOS we set the file type and creator to MacPerl so it will run with a double-click.</dd> 
<dt><b>dispatch()</b></dt> 
<dd>Because there's no easy way to say &quot;./Build test&quot; on MacOS, if dispatch is called with no arguments and no @ARGV a dialog box will pop up asking what action to take and any extra arguments. <p>Default action is &quot;test&quot;.</p> </dd> 
<dt><b>ACTION_realclean()</b></dt> 
<dd>Need to unlock the Build program before deleting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Module::Build</b>(3), <b>ExtUtils::MakeMaker</b>(3)</p>
