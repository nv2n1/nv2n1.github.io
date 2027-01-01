---
title: "Perl::Critic::Utils::POD(3)"
name: "perl-critic-utils-pod"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-utils-pod/"
description: "Perl::Critic::Utils::POD – Utility functions for dealing with POD."
---

<p>Perl::Critic::Utils::POD – Utility functions for dealing with POD.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Perl::Critic::Utils::POD qw&lt; get_pod_section_from_file &gt;;
    my $synopsis =
        get_pod_section_from_file('Perl/Critic/Utils/POD.pm', 'SYNOPSIS');
    my $see_also =
        get_pod_section_from_filehandle($file_handle, 'SEE ALSO');
    my $see_also_content = trim_pod_section($see_also);
    # "Utility functions for dealing with POD."
    my $module_abstract =
        get_module_abstract_from_file('Perl/Critic/Utils/POD.pm');
    my $module_abstract =
        get_module_abstract_from_filehandle($file_handle);</code></pre><h2>DESCRIPTION</h2>
<p>Provides means of accessing chunks of POD.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public module. Any changes to its interface will go through a deprecation cycle.</p> <h2>IMPORTABLE SUBROUTINES</h2>
<dl> 
<dt>get_pod_file_for_module( $module_name )</dt> 
<dd>Figure out where to find the POD for the parameter. <p>This depends upon the module already being loaded; it will not find the path for arbitrary modules.</p> <p>If there is a file with a &quot;.pod&quot; extension next to the real module location, it will be returned in preference to the actual module.</p> </dd> 
<dt>&quot;get_raw_pod_section_from_file( $file_name, $section_name )&quot;</dt> 
<dd>Retrieves the specified section of POD (i.e. something marked by &quot;=head1&quot;) from the file. This is uninterpreted; escapes are not processed and any sub-sections will be present. E.g. if the content contains &quot;C&lt;$x&gt;&quot;, the return value will contain &quot;C&lt;$x&gt;&quot;. <p>Returns nothing if no such section is found.</p> <p>Throws a Perl::Critic::Exception::IO if there's a problem with the file.</p> </dd> 
<dt>&quot;get_raw_pod_section_from_filehandle( $file_handle, $section_name )&quot;</dt> 
<dd>Does the same as get_raw_pod_section_from_file(), but with a file handle.</dd> 
<dt>&quot;get_raw_pod_section_from_string( $source, $section_name )&quot;</dt> 
<dd>Does the same as get_raw_pod_section_from_file(), but with a string that contains the raw POD.</dd> 
<dt>&quot;get_raw_pod_section_for_module( $module_name, $section_name )&quot;</dt> 
<dd>Does the same as get_raw_pod_section_from_file(), but with a module name. <p>Throws a Perl::Critic::Exception::Generic if a file containing POD for the module can't be found.</p> </dd> 
<dt>&quot;get_pod_section_from_file( $file_name, $section_name )&quot;</dt> 
<dd>Retrieves the specified section of POD (i.e. something marked by &quot;=head1&quot;) from the file. This is interpreted into plain text. <p>Returns nothing if no such section is found.</p> <p>Throws a Perl::Critic::Exception::IO if there's a problem with the file.</p> </dd> 
<dt>&quot;get_pod_section_from_filehandle( $file_handle, $section_name )&quot;</dt> 
<dd>Does the same as get_pod_section_from_file(), but with a file handle.</dd> 
<dt>&quot;get_pod_section_from_string( $source, $section_name )&quot;</dt> 
<dd>Does the same as get_pod_section_from_file(), but with a string that contains the raw POD.</dd> 
<dt>&quot;get_pod_section_for_module( $module_name, $section_name )&quot;</dt> 
<dd>Does the same as get_pod_section_from_file(), but with a module name. <p>Throws a Perl::Critic::Exception::Generic if a file containing POD for the module can't be found.</p> </dd> 
<dt>trim_raw_pod_section( $pod_section )</dt> 
<dd>Returns a copy of the parameter, with any starting &quot;=item1 BLAH&quot; removed and all leading and trailing whitespace (including newlines) removed after that. <p>For example, using one of the &quot;get_raw_pod_section_from_*&quot; functions to get the &quot;NAME&quot; section of this module and then calling trim_raw_pod_section() on the result would give you &quot;Perl::Critic::Utils::POD - Utility functions for dealing with POD.&quot;.</p> </dd> 
<dt>trim_pod_section( $pod_section )</dt> 
<dd>Returns a copy of the parameter, with any starting line removed and leading blank lines and trailing whitespace (including newlines) removed after that. Note that only leading whitespace on the first real line of the section will remain. <p>Since this cannot count upon a &quot;=item1&quot; marker, this is much less reliable than trim_raw_pod_section().</p> </dd> 
<dt>get_raw_module_abstract_from_file( $file_name )</dt> 
<dd>Attempts to parse the &quot;NAME&quot; section of the specified file and get the abstract of the module from that. If it succeeds, it returns the abstract. If it fails, either because there is no &quot;NAME&quot; section or there is no abstract after the module name, returns nothing. If it looks like there's a malformed abstract, throws a Perl::Critic::Exception::Fatal::Generic. <p>Example &quot;well formed&quot; &quot;NAME&quot; sections without abstracts:</p>  <pre>    Some::Module
    Some::Other::Module -
    </pre> <p>Example &quot;NAME&quot; sections that will result in an exception:</p>  <pre>    Some::Bad::Module This has no hyphen.
    Some::Mean::Module -- This has double hyphens.
    Some::Nasty::Module - This one attempts to
    span multiple lines.
    </pre> </dd> 
<dt>get_raw_module_abstract_from_filehandle( $file_handle )</dt> 
<dd>Does the same as get_raw_module_abstract_from_file(), but with a file handle.</dd> 
<dt>get_raw_module_abstract_from_string( $source )</dt> 
<dd>Does the same as get_raw_module_abstract_from_file(), but with a string that contains the raw POD.</dd> 
<dt>get_raw_module_abstract_for_module( $module_name )</dt> 
<dd>Does the same as get_raw_module_abstract_from_file(), but for a module name.</dd> 
<dt>get_module_abstract_from_file( $file_name )</dt> 
<dd>Does the same as get_raw_module_abstract_from_file(), but with escapes interpreted.</dd> 
<dt>get_module_abstract_from_filehandle( $file_handle )</dt> 
<dd>Does the same as get_module_abstract_from_file(), but with a file handle.</dd> 
<dt>get_module_abstract_from_string( $source )</dt> 
<dd>Does the same as get_module_abstract_from_file(), but with a string that contains the raw POD.</dd> 
<dt>get_module_abstract_for_module( $module_name )</dt> 
<dd>Does the same as get_module_abstract_from_file(), but for a module name.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
