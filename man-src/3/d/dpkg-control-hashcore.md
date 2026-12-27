---
title: "Dpkg::Control::HashCore(3)"
name: "dpkg-control-hashcore"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-control-hashcore/"
description: "Dpkg::Control::HashCore – parse and manipulate a stanza of deb822 fields"
---

<p>Dpkg::Control::HashCore – parse and manipulate a stanza of deb822 fields</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::Control::Hash class is a hash-like representation of a set of RFC822-like fields. The fields names are case insensitive and are always capitalized the same when output (see <b>field_capitalize()</b> function in Dpkg::Control::Fields). The order in which fields have been set is remembered and is used to be able to dump back the same content. The output order can also be overridden if needed.</p>
<p>You can store arbitrary values in the hash, they will always be properly escaped in the output to conform to the syntax of control files. This is relevant mainly for multilines values: while the first line is always output unchanged directly after the field name, supplementary lines are modified. Empty lines and lines containing only dots are prefixed with &quot; .&quot; (space + dot) while other lines are prefixed with a single space.</p>
<p>During parsing, trailing spaces are stripped on all lines while leading spaces are stripped only on the first line of each field.</p> <h2>METHODS</h2>
<dl> 
<dt>$c = Dpkg::Control::Hash-&gt;new(%opts)</dt> 
<dd>Creates a new object with the indicated options. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>name</b></dt> 
<dd>The user friendly name of the information stored in the object. It might be used in some error messages or warnings. A default name might be set depending on the type.</dd> 
<dt><b>allow_pgp</b></dt> 
<dd>Configures the parser to accept OpenPGP signatures around the control information. Value can be 0 (default) or 1.</dd> 
<dt><b>allow_duplicate</b></dt> 
<dd>Configures the parser to allow duplicate fields in the control information. The last value overrides any previous values. Value can be 0 (default) or 1.</dd> 
<dt><b>keep_duplicate</b></dt> 
<dd>Configure the parser to keep values for duplicate fields found in the control information (when <b>allow_duplicate</b> is enabled), as array references. Value can be 0 (default) or 1.</dd> 
<dt><b>drop_empty</b></dt> 
<dd>Defines if empty fields are dropped during the output. Value can be 0 (default) or 1.</dd> 
<dt><b>is_pgp_signed</b></dt> 
<dd>Set by the parser (starting in dpkg 1.17.0) if it finds an OpenPGP signature around the control information. Value can be 0 (default) or 1, and undef when the option is not supported by the code (in versions older than dpkg 1.17.0).</dd>
</dl> 
<dl> 
<dt>$c-&gt;set_options($option, %opts)</dt> 
<dd>Changes the value of one or more options.</dd> 
<dt>$value = $c-&gt;get_option($option)</dt> 
<dd>Returns the value of the corresponding option.</dd> 
<dt>$c-&gt;parse_error($file, $fmt, ...)</dt> 
<dd>Prints an error message and dies on syntax parse errors.</dd> 
<dt>$c-&gt;parse($fh, $description)</dt> 
<dd>Parse a control file from the given filehandle. Exits in case of errors. $description is used to describe the filehandle, ideally it's a filename or a description of where the data comes from. It's used in error messages. When called multiple times, the parsed fields are accumulated. <p>Returns true if some fields have been parsed.</p> </dd> 
<dt>$c-&gt;load($file)</dt> 
<dd>Parse the content of $file. Exits in case of errors. Returns true if some fields have been parsed.</dd> 
<dt>$c-&gt;find_custom_field($name)</dt> 
<dd>Scan the fields and look for a user specific field whose name matches the following regex: /X[SBC]*-$name/i. Return the name of the field found or undef if nothing has been found.</dd> 
<dt>$c-&gt;get_custom_field($name)</dt> 
<dd>Identify a user field and retrieve its value.</dd> 
<dt>$str = $c-&gt;<b>output()</b></dt> 
 
<dt>&quot;$c&quot;</dt> 
<dd>Get a string representation of the control information. The fields are sorted in the order in which they have been read or set except if the order has been overridden with <b>set_output_order()</b>.</dd> 
<dt>$c-&gt;output($fh)</dt> 
<dd>Print the string representation of the control information to a filehandle.</dd> 
<dt>$c-&gt;save($filename)</dt> 
<dd>Write the string representation of the control information to a file.</dd> 
<dt>$c-&gt;set_output_order(@fields)</dt> 
<dd>Define the order in which fields will be displayed in the <b>output()</b> method.</dd> 
<dt>$c-&gt;apply_substvars($substvars)</dt> 
<dd>Update all fields by replacing the variables references with the corresponding value stored in the Dpkg::Substvars object.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.02 (dpkg 1.21.0)</h3>
<p>New option: &quot;keep_duplicate&quot; in <b>new()</b>.</p> <h3>Version 1.01 (dpkg 1.17.2)</h3>
<p>New method: $c-&gt;<b>parse_error()</b>.</p> <h3>Version 1.00 (dpkg 1.17.0)</h3>
<p>Mark the module as public.</p>
