---
title: "Win32::Exe(3)"
name: "win32-exe"
section: "3"
letter: "w"
url: "/docs/linux/man/3-win32-exe/"
description: "Win32::Exe – Manipulate Win32 executable files"
---

<p>Win32::Exe – Manipulate Win32 executable files</p> <h2>VERSION</h2>
<p>This document describes version 0.17 of Win32::Exe, released July 19, 2011.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Win32::Exe;
    my $exe = Win32::Exe-&gt;new('c:/windows/notepad.exe');
    
    # add a default resource structure if none exists
    # create_resource_section only works on MSWin and
    # does not work on Windows XP - requires Vista or
    # above
    
    $exe = $exe-&gt;create_resource_section if $exe-&gt;can_create_resource_section;
    # Get version information
    my $info = $exe-&gt;get_version_info;
    print qq($_ = $info-&gt;{$_}\n) for (sort keys(%$info));
    # Extract icons from an executable
    my @iconnames = $exe-&gt;get_group_icon_names;
    for ( my $i = 0; $i &lt; @iconnames; $i++ ) {
        my $filename = 'icon' . $i . '.ico';
        my $iconname = $iconnames[$i];
        $exe-&gt;extract_group_icon($iconname,$filename);
    }
    # Import icons from a .exe or .ico file and write back the file
    $exe-&gt;update( icon =&gt; '/c/windows/taskman.exe' );
    $exe-&gt;update( icon =&gt; 'myicon.ico' );
    # Change it to a console application, then save to another .exe
    $exe-&gt;set_subsystem_console;
    $exe-&gt;write('c:/windows/another.exe');
    
    # Add a manifest section
    $exe-&gt;update( manifest =&gt; $mymanifestxml );
    # or a default
    $exe-&gt;update( defaultmanifest =&gt; 1 );
    
    # or specify manifest args
    $exe-&gt;update( manifestargs =&gt; { ExecLevel =&gt; 'requireAdministrator' } );
    
    # Get manifest object
    $manifest = $exe-&gt;get_manifest if $exe-&gt;has_manifest;
    
    # change execution level
    $manifest-&gt;set_execution_level('requireAdministrator');
    $exe-&gt;set_manifest($manifest);
    $exe-&gt;write;</code></pre><h2>DESCRIPTION</h2>
<p>This module parses and manipulating Win32 PE/COFF executable headers, including version information, icons, manifest and other resources. The module Win32::Exe::Manifest can be used for manifest handling.</p>
<p>A script exe_update.pl is provided for simple file updates.</p>
<p>Also, please see the test files in the source distributions <i>t/</i> directory for examples of using this module.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $exe = Win32::Exe-&gt;new($filename);
</pre>
<p>Create a Win32::Exe object from $filename. Filename can be an executable or a DLL.</p> <h3>update</h3>
<pre>    $exe-&gt;update( icon         =&gt; 'c:/my/icon.ico',
                  gui          =&gt; 1,
                  info         =&gt; [ 'FileDescription=My File', 'FileVersion=1.4.3.3567' ],
                  manifest     =&gt; 'c:/my/manifest.xml',
                  manifestargs =&gt; [ 'ExecLevel=asInvoker', 'CommonControls=1' ],
                  );
</pre>
<p>The <b>update</b> method provides a convenience method for the most common actions. It writes the information you provide to the file opened by Win32::Exe-&gt;new($filename). You do not have to call $exe-&gt;write - the method automatically updates the opened file.</p>
<p>Param detail:</p>
<p><b>icon</b> Pass the name of an executable, dll or ico file to extract the icon and make it the main icon for the Win32 executable.</p>
<p><b>info</b> Pass a reference to an array of strings containing key - value pairs separated by '='.</p>
<p>e.g. info =&gt; [ 'FileDescription=My File', 'FileVersion=1.4.3.3567' ]</p>
<p>Recognised keys are</p>

<pre>    Comments        CompanyName     FileDescription FileVersion
    InternalName    LegalCopyright  LegalTrademarks OriginalFilename
    ProductName     ProductVersion
</pre>
<p><b>gui or console</b> Use parameter 'gui' or 'console' to set the executable subsystem to Windows or Console. You can, of course, only use one or the other of gui / console, not both.</p>
<p><b>manifest</b> Specify a manifest file to add to the executable resources.</p>
<p><b>manifestargs</b> As an alternative to specifying a manifest file, pass a reference to an array of strings containing key - value pairs separated by '='.</p>
<p>e.g. manifestargs =&gt; [ 'ExecLevel=asInvoker', 'CommonControls=1' ]</p>
<p>Recognised keys are</p>

<pre>    ExecutionLevel  UIAccess     ExecName   Description
    CommonControls  Version
</pre> <h3>create_resource_section</h3>
<pre>    $exe = $exe-&gt;create_resource_section if $exe-&gt;can_create_resource_section;
</pre>
<p>If an executable file does not have an existing resource section, you must create one before attempting to add version, icon or manifest resources. The method create_resource_section is only available on MSWin platforms. Also, the method will fail if your windows version is Windows XP or below. You can check if it is possible to call create_resource_section by calling $exe-&gt;can_create_resource_section. After calling create_resource_section, the original Win32::Exe object does not reference the updated data. The method therefore returns a reference to a new Win32::Exe object that references the updated data.</p>
<p>Always call as :</p>
<p>$exe = $exe-&gt;create_resource_section if $exe-&gt;can_create_resource_section;</p>
<p>if the $exe already has a resource section, this call will safely return a reference to the original object without updating the original exe.</p> <h3>can_create_resource_section</h3>
<pre>    $exe = $exe-&gt;create_resource_section if $exe-&gt;can_create_resource_section;
</pre>
<p>Check if the operating system and version allow addition of a resource section when none exists in the target executable.</p> <h3>get_manifest</h3>
<pre>    my $manifest = $exe-&gt;get_manifest;
</pre>
<p>Retrieves a Win32::Exe::Manifest object. (See docs for Win32::Exe::Manifest)</p> <h3>set_manifest</h3>
<pre>    $exe-&gt;set_manifest($manifest);
    $exe-&gt;write;
</pre>
<p>Takes a Win32::Exe::Manifest object. You must explicitly call 'write' to commit changes to file. Also takes a filepath to an xml file containing raw manifest information.</p> <h3>set_manifest_args</h3>
<pre>    $exe-&gt;set_manifest_args($argref);
    $exe-&gt;write;
</pre>
<p>Accepts a reference to a hash with one or more of the the keys</p>

<pre>    ExecutionLevel  UIAccess     ExecName   Description
    CommonControls  Version
</pre>
<p>Also accepts a reference to an array of strings of the format: <br/> [ 'key1=value1', 'key2=value2' ]</p>
<p>Example Values:</p>

<pre>    ExecutionLevel=asInvoker
    UIAccess=false
    CommonControls=1
    Version=6.8.67.334534
    ExecName=My.Application
    Description=My Application
</pre>
<p>The CommonControls argument can be specified to add a dependency on Common Controls Library version 6.0.0.0</p> <h3>get_version_info</h3>
<pre>    my $inforef = $exe-&gt;get_version_info;
</pre>
<p>Returns a reference to a hash with the keys:</p>

<pre>    Comments        CompanyName     FileDescription FileVersion
    InternalName    LegalCopyright  LegalTrademarks OriginalFilename
    ProductName     ProductVersion
</pre> <h3>set_version_info</h3>
<pre>    $exe-&gt;set_version_info($inforef);
    $exe-&gt;write;
</pre>
<p>Accepts a reference to a hash with one or more of the the keys</p>

<pre>    Comments        CompanyName     FileDescription FileVersion
    InternalName    LegalCopyright  LegalTrademarks OriginalFilename
    ProductName     ProductVersion
</pre>
<p>Also accepts a reference to an array of strings of the format: <br/> [ 'key1=value1', 'key2=value2' ]</p> <h3>set_subsystem_windows</h3>
<pre>    $exe-&gt;set_subsystem_windows;
    $exe-&gt;write;
</pre>
<p>Sets the executable system as 'windows'. (GUI). You may also call $exe-&gt;SetSubsystem('windows); This is the equivalent of $exe-&gt;update( gui =&gt; 1);</p> <h3>set_subsystem_console</h3>
<pre>    $exe-&gt;set_subsystem_console;
    $exe-&gt;write;
</pre>
<p>Sets the executable system as 'console'. You may also call $exe-&gt;SetSubsystem('console); This is the equivalent of $exe-&gt;update( console =&gt; 1);</p> <h3>get_subsystem</h3>
<pre>    my $subsys = $exe-&gt;get_subsystem;
</pre>
<p>Returns a descriptive string for the subsystem. Possible values: windows | console | posix | windowsce | native You can usefully update executables with the windows or console subsystem</p> <h3>set_single_group_icon</h3>
<pre>    $exe-&gt;set_single_group_icon($iconfile);
    $exe-&gt;write;
</pre>
<p>Accepts the path to an icon file. Replaces all the icons in the exec with the icons from the file.</p> <h3>get_group_icon_names</h3>
<pre>    my @iconnames = $exe-&gt;get_group_icon_names;
</pre>
<p>Returns a list of the names of all the group icons in the executable or dll. If there are no group icons, returns an empty list. The names returned can be used as parameters to other icon handling methods.</p> <h3>get_group_icon</h3>
<pre>    $exe-&gt;get_group_icon($groupiconname);
</pre>
<p>Accepts a group icon name as returned by get_group_icon_names. Returns the Wx::Exe::Resource::GroupIcon object for the named GroupIcon</p> <h3>add_group_icon</h3>
<pre>    $exe-&gt;add_group_icon($groupiconname, $iconfilepath);
    $exe-&gt;write;
</pre>
<p>Accepts a group icon name and a path to an icon file. Adds the icon to the exec without affecting existing icons. The group icon name must not already exist.</p> <h3>replace_group_icon</h3>
<pre>    $exe-&gt;replace_group_icon($groupiconname, $iconfilepath);
    $exe-&gt;write;
</pre>
<p>Accepts a group icon name and a path to an icon file. Replaces the groupicon named with the contents of the icon file.</p> <h3>remove_group_icon</h3>
<pre>    $exe-&gt;remove_group_icon($groupiconname);
    $exe-&gt;write;
</pre>
<p>Accepts a group icon name. Removes the group icon with that name from the exec or dll.</p> <h3>export_group_icon</h3>
<pre>    $exe-&gt;export_group_icon($groupiconname, $iconfilepath);
</pre>
<p>Accepts a group icon name and a .ico filepath. Writes the named icon group to the file in filepath.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p>
<p>Mark Dootson &lt;mdootson@cpan.org&gt;</p>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2007, 2010 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
