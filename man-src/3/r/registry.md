---
title: "registry(3)"
name: "registry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-registry/"
description: "registry – Manipulate the Windows registry"
---

<p>registry – Manipulate the Windows registry</p> <h2>SYNOPSIS</h2>
<p>package require registry 1.3</p><p>registry ?-mode? option keyName ?arg arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>registry</b> package provides a general set of operations for manipulating the Windows registry. The package implements the <b>registry</b> Tcl command. This command is only supported on the Windows platform. Warning: this command should be used with caution as a corrupted registry can leave your system in an unusable state.</p>
<p><i>KeyName</i> is the name of a registry key. Registry keys must be one of the following forms:</p> <p><b>\\</b><i>hostname</i><b>\</b><i>rootname</i><b>\</b><i>keypath</i></p>
<p><i>rootname</i><b>\</b><i>keypath</i></p>
<p><i>rootname</i></p> <p><i>Hostname</i> specifies the name of any valid Windows host that exports its registry. The <i>rootname</i> component must be one of <b>HKEY_LOCAL_MACHINE</b>, <b>HKEY_USERS</b>, <b>HKEY_CLASSES_ROOT</b>, <b>HKEY_CURRENT_USER</b>, <b>HKEY_CURRENT_CONFIG</b>, <b>HKEY_PERFORMANCE_DATA</b>, or <b>HKEY_DYN_DATA</b>. The <i>keypath</i> can be one or more registry key names separated by backslash (<b>\</b>) characters.</p>
<p>The optional <i>-mode</i> argument indicates which registry to work with; when it is <b>-32bit</b> the 32-bit registry will be used, and when it is <b>-64bit</b> the 64-bit registry will be used. If this argument is omitted, the system's default registry will be the subject of the requested operation.</p>
<p><i>Option</i> indicates what to do with the registry key name. Any unique abbreviation for <i>option</i> is acceptable. The valid options are:</p>
<dl> 
<dt><b>registry broadcast </b><i>keyName</i> ?<b>-timeout </b><i>milliseconds</i>?</dt> 
<dd>Sends a broadcast message to the system and running programs to notify them of certain updates. This is necessary to propagate changes to key registry keys like Environment. The timeout specifies the amount of time, in milliseconds, to wait for applications to respond to the broadcast message. It defaults to 3000. The following example demonstrates how to add a path to the global Environment and notify applications of the change without requiring a logoff/logon step (assumes admin privileges):</dd>
</dl>  <pre>set regPath [join {
    HKEY_LOCAL_MACHINE
    SYSTEM
    CurrentControlSet
    Control
    {Session Manager}
    Environment
} &quot;\\&quot;]
set curPath [<b>registry get</b> $regPath &quot;Path&quot;]
<b>registry set</b> $regPath &quot;Path&quot; &quot;$curPath;$addPath&quot;
<b>registry broadcast</b> &quot;Environment&quot;</pre> <dl> 
<dt><b>registry delete </b><i>keyName</i> ?<i>valueName</i>?</dt> 
<dd>If the optional <i>valueName</i> argument is present, the specified value under <i>keyName</i> will be deleted from the registry. If the optional <i>valueName</i> is omitted, the specified key and any subkeys or values beneath it in the registry hierarchy will be deleted. If the key could not be deleted then an error is generated. If the key did not exist, the command has no effect.</dd> 
<dt><b>registry get </b><i>keyName valueName</i></dt> 
<dd>Returns the data associated with the value <i>valueName</i> under the key <i>keyName</i>. If either the key or the value does not exist, then an error is generated. For more details on the format of the returned data, see <b>SUPPORTED TYPES</b>, below.</dd> 
<dt><b>registry keys </b><i>keyName</i> ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is not specified, returns a list of names of all the subkeys of <i>keyName</i>. If <i>pattern</i> is specified, only those names matching <i>pattern</i> are returned. Matching is determined using the same rules as for <b>string match</b>. If the specified <i>keyName</i> does not exist, then an error is generated.</dd> 
<dt><b>registry set </b><i>keyName</i> ?<i>valueName data </i>?<i>type</i>??</dt> 
<dd>If <i>valueName</i> is not specified, creates the key <i>keyName</i> if it does not already exist. If <i>valueName</i> is specified, creates the key <i>keyName</i> and value <i>valueName</i> if necessary. The contents of <i>valueName</i> are set to <i>data</i> with the type indicated by <i>type</i>. If <i>type</i> is not specified, the type <b>sz</b> is assumed. For more details on the data and type arguments, see <b>SUPPORTED TYPES</b> below.</dd> 
<dt><b>registry type </b><i>keyName valueName</i></dt> 
<dd>Returns the type of the value <i>valueName</i> in the key <i>keyName</i>. For more information on the possible types, see <b>SUPPORTED TYPES</b>, below.</dd> 
<dt><b>registry values </b><i>keyName</i> ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is not specified, returns a list of names of all the values of <i>keyName</i>. If <i>pattern</i> is specified, only those names matching <i>pattern</i> are returned. Matching is determined using the same rules as for <b>string match</b>.</dd>
</dl> <h2>SUPPORTED TYPES</h2>
<p>Each value under a key in the registry contains some data of a particular type in a type-specific representation. The <b>registry</b> command converts between this internal representation and one that can be manipulated by Tcl scripts. In most cases, the data is simply returned as a Tcl string. The type indicates the intended use for the data, but does not actually change the representation. For some types, the <b>registry</b> command returns the data in a different form to make it easier to manipulate. The following types are recognized by the registry command:</p>
<dl> 
<dt><b>binary</b></dt> 
<dd>The registry value contains arbitrary binary data. The data is represented exactly in Tcl, including any embedded nulls.</dd> 
<dt><b>none</b></dt> 
<dd>The registry value contains arbitrary binary data with no defined type. The data is represented exactly in Tcl, including any embedded nulls.</dd> 
<dt><b>sz</b></dt> 
<dd>The registry value contains a null-terminated string. The data is represented in Tcl as a string.</dd> 
<dt><b>expand_sz</b></dt> 
<dd>The registry value contains a null-terminated string that contains unexpanded references to environment variables in the normal Windows style (for example, “%PATH%”). The data is represented in Tcl as a string.</dd> 
<dt><b>dword</b></dt> 
<dd>The registry value contains a little-endian 32-bit number. The data is represented in Tcl as a decimal string.</dd> 
<dt><b>dword_big_endian</b></dt> 
<dd>The registry value contains a big-endian 32-bit number. The data is represented in Tcl as a decimal string.</dd> 
<dt><b>link</b></dt> 
<dd>The registry value contains a symbolic link. The data is represented exactly in Tcl, including any embedded nulls.</dd> 
<dt><b>multi_sz</b></dt> 
<dd>The registry value contains an array of null-terminated strings. The data is represented in Tcl as a list of strings.</dd> 
<dt><b>resource_list</b></dt> 
<dd>The registry value contains a device-driver resource list. The data is represented exactly in Tcl, including any embedded nulls.</dd>
</dl>
<p>In addition to the symbolically named types listed above, unknown types are identified using a 32-bit integer that corresponds to the type code returned by the system interfaces. In this case, the data is represented exactly in Tcl, including any embedded nulls.</p> <h2>PORTABILITY ISSUES</h2>
<p>The registry command is only available on Windows.</p> <h2>EXAMPLE</h2>
<p>Print out how double-clicking on a Tcl script file will invoke a Tcl interpreter:</p>
 <pre>package require registry
set ext .tcl
# Read the type name
set type [<b>registry get</b> HKEY_CLASSES_ROOT\\$ext {}]
# Work out where to look for the command
set path HKEY_CLASSES_ROOT\\$type\\Shell\\Open\\command
# Read the command!
set command [<b>registry get</b> $path {}]
puts &quot;$ext opens with $command&quot;</pre> <h2>KEYWORDS</h2>
<p>registry</p>
