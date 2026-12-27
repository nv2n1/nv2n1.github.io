---
title: "Dpkg::Checksums(3)"
name: "dpkg-checksums"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-checksums/"
description: "Dpkg::Checksums – generate and manipulate file checksums"
---

<p>Dpkg::Checksums – generate and manipulate file checksums</p> <h2>DESCRIPTION</h2>
<p>This module provides a class that can generate and manipulate various file checksums as well as some methods to query information about supported checksums.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>@list = <b>checksums_get_list()</b></dt> 
<dd>Returns the list of supported checksums algorithms.</dd> 
<dt>$bool = checksums_is_supported($alg)</dt> 
<dd>Returns a boolean indicating whether the given checksum algorithm is supported. The checksum algorithm is case-insensitive.</dd> 
<dt>$value = checksums_get_property($alg, $property)</dt> 
<dd>Returns the requested property of the checksum algorithm. Returns undef if either the property or the checksum algorithm doesn't exist. Valid properties currently include &quot;name&quot; (returns the name of the digest algorithm), &quot;regex&quot; for the regular expression describing the common string representation of the checksum, and &quot;strong&quot; for a boolean describing whether the checksum algorithm is considered cryptographically strong.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ck = Dpkg::Checksums-&gt;<b>new()</b></dt> 
<dd>Create a new Dpkg::Checksums object. This object is able to store the checksums of several files to later export them or verify them.</dd> 
<dt>$ck-&gt;<b>reset()</b></dt> 
<dd>Forget about all checksums stored. The object is again in the same state as if it was newly created.</dd> 
<dt>$ck-&gt;add_from_file($filename, %opts)</dt> 
<dd>Add or verify checksums information for the file $filename. The file must exists for the call to succeed. By default if the $filename is known and the checksums do not match, the function will error out. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>key</b></dt> 
<dd>Set to the public name to use when exporting the checksums, instead of using $filename.</dd> 
<dt><b>checksums</b></dt> 
<dd>Set an array reference with the list of wanted checksums to generate instead of generating all of them.</dd> 
<dt><b>update</b></dt> 
<dd>Set a boolean on whether the object should update the checksums information associated with the $filename (or key), instead of emitting an error if it does not match.</dd>
</dl> 
<dl> 
<dt>$ck-&gt;add_from_string($alg, $value, %opts)</dt> 
<dd>Add checksums of type $alg that are stored in the $value variable. $value can be multi-lines, each line should be a space separated list of checksum, file size and filename. Leading or trailing spaces are not allowed. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>update</b></dt> 
<dd>Set a boolean on whether the object should update the checksums information associated with the $filename (or key), instead of emitting an error if it does not match.</dd>
</dl> 
<dl> 
<dt>$ck-&gt;add_from_control($control, %opts)</dt> 
<dd>Read checksums from Checksums-* fields stored in the Dpkg::Control object $control. It uses $self-&gt;<b>add_from_string()</b> on the field values to do the actual work. The default field used is <b>Checksums-Md5</b>. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>use_files_for_md5</b></dt> 
<dd>Set to true to use the <b>Files</b> field instead of <b>Checksums-Md5</b>. <p>Defaults to false.</p> </dd>
</dl> 
<dl> 
<dt>@files = $ck-&gt;<b>get_files()</b></dt> 
<dd>Return the list of files whose checksums are stored in the object.</dd> 
<dt>$bool = $ck-&gt;has_file($file)</dt> 
<dd>Return true if we have checksums for the given file. Returns false otherwise.</dd> 
<dt>$ck-&gt;remove_file($file)</dt> 
<dd>Remove all checksums of the given file.</dd> 
<dt>$checksum = $ck-&gt;get_checksum($file, $alg)</dt> 
<dd>Return the checksum of type $alg for the requested $file. This will not compute the checksum but only return the checksum stored in the object, if any. <p>If $alg is not defined, it returns a reference to a hash: keys are the checksum algorithms and values are the checksums themselves. The hash returned must not be modified, it's internal to the object.</p> </dd> 
<dt>$size = $ck-&gt;get_size($file)</dt> 
<dd>Return the size of the requested file if it's available in the object.</dd> 
<dt>$bool = $ck-&gt;has_strong_checksums($file)</dt> 
<dd>Return a boolean on whether the file has a strong checksum.</dd> 
<dt>$ck-&gt;export_to_string($alg, %opts)</dt> 
<dd>Return a multi-line string containing the checksums of type $alg. The string can be stored as-is in a Checksum-* field of a Dpkg::Control object.</dd> 
<dt>$ck-&gt;export_to_control($control, %opts)</dt> 
<dd>Export the checksums in the Checksums-* fields of the Dpkg::Control $control object. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>use_files_for_md5</b></dt> 
<dd>Set to true to use the <b>Files</b> field instead of <b>Checksums-Md5</b>. <p>Defaults to false.</p> </dd>
</dl>  <h2>CHANGES</h2> <h3>Version 1.04 (dpkg 1.20.0)</h3>
<p>Remove warning: For obsolete property 'program'.</p> <h3>Version 1.03 (dpkg 1.18.5)</h3>
<p>New property: Add new 'strong' property.</p>
<p>New member: $ck-&gt;<b>has_strong_checksums()</b>.</p> <h3>Version 1.02 (dpkg 1.18.0)</h3>
<p>Obsolete property: Getting the 'program' checksum property will warn and return undef, the Digest module is used internally now.</p>
<p>New property: Add new 'name' property with the name of the Digest algorithm to use.</p> <h3>Version 1.01 (dpkg 1.17.6)</h3>
<p>New argument: Accept an options argument in $ck-&gt;<b>export_to_string()</b>.</p>
<p>New option: Accept new option 'update' in $ck-&gt;<b>add_from_file()</b> and $ck-&gt;<b>add_from_control()</b>.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
