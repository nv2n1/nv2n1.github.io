---
title: "ExtUtils::Typemaps(3)"
name: "extutils-typemaps"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps/"
description: "ExtUtils::Typemaps – Read/Write/Modify Perl/XS typemap files"
---

<p>ExtUtils::Typemaps – Read/Write/Modify Perl/XS typemap files</p> <h2>SYNOPSIS</h2>
<pre><code>  # read/create file
  my $typemap = ExtUtils::Typemaps-&gt;new(file =&gt; 'typemap');
  # alternatively create an in-memory typemap
  # $typemap = ExtUtils::Typemaps-&gt;new();
  # alternatively create an in-memory typemap by parsing a string
  # $typemap = ExtUtils::Typemaps-&gt;new(string =&gt; $sometypemap);
  # add a mapping
  $typemap-&gt;add_typemap(ctype =&gt; 'NV', xstype =&gt; 'T_NV');
  $typemap-&gt;add_inputmap(
     xstype =&gt; 'T_NV', code =&gt; '$var = ($type)SvNV($arg);'
  );
  $typemap-&gt;add_outputmap(
     xstype =&gt; 'T_NV', code =&gt; 'sv_setnv($arg, (NV)$var);'
  );
  $typemap-&gt;add_string(string =&gt; $typemapstring);
                                           # will be parsed and merged
  # remove a mapping (same for remove_typemap and remove_outputmap...)
  $typemap-&gt;remove_inputmap(xstype =&gt; 'SomeType');
  # save a typemap to a file
  $typemap-&gt;write(file =&gt; 'anotherfile.map');
  # merge the other typemap into this one
  $typemap-&gt;merge(typemap =&gt; $another_typemap);</code></pre><h2>DESCRIPTION</h2>
<p>This module can read, modify, create and write Perl XS typemap files. If you don't know what a typemap is, please confer the perlxstut and perlxs manuals.</p>
<p>The module is not entirely round-trip safe: For example it currently simply strips all comments. The order of entries in the maps is, however, preserved.</p>
<p>We check for duplicate entries in the typemap, but do not check for missing &quot;TYPEMAP&quot; entries for &quot;INPUTMAP&quot; or &quot;OUTPUTMAP&quot; entries since these might be hidden in a different typemap.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Returns a new typemap object. Takes an optional &quot;file&quot; parameter. If set, the given file will be read. If the file doesn't exist, an empty typemap is returned.</p>
<p>Alternatively, if the &quot;string&quot; parameter is given, the supplied string will be parsed instead of a file.</p> <h3>file</h3>
<p>Get/set the file that the typemap is written to when the &quot;write&quot; method is called.</p> <h3>add_typemap</h3>
<p>Add a &quot;TYPEMAP&quot; entry to the typemap.</p>
<p>Required named arguments: The &quot;ctype&quot; (e.g. &quot;ctype =&gt; 'double'&quot;) and the &quot;xstype&quot; (e.g. &quot;xstype =&gt; 'T_NV'&quot;).</p>
<p>Optional named arguments: &quot;replace =&gt; 1&quot; forces removal/replacement of existing &quot;TYPEMAP&quot; entries of the same &quot;ctype&quot;. &quot;skip =&gt; 1&quot; triggers a <i>&quot;first come first serve&quot;</i> logic by which new entries that conflict with existing entries are silently ignored.</p>
<p>As an alternative to the named parameters usage, you may pass in an &quot;ExtUtils::Typemaps::Type&quot; object as first argument, a copy of which will be added to the typemap. In that case, only the &quot;replace&quot; or &quot;skip&quot; named parameters may be used after the object. Example:</p>

<pre>  $map-&gt;add_typemap($type_obj, replace =&gt; 1);
</pre> <h3>add_inputmap</h3>
<p>Add an &quot;INPUT&quot; entry to the typemap.</p>
<p>Required named arguments: The &quot;xstype&quot; (e.g. &quot;xstype =&gt; 'T_NV'&quot;) and the &quot;code&quot; to associate with it for input.</p>
<p>Optional named arguments: &quot;replace =&gt; 1&quot; forces removal/replacement of existing &quot;INPUT&quot; entries of the same &quot;xstype&quot;. &quot;skip =&gt; 1&quot; triggers a <i>&quot;first come first serve&quot;</i> logic by which new entries that conflict with existing entries are silently ignored.</p>
<p>As an alternative to the named parameters usage, you may pass in an &quot;ExtUtils::Typemaps::InputMap&quot; object as first argument, a copy of which will be added to the typemap. In that case, only the &quot;replace&quot; or &quot;skip&quot; named parameters may be used after the object. Example:</p>

<pre>  $map-&gt;add_inputmap($type_obj, replace =&gt; 1);
</pre> <h3>add_outputmap</h3>
<p>Add an &quot;OUTPUT&quot; entry to the typemap. Works exactly the same as &quot;add_inputmap&quot;.</p> <h3>add_string</h3>
<p>Parses a string as a typemap and merge it into the typemap object.</p>
<p>Required named argument: &quot;string&quot; to specify the string to parse.</p> <h3>remove_typemap</h3>
<p>Removes a &quot;TYPEMAP&quot; entry from the typemap.</p>
<p>Required named argument: &quot;ctype&quot; to specify the entry to remove from the typemap.</p>
<p>Alternatively, you may pass a single &quot;ExtUtils::Typemaps::Type&quot; object.</p> <h3>remove_inputmap</h3>
<p>Removes an &quot;INPUT&quot; entry from the typemap.</p>
<p>Required named argument: &quot;xstype&quot; to specify the entry to remove from the typemap.</p>
<p>Alternatively, you may pass a single &quot;ExtUtils::Typemaps::InputMap&quot; object.</p> <h3>remove_outputmap</h3>
<p>Removes an &quot;OUTPUT&quot; entry from the typemap.</p>
<p>Required named argument: &quot;xstype&quot; to specify the entry to remove from the typemap.</p>
<p>Alternatively, you may pass a single &quot;ExtUtils::Typemaps::OutputMap&quot; object.</p> <h3>get_typemap</h3>
<p>Fetches an entry of the TYPEMAP section of the typemap.</p>
<p>Mandatory named arguments: The &quot;ctype&quot; of the entry.</p>
<p>Returns the &quot;ExtUtils::Typemaps::Type&quot; object for the entry if found.</p> <h3>get_inputmap</h3>
<p>Fetches an entry of the INPUT section of the typemap.</p>
<p>Mandatory named arguments: The &quot;xstype&quot; of the entry or the &quot;ctype&quot; of the typemap that can be used to find the &quot;xstype&quot;. To wit, the following pieces of code are equivalent:</p>

<pre>  my $type = $typemap-&gt;get_typemap(ctype =&gt; $ctype)
  my $input_map = $typemap-&gt;get_inputmap(xstype =&gt; $type-&gt;xstype);
  my $input_map = $typemap-&gt;get_inputmap(ctype =&gt; $ctype);
</pre>
<p>Returns the &quot;ExtUtils::Typemaps::InputMap&quot; object for the entry if found.</p> <h3>get_outputmap</h3>
<p>Fetches an entry of the OUTPUT section of the typemap.</p>
<p>Mandatory named arguments: The &quot;xstype&quot; of the entry or the &quot;ctype&quot; of the typemap that can be used to resolve the &quot;xstype&quot;. (See above for an example.)</p>
<p>Returns the &quot;ExtUtils::Typemaps::InputMap&quot; object for the entry if found.</p> <h3>write</h3>
<p>Write the typemap to a file. Optionally takes a &quot;file&quot; argument. If given, the typemap will be written to the specified file. If not, the typemap is written to the currently stored file name (see &quot;file&quot; above, this defaults to the file it was read from if any).</p> <h3>as_string</h3>
<p>Generates and returns the string form of the typemap.</p> <h3>as_embedded_typemap</h3>
<p>Generates and returns the string form of the typemap with the appropriate prefix around it for verbatim inclusion into an XS file as an embedded typemap. This will return a string like</p>

<pre>  TYPEMAP: &lt;&lt;END_OF_TYPEMAP
  ... typemap here (see as_string) ...
  END_OF_TYPEMAP
</pre>
<p>The method takes care not to use a HERE-doc end marker that appears in the typemap string itself.</p> <h3>merge</h3>
<p>Merges a given typemap into the object. Note that a failed merge operation leaves the object in an inconsistent state so clone it if necessary.</p>
<p>Mandatory named arguments: Either &quot;typemap =&gt; $another_typemap_obj&quot; or &quot;file =&gt; $path_to_typemap_file&quot; but not both.</p>
<p>Optional arguments: &quot;replace =&gt; 1&quot; to force replacement of existing typemap entries without warning or &quot;skip =&gt; 1&quot; to skip entries that exist already in the typemap.</p> <h3>is_empty</h3>
<p>Returns a bool indicating whether this typemap is entirely empty.</p> <h3>list_mapped_ctypes</h3>
<p>Returns a list of the C types that are mappable by this typemap object.</p> <h3>_get_typemap_hash</h3>
<p>Returns a hash mapping the C types to the XS types:</p>

<pre>  {
    'char **' =&gt; 'T_PACKEDARRAY',
    'bool_t' =&gt; 'T_IV',
    'AV *' =&gt; 'T_AVREF',
    'InputStream' =&gt; 'T_IN',
    'double' =&gt; 'T_DOUBLE',
    # ...
  }
</pre>
<p>This is documented because it is used by &quot;ExtUtils::ParseXS&quot;, but it's not intended for general consumption. May be removed at any time.</p> <h3>_get_inputmap_hash</h3>
<p>Returns a hash mapping the XS types (identifiers) to the corresponding INPUT code:</p>

<pre>  {
    'T_CALLBACK' =&gt; '   $var = make_perl_cb_$type($arg)
  ',
    'T_OUT' =&gt; '    $var = IoOFP(sv_2io($arg))
  ',
    'T_REF_IV_PTR' =&gt; '   if (sv_isa($arg, \\&quot;${ntype}\\&quot;)) {
    # ...
  }
</pre>
<p>This is documented because it is used by &quot;ExtUtils::ParseXS&quot;, but it's not intended for general consumption. May be removed at any time.</p> <h3>_get_outputmap_hash</h3>
<p>Returns a hash mapping the XS types (identifiers) to the corresponding OUTPUT code:</p>

<pre>  {
    'T_CALLBACK' =&gt; '   sv_setpvn($arg, $var.context.value().chp(),
                $var.context.value().size());
  ',
    'T_OUT' =&gt; '    {
            GV *gv = (GV *)sv_newmortal();
            gv_init_pvn(gv, gv_stashpvs(&quot;$Package&quot;,1),
                       &quot;__ANONIO__&quot;,10,0);
            if ( do_open(gv, &quot;+&gt;&amp;&quot;, 3, FALSE, 0, 0, $var) )
                sv_setsv(
                  $arg,
                  sv_bless(newRV((SV*)gv), gv_stashpv(&quot;$Package&quot;,1))
                );
            else
                $arg = &amp;PL_sv_undef;
         }
  ',
    # ...
  }
</pre>
<p>This is documented because it is used by &quot;ExtUtils::ParseXS&quot;, but it's not intended for general consumption. May be removed at any time.</p> <h3>_get_prototype_hash</h3>
<p>Returns a hash mapping the C types of the typemap to their corresponding prototypes.</p>

<pre>  {
    'char **' =&gt; '$',
    'bool_t' =&gt; '$',
    'AV *' =&gt; '$',
    'InputStream' =&gt; '$',
    'double' =&gt; '$',
    # ...
  }
</pre>
<p>This is documented because it is used by &quot;ExtUtils::ParseXS&quot;, but it's not intended for general consumption. May be removed at any time.</p> <h3>clone</h3>
<p>Creates and returns a clone of a full typemaps object.</p>
<p>Takes named parameters: If &quot;shallow&quot; is true, the clone will share the actual individual type/input/outputmap objects, but not share their storage. Use with caution. Without &quot;shallow&quot;, the clone will be fully independent.</p> <h3>tidy_type</h3>
<p>Function to (heuristically) canonicalize a C type in terms of white space. Works to some degree with C++ types. For example,</p>

<pre>    $halfway_canonical_type = tidy_type('  int *  * const   *  ');
</pre>
<p>returns 'int ** const *'.</p>
<p>Moved from &quot;ExtUtils::ParseXS&quot;.</p> <h2>CAVEATS</h2>
<p>Inherits some evil code from &quot;ExtUtils::ParseXS&quot;.</p> <h2>SEE ALSO</h2>
<p>The parser is heavily inspired from the one in ExtUtils::ParseXS.</p>
<p>For details on typemaps: perlxstut, perlxs.</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &quot;&lt;smueller@cpan.org&quot;&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2013 Steffen Mueller</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
