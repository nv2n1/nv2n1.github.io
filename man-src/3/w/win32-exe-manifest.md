---
title: "Win32::Exe::Manifest(3)"
name: "win32-exe-manifest"
section: "3"
letter: "w"
url: "/docs/linux/man/3-win32-exe-manifest/"
description: "Win32::Exe::Manifest – MSWin Application and Assembly manifest handling"
---

<p>Win32::Exe::Manifest – MSWin Application and Assembly manifest handling</p> <h2>VERSION</h2>
<p>This document describes version 0.15 of Win32::Exe::Manifest, released November 30, 2010.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Win32::Exe
    my $exe = Win32:::Exe-&gt;new('somefilepath');
    
    my $manifest = $exe-&gt;get_manifest if $exe-&gt;has_manifest;
    
    # Get themed controls
    $manifest-&gt;add_common_controls;
    
    # Change name
    $manifest-&gt;set_assembly_name('My.App.Name');
    
    # Require Admin permissions
    $manifest-&gt;set_execution_level('requireAdministrator');
    
    # write it out
    $exe-&gt;set_manifest($manifest);
    $exe-&gt;write;
    
    #roll your own
    use Win32::Exe::Manifest
    my $xml = $handmademanifest;
    ......
    my $manifest = Win32::Exe::Manifest-&gt;new($xml, 'application');
    $exe-&gt;set_manifest($manifest);
    $exe-&gt;write;
    
    #get formatted $xml
    my $xml = $manifest-&gt;output;
    
    #try merge (experimental)
    
    my $mfest1 = $exe-&gt;get_manifest;
    my $mfest2 = Win32::Exe::Manifest-&gt;new($xml, 'application');
    
    $mfest1-&gt;merge_manifest($mfest2);
    
    $exe-&gt;set_manifest($mfest1);
    $exe-&gt;write;
    
    #add a dependency
    my $info =
    { type     =&gt; 'win32',
      name     =&gt; 'Dependency.Prog.Id',
      version  =&gt; 1.0.0.0,
      language =&gt; '*',
      processorArchitecture =&gt; '*',
      publicKeyToken =&gt; 'hjdajhahdsa7sadhaskl',
    };
    
    $manifest-&gt;add_dependency($info);
    $exe-&gt;set_manifest($manifest);
    $exe-&gt;write;</code></pre><h2>DESCRIPTION</h2>
<p>This module parses and manipulates application and assembly manifests used in MS Windows executables and DLLs. It is part of the Win32::Exe distribution.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<p><i>new</i></p>

<pre>    Win32::Exe::Manifest-&gt;new($xml, $type);
</pre>
<p>Create a new manifest instance from the manifest xml in $xml. The $type param is optional and may contain 'application' (the default), or 'assembly'.</p>
<p>Manifest objects can also be created using Win32::Exe</p>

<pre>    my $exe = Win32:::Exe-&gt;new('somefilepath');
    my $manifest = $exe-&gt;get_manifest if $exe-&gt;has_manifest;
</pre> <h3>Output</h3>
<p><i>output</i></p>

<pre>    my $xml = $manifest-&gt;output;
</pre>
<p>Returns a formatted $xml string containing all edits and changes made using Win32::Exe::Manifest</p> <h3>Application Identity</h3>
<p><i>set_assembly_name</i></p>

<pre>    $manifest-&gt;set_assembly_name('My.Application.Name');
</pre>
<p>Set the application or assembly name. The name should take the form of a progid and should not include any spaces.</p>
<p><i>get_assembly_name</i></p>

<pre>    my $appname = $manifest-&gt;get_assembly_name;
</pre>
<p>Return the assembly or application name from the manifest.</p>
<p><i>set_assembly_description</i></p>

<pre>    $manifest-&gt;set_assembly_description('My Application Description');
</pre>
<p>Set the application description. The description is an informative string.</p>
<p><i>get_assembly_decription</i></p>

<pre>    my $desc = $manifest-&gt;get_assembly_description;
</pre>
<p>Return the assembly description from the manifest.</p>
<p><i>set_assembly_version</i></p>

<pre>    $manifest-&gt;set_assembly_version('1.7.8.34456');
</pre>
<p>Set the application or assembly version. The version should take the form of 'n.n.n.n' where each n is a number between 0-65535 inclusive.</p>
<p><i>get_assembly_version</i></p>

<pre>    my $version = $manifest-&gt;get_assembly_version;
</pre>
<p>Return the assembly or application version from the manifest.</p>
<p><i>set_assembly_language</i></p>

<pre>    $manifest-&gt;set_assembly_language($langid);
</pre>
<p>Set the application or assembly language. The language id is the DHTML language code. If you want to set 'language neutral' then pass '*' for the value.</p>
<p>see : &lt;http://msdn.microsoft.com/en-us/library/ms533052(VS.85).aspx&gt;</p>
<p><i>get_assembly_language</i></p>

<pre>    my $langid = $manifest-&gt;get_assembly_language;
</pre>
<p>Return the assembly or application language from the manifest. If there is no language id in the manifest, the method will return '*'</p>
<p><i>set_assembly_architecture</i></p>

<pre>    $manifest-&gt;set_assembly_architecture($arch);
</pre>
<p>Set the application or assembly architecture. Accepted values are : x86 msil ia64 amd64 *. Note the lowercase format. If you want your manifest to be architecture neutral, set architecture to '*'.</p>
<p><i>get_assembly_architecture</i></p>

<pre>    my $arch = $manifest-&gt;get_assembly_architecture;
</pre>
<p>Return the assembly or application architecture from the manifest.</p> <h3>Trust and Security</h3>
<p><i>set_execution_level</i></p>

<pre>    $manifest-&gt;set_execution_level($level);
</pre>
<p>Set the application execution level. Accepted values are : asInvoker, highestAvailable, requireAdministrator, none. If you pass the value 'none', any trustInfo section will be removed from the manifest.</p>
<p>See &lt;http://msdn.microsoft.com/en-us/library/bb756929.aspx&gt;</p>
<p><i>get_execution_level</i></p>

<pre>    my $level = $manifest-&gt;get_execution_level;
</pre>
<p>Return the application execution level.</p>
<p><i>set_uiaccess</i></p>

<pre>    $manifest-&gt;set_uiaccess($needed);
</pre>
<p>Set the application uiAccess requirement in the trustInfo manifest section. Accepted values are 'true', 'false'. If no trustInfo section exists, one is created with the execution level set to 'asInvoker'.</p>
<p>See &lt;http://msdn.microsoft.com/en-us/library/bb756929.aspx&gt;</p>
<p><i>get_uiaccess</i></p>

<pre>    my $accessneeded = $manifest-&gt;get_uiaccess;
</pre>
<p>Return the uiAccess setting from the trustInfo structure. If no trustInfo structure exists, method returns undef.</p> <h3>Application Dependencies</h3>
<p><i>set_resource_id</i></p>

<pre>    $manifest-&gt;set_resource_id($id);
</pre>
<p>Set the resource Id for the manifest. Valid id's are 1, 2 and 3. The default is 1. Don't set this unless you are fully aware of the effects.</p>
<p>See &lt;http://msdn.microsoft.com/en-us/library/aa376607(VS.85).aspx&gt;</p>
<p><i>get_resource_id</i></p>

<pre>    my $id = $manifest-&gt;get_resource_id();
</pre>
<p>Return the resource Id for the manifest.</p>
<p><i>add_common_controls</i></p>

<pre>    $manifest-&gt;add_common_controls();
</pre>
<p>Add a dependency on minimum version 6.0.0.0 of the Microsoft.Windows.Common-Controls shared library. This is normally done with GUI applications to use themed controls on Windows XP and above.</p>
<p><i>add_dependency</i></p>

<pre>    $manifest-&gt;add_dependency($info);
</pre>
<p>Add a dependency on the assembly detailed in the $info hash reference. The contents of $info should be of the form:</p>

<pre>    my $info = { type     =&gt; 'win32',
                 name     =&gt; 'Dependency.Prog.Id',
                 version  =&gt; 1.0.0.0,
                 language =&gt; '*',
                 processorArchitecture =&gt; '*',
                 publicKeyToken =&gt; 'hjdajhahdsa7sadhaskl',
    };
</pre>
<p>Note that the version should be the least specific that your application requires. For example, a version of '2.0.0.0' would mean the system loads the first matching assembly it finds with a version of at least '2.0.0.0'.</p>
<p>See: &lt;http://msdn.microsoft.com/en-us/library/aa374219(v=VS.85).aspx&gt;</p>
<p><i>remove_dependency</i></p>

<pre>    $manifest-&gt;remove_dependency($progid);
</pre>
<p>Remove a dependency with the $progid. For example, passing a $progid of 'Microsoft.Windows.Common-Controls' will remove the dependency added via 'add_common_controls' from the manifest.</p>
<p><i>get_dependency</i></p>

<pre>    my $info = $manifest-&gt;get_dependency($progid);
</pre>
<p>Return a dependency info hash for a dependency in the manifest with the 'name' $progid. The info hash is a reference to a hash with the format:</p>

<pre>    { type     =&gt; 'win32',
      name     =&gt; 'Dependency.Prog.Id',
      version  =&gt; 1.0.0.0,
      language =&gt; '*',
      processorArchitecture =&gt; '*',
      publicKeyToken =&gt; 'hjdajhahdsa7sadhaskl',
    };
</pre>
<p>If there is no dependency with the name $progid, returns undef.</p>
<p><i>get_dependencies</i></p>

<pre>    my @deps = $manifest-&gt;get_dependencies($progid);
</pre>
<p>Return an array of hash references, one for each dependency in the manifest. Each member is a reference to a hash with the format:</p>

<pre>    { type     =&gt; 'win32',
      name     =&gt; 'Dependency.Prog.Id',
      version  =&gt; 1.0.0.0,
      language =&gt; '*',
      processorArchitecture =&gt; '*',
      publicKeyToken =&gt; 'hjdajhahdsa7sadhaskl',
    };
</pre>
<p>If there are no dependencies, returns an empty array.</p> <h3>Compatibility Settings</h3>
<p><i>set_compatibility</i></p>

<pre>    $manifest-&gt;set_compatibility( ('Windows Vista') );
</pre>
<p>Set the operating system feature compatibility flags. Parameter is a list of operating systems that the application targets. In addition to the opertating system identifier keys, this method also accepts the shorthand strings 'Windows Vista' and 'Windows 7'.</p>
<p>See : &lt;http://msdn.microsoft.com/en-us/library/dd371711(VS.85).aspx&gt;</p>
<p><i>get_compatibility</i></p>

<pre>    my @osids = $manifest-&gt;get_compatibility();
</pre>
<p>Returns a list of operating system identifier keys that the manifest notes as targeted operating systems. You can convert these os ids to the shorthand strings 'Windows Vista' and 'Windows 7' using the method</p>

<pre>    my $shortstring = $manifest-&gt;get_osname_from_osid($osid);
</pre>
<p>There is a reverse method</p>

<pre>    my $osid = $manifest-&gt;get_osid_from_osname($shortstring);
</pre>
<p>NOTE: Don't set this unless you fully understand the effects.</p>
<p>See : &lt;http://msdn.microsoft.com/en-us/library/dd371711(VS.85).aspx&gt;</p>
<p><i>set_dpiaware</i></p>

<pre>    $manifest-&gt;set_dpdaware( 'true' );
</pre>
<p>Set section in the manifest if the application is dpi aware. Accepts values true, false, and none. If the value 'none' is passed, the application\windowsSettings section is removed from the manifest entirely.</p>
<p>See : &lt;http://msdn.microsoft.com/en-us/library/ee308410(VS.85).aspx&gt;</p>
<p><i>get_dpiaware</i></p>

<pre>    $manifest-&gt;set_dpdaware( 'true' );
</pre>
<p>Return the dpiAware setting from the manifest, if any. If there is no setting, the method returns undef.</p>
<p>See : &lt;http://msdn.microsoft.com/en-us/library/ee308410(VS.85).aspx&gt;</p> <h3>Manifest Information</h3>
<p><i>get_manifest_type</i></p>

<pre>    my $type = $manifest-&gt;get_manifest_type;
</pre>
<p>Returns the manifest type ( 'application' or 'assembly' );</p> <h2>SEE ALSO</h2>
<p>Modules that use Win32::Exe::Manifest</p>
<p>Win32::Exe</p> <h2>AUTHORS</h2>
<p>Mark Dootson &lt;mdootson@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2010 by Mark Dootson &lt;mdootson@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
