---
title: "Dpkg::Substvars(3)"
name: "dpkg-substvars"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-substvars/"
description: "Dpkg::Substvars – handle variable substitution in strings"
---

<p>Dpkg::Substvars – handle variable substitution in strings</p> <h2>DESCRIPTION</h2>
<p>It provides a class which is able to substitute variables in strings.</p> <h2>METHODS</h2>
<dl> 
<dt>$s = Dpkg::Substvars-&gt;new($file)</dt> 
<dd>Create a new object that can do substitutions. By default it contains generic substitutions like ${Newline}, ${Space}, ${Tab}, ${dpkg:Version} and ${dpkg:Upstream-Version}. <p>Additional substitutions will be read from the $file passed as parameter.</p> <p>It keeps track of which substitutions were actually used (only counting <b>substvars()</b>, not <b>get()</b>), and warns about unused substvars when asked to. The substitutions that are always present are not included in these warnings.</p> </dd> 
<dt>$s-&gt;set($key, $value)</dt> 
<dd>Add/replace a substitution.</dd> 
<dt>$s-&gt;set_as_used($key, $value)</dt> 
<dd>Add/replace a substitution and mark it as used (no warnings will be produced even if unused).</dd> 
<dt>$s-&gt;set_as_auto($key, $value)</dt> 
<dd>Add/replace a substitution and mark it as used and automatic (no warnings will be produced even if unused), and will not be emitted into the substvars file.</dd> 
<dt>$s-&gt;set_as_optional($key, $value)</dt> 
<dd>Add/replace a substitution and mark it as used and optional (no warnings will be produced even if unused).</dd> 
<dt>$s-&gt;set_as_required($key, $value)</dt> 
<dd>Add/replace a substitution and mark it as required (an error will be produced if it is not used).</dd> 
<dt>$s-&gt;set_as_implicit($key, $value)</dt> 
<dd>Add/replace a substitution and mark it as implicit, where a field will be automatically instantiated if not already present.</dd> 
<dt>$s-&gt;get($key)</dt> 
<dd>Get the value of a given substitution.</dd> 
<dt>$s-&gt;delete($key)</dt> 
<dd>Remove a given substitution.</dd> 
<dt>$s-&gt;mark_as_used($key)</dt> 
<dd>Prevents warnings about a unused substitution, for example if it is provided by default.</dd> 
<dt>$s-&gt;parse($fh, $desc)</dt> 
<dd>Add new substitutions read from the filehandle. $desc is used to identify the filehandle in error messages. <p>Returns the number of substitutions that have been parsed with success.</p> </dd> 
<dt>$s-&gt;load($file)</dt> 
<dd>Add new substitutions read from $file.</dd> 
<dt>$s-&gt;set_version_substvars($sourceversion, $binaryversion)</dt> 
<dd>Defines ${binary:Version}, ${source:Version} and ${source:Upstream-Version} based on the given version strings. <p>These will never be warned about when unused.</p> </dd> 
<dt>$s-&gt;<b>set_arch_substvars()</b></dt> 
<dd>Defines architecture variables: ${Arch}. <p>This will never be warned about when unused.</p> </dd> 
<dt>$s-&gt;<b>set_vendor_substvars()</b></dt> 
<dd>Defines vendor variables: ${vendor:Name} and ${vendor:Id}. <p>These will never be warned about when unused.</p> </dd> 
<dt>$s-&gt;<b>set_desc_substvars()</b></dt> 
<dd>Defines source description variables: ${source:Synopsis} and ${source:Extended-Description}. <p>These will never be warned about when unused.</p> </dd> 
<dt>$s-&gt;set_field_substvars($ctrl, $prefix)</dt> 
<dd>Defines field variables from a Dpkg::Control object, with each variable having the form &quot;${$prefix:$field}&quot;. <p>They will never be warned about when unused.</p> </dd> 
<dt>@substvars = $s-&gt;<b>get_implicit_substvars()</b></dt> 
<dd>Returns a list of implicit substitution variables to be used by the calling program, by appending them to specific text.</dd> 
<dt>$newstring = $s-&gt;substvars($string)</dt> 
<dd>Substitutes variables in $string and return the result in $newstring.</dd> 
<dt>$s-&gt;<b>warn_about_unused()</b></dt> 
<dd>Issues warning about any variables that were set, but not used.</dd> 
<dt>$s-&gt;set_msg_prefix($prefix)</dt> 
<dd>Define a prefix displayed before all warnings/error messages output by the module.</dd> 
<dt>$s-&gt;filter(%opts)</dt> 
<dd>Filter the substitution variables. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>remove</b></dt> 
<dd>A function returning a boolean, used to decide whether to remove a substitution variable, executed as $opts{remove}-&gt;($var).</dd> 
<dt><b>keep</b></dt> 
<dd>A function returning a boolean, used to decide whether to keep the substitution variable, executed as $opts{keep}-&gt;($var).</dd>
</dl> 
<dl> 
<dt>&quot;$s&quot;</dt> 
<dd>Return a string representation of all substitutions variables except the automatic ones.</dd> 
<dt>$str = $s-&gt;output([$fh])</dt> 
<dd>Return all substitutions variables except the automatic ones. If $fh is passed print them into the filehandle.</dd> 
<dt>$s-&gt;save($file)</dt> 
<dd>Store all substitutions variables except the automatic ones in the indicated file.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 2.04 (dpkg 1.23.0)</h3>
<p>New feature: Add support for implicit substitution variables.</p>
<p>New method: $s-&gt;<b>set_as_implicit()</b>, $s-&gt;<b>get_implicit_substvars()</b>.</p> <h3>Version 2.03 (dpkg 1.22.15)</h3>
<p>New methods: $s-&gt;<b>set_as_optional()</b>, $s-&gt;<b>set_as_required()</b>.</p> <h3>Version 2.02 (dpkg 1.22.7)</h3>
<p>New feature: Add support for required substitution variables.</p> <h3>Version 2.01 (dpkg 1.21.8)</h3>
<p>New feature: Add support for optional substitution variables.</p> <h3>Version 2.00 (dpkg 1.20.0)</h3>
<p>Remove method: $s-&gt;<b>no_warn()</b>.</p>
<p>New method: $s-&gt;<b>set_vendor_substvars()</b>.</p> <h3>Version 1.06 (dpkg 1.19.0)</h3>
<p>New method: $s-&gt;<b>set_desc_substvars()</b>.</p> <h3>Version 1.05 (dpkg 1.18.11)</h3>
<p>Obsolete substvar: Emit an error on Source-Version substvar usage.</p>
<p>New return: $s-&gt;<b>parse()</b> now returns the number of parsed substvars.</p>
<p>New method: $s-&gt;<b>set_field_substvars()</b>.</p> <h3>Version 1.04 (dpkg 1.18.0)</h3>
<p>New method: $s-&gt;<b>filter()</b>.</p> <h3>Version 1.03 (dpkg 1.17.11)</h3>
<p>New method: $s-&gt;<b>set_as_auto()</b>.</p> <h3>Version 1.02 (dpkg 1.16.5)</h3>
<p>New argument: Accept a $binaryversion in $s-&gt;<b>set_version_substvars()</b>, passing a single argument is still supported.</p>
<p>New method: $s-&gt;<b>mark_as_used()</b>.</p>
<p>Deprecated method: $s-&gt;<b>no_warn()</b>, use $s-&gt;<b>mark_as_used()</b> instead.</p> <h3>Version 1.01 (dpkg 1.16.4)</h3>
<p>New method: $s-&gt;<b>set_as_used()</b>.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
