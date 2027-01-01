---
title: "Glib::GenPod(3)"
name: "glib-genpod"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-genpod/"
description: "Glib::GenPod – POD generation utilities for Glib-based modules"
---

<p>Glib::GenPod – POD generation utilities for Glib-based modules</p> <h2>SYNOPSIS</h2>
<pre><code> use Glib::GenPod;
 # use the defaults:
 xsdoc2pod ($xsdocparse_output_file, $destination_dir);
 # or take matters into your own hands
 require $xsdocparse_output_file;
 foreach my $package (sort keys %$data) {
     print "=head1 NAME\n\n$package\n\n";
     print "=head1 METHODS\n\n" . podify_methods ($package) . "\n\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module includes several utilities for creating pod for xs-based Perl modules which build on the Glib module's foundations. The most important bits are the logic to convert the data structures created by xsdocparse.pl to describe xsubs and pods into method docs, with call signatures and argument descriptions, and converting C type names into Perl type names. The rest of the module is mostly boiler-plate code to format and pretty-print information that may be queried from the Glib type system.</p>
<p>To make life easy for module maintainers, we also include a do-it-all function, <b>xsdoc2pod()</b>, which does pretty much everything for you. All of the pieces it uses are publically usable, so you can do whatever you like if you don't like the default output.</p> <h2>DOCUMENTING THE XS FILES</h2>
<p>All of the information used as input to the methods included here comes from the XS files of your project, and is extracted by Glib::ParseXSDoc's &quot;xsdocparse&quot;. This function creates an file containing Perl code that may be eval'd or require'd to recreate the parsed data structures, which are a list of pods from the verbatim C portion of the XS file (the xs api docs), and a hash of the remaining data, keyed by package name, and including the pods and xsubs read from the rest of each XS file following the first MODULE line.</p>
<p>Several custom POD directives are recognized in the XSubs section. Note that each one is sought as a paragraph starter, and must follow a &quot;=cut&quot; directive.</p>
<dl> 
<dt>=for object Package::Name</dt> 
<dd>All xsubs and pod from here until the next object directive or MODULE line will be placed under the key '<i>Package::Name</i>' in xsdocparse's data structure. Everything from this line to the next &quot;=cut&quot; is included as a description POD.</dd> 
<dt>=for object Package::Name (Other::Package::Name)</dt> 
<dd>Generate POD in <i>Package::Name</i> but for the package <i>Other::Package::Name</i>. This is useful if you want POD to appear in a different namespace but still want the automatically generated hierarchy, signal and property listing, etc. from the original namespace. For example:  <pre>  =for object Gnome2::PanelApplet::main (Gnome2::PanelApplet)
  =cut
    </pre> <p>This will create Gnome2/PanelApplet/main.pod containing the automatically generated documentation for Gnome2::PanelApplet (hierarchy, signals, etc.) plus the method listing from the current XS file.</p> </dd> 
<dt>=for enum Package::Name</dt> 
 
<dt>=for flags Package::Name</dt> 
<dd>This causes xsdoc2pod to call &quot;podify_values&quot; on <i>Package::Name</i> when writing the pod for the current package (as set by an object directive or MODULE line). Any text in this paragraph, to the next &quot;=cut&quot;, is included in that section.</dd> 
<dt>=for deprecated_by Package::Name</dt> 
<dd>Used to add a deprecation warning, indicating <i>Package::Name</i> as an alternative way to achieve the same functionality. There may be any number these in each package.</dd> 
<dt>=for see_also some_thing_to_see</dt> 
<dd>Used to add extra see alsos onto the end of the parents, if any, for a given object. Anything following the space behind see_also up to the end of the line will be placed onto the list of &quot;see also&quot;s. There may be any number of these in each package.</dd> 
<dt>=for apidoc</dt> 
 
<dt>=for apidoc Full::Symbol::name</dt> 
<dd>Paragraphs of this type document xsubs, and are associated with the xsubs by xsdocparse.pl. If the full symbol name is not included, the paragraph must be attached to the xsub declaration (no blank lines between &quot;=cut&quot; and the xsub). <p>Within the apidoc PODs, we recognize a few special directives (the &quot;for\s+&quot; is optional on these):</p> </dd>
</dl> <dl> 
<dt>=for signature ...</dt> 
<dd>Override the generated call signature with the ... text. If you include multiple signature directives, they will all be used. This is handy when you want to change the return type or list different ways to invoke an overloaded method, like this:  <pre> =for apidoc
 =signature bool Class-&gt;foo
 =signature ($thing, @other) = $object-&gt;foo ($it, $something)
 Text in here is included in the generated documentation.
 You can actually include signature and arg directives
 at any point in this pod -- they are stripped after.
 In fact, any pod is valid in here, until the =cut.
 =cut
 void foo (...)
     PPCODE:
        /* crazy code follows */
    </pre> </dd> 
<dt>=for arg name (type) description</dt> 
 
<dt>=for arg name description</dt> 
<dd>The arg directive adds or overrides an argument description. The description text is optional, as is the type specification (the part in parentheses). If you want to hide an argument, specify &quot;__hide__&quot; as its type. The arg name does <i>not</i> need to include a sigil, as dollar signs will be added. FIXME what about @ for lists?</dd>
</dl> <p>Also, we honor a couple of &quot;modifiers&quot; on the =for apidoc line, following the symbol name, if present:</p>
<dl> 
<dt>- __hide__</dt> 
<dd>Do not document this xsub. This is handy in certain situations, e.g., for private functions. DESTROY always has this turned on, for example.</dd> 
<dt>- __gerror__</dt> 
<dd>This function or method can generate a Glib::Error exception.</dd> 
<dt>- __function__</dt> 
<dd>Generate a function-style signature for this xsub. The default is to generate method-style signatures.</dd> 
<dt>- __deprecated__</dt> 
<dd>This function or method is deprecated and should not be used in newly written code.</dd>
</dl> <p>(These are actually handled by Glib::ParseXSDoc, but we list them here because, well, they're an important part of how you document the XS files.)</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>xsdoc2pod ($datafile, $outdir='blib/lib', index=undef)</dt> 
<dd>Given a <i>$datafile</i><i></i> containing the output of xsdocparse.pl, create in <i></i><i>$outdir</i><i></i> a pod file for each package, containing everything we can think of for that module. Output is controlled by the &quot;=for object&quot; directives and such in the source code. <p>If you don't want each package to create a separate pod file, then use this function's code as a starting point for your own pretty-printer.</p> </dd> 
<dt>add_types (@filenames)</dt> 
<dd>Parse the given <i>@filenames</i><i></i> for entries to add to the %basic_types used for C type name to Perl package name mappings of types that are not registered with the Glib type system. The file format is dead simple: blank lines are ignored; /#.*$/ is stripped from each line as comments; the first token on each line is considered to be a C type name, and the remaining tokens are the description of that type. For example, a valid file may look like this:  <pre>  # a couple of special types
  FooBar      Foo::Bar
  Frob        localized frobnicator
    </pre> <p>C type decorations such as &quot;const&quot; and &quot;*&quot; are implied (do not include them), and the _ornull variant is handled for you.</p> </dd> 
<dt>$string = podify_properties ($packagename)</dt> 
<dd>Pretty-print the object properties owned by the Glib::Object derivative <i>$packagename</i><i></i> and return the text as a string. Returns undef if there are no properties or <i></i><i>$package</i><i></i> is not a Glib::Object.</dd> 
<dt>$string = podify_child_properties ($packagename)</dt> 
<dd>Pretty-print the child properties owned by the Gtk2::Container derivative <i>$packagename</i><i></i> and return the text as a string. Returns undef if there are no child properties or <i></i><i>$package</i><i></i> is not a Gtk2::Container or similar class with a list_child_properties() method.</dd> 
<dt>$string = podify_style_properties ($packagename)</dt> 
<dd>Pretty-print the style properties owned by the Gtk2::Widget derivative <i>$packagename</i><i></i> and return the text as a string. Returns undef if there are no style properties or <i></i><i>$package</i><i></i> is not a Gtk2::Widget or similar class with a list_style_properties() method.</dd> 
<dt>$string = podify_values ($packagename)</dt> 
<dd>List and pretty-print the values of the GEnum or GFlags type <i>$packagename</i><i></i>, and return the text as a string. Returns undef if <i></i><i>$packagename</i><i></i> isn't an enum or flags type.</dd> 
<dt>$string = podify_signals ($packagename)</dt> 
<dd>Query, list, and pretty-print the signals associated with <i>$packagename</i><i></i>. Returns the text as a string, or undef if there are no signals or <i></i><i>$packagename</i><i></i> is not a Glib::Object derivative.</dd> 
<dt>$string = podify_deprecated_by ($packagename, @deprecated_by)</dt> 
<dd>Creates a deprecation warning for $packagename, suggesting using the items inside @deprecated_by instead.</dd> 
<dt>$string = podify_pods ($pods, $position)</dt> 
<dd>Helper function to allow specific placement of generic pod within the auto generated pages. Pod sections starting out with =for position XXX, where XXX is one of the following will be placed at a specified position. In the case of pod that is to be placed after a particular section that doesn't exist, that pod will be still be placed there. <p>This function is called at all of the specified points through out the process of generating pod for a page. Any pod matching the <i>position</i> passed will be returned, undef if no matches were found. If <i>position</i> is undef all pods without specific position information will be returned. <i>pods</i> is a reference to an array of pod hashes.</p> </dd>
</dl> <ul> <li>SYNOPSIS <p>After the NAME section</p> </li> <li>DESCRIPTION <p>After the SYNOPSIS section.</p> </li> <li>post_hierarchy <p>After the HIERARCHY section.</p> </li> <li>post_interfaces <p>After the INTERFACE section.</p> </li> <li>post_methods <p>After the METHODS section.</p> </li> <li>post_properties <p>After the PROPERTIES section.</p> </li> <li>post_signals <p>After the SIGNALS section.</p> </li> <li>post_enums <p>After the ENUMS AND FLAGS section.</p> </li> <li>SEE_ALSO <p>Replacing the autogenerated SEE ALSO section completely.</p> </li> <li>COPYRIGHT <p>Replacing the autogenerated COPYRIGHT section completely.</p> </li>
</ul> 
<dl> 
<dt>$string = podify_ancestors ($packagename)</dt> 
<dd>Pretty-prints the ancestry of <i>$packagename</i><i></i> from the Glib type system's point of view. This uses Glib::Type-&gt;list_ancestors; see that function's docs for an explanation of why that's different from looking at @ISA. <p>Returns the new text as a string, or undef if <i>$packagename</i><i></i> is not a registered GType.</p> </dd> 
<dt>$string = podify_interfaces ($packagename)</dt> 
<dd>Pretty-print the list of GInterfaces that <i>$packagename</i><i></i> implements. Returns the text as a string, or undef if the type implements no interfaces.</dd> 
<dt>$string = podify_methods ($packagename)</dt> 
<dd>Call &quot;xsub_to_pod&quot; on all the xsubs under the key <i>$packagename</i><i></i> in the data extracted by xsdocparse.pl. <p>Returns the new text as a string, or undef if there are no xsubs in <i>$packagename</i><i></i>.</p> </dd> 
<dt>$string = podify_see_alsos (@entries)</dt> 
<dd>Creates a list of links to be placed in the SEE ALSO section of the page. Returns undef if nothing is in the input list.</dd> 
<dt>$string = get_copyright</dt> 
<dd>Returns a string that will/should be placed on each page. You can control the text of this string by calling the class method <i>set_copyright</i>. <p>If no text has been set, we will attempt to create one for you, using what has been passed to <i>set_year</i>, <i>set_authors</i>, and <i>set_main_mod</i>. The year defaults to the current year, the authors default to 'The Gtk2-Perl Team', and the main mod is empty by default. You want the main mod to be set to the main module of your extension for the SEE ALSO section, and on the assumption that a decent license notice can be found in that module's doc, we point the reader there.</p> <p>So, in general, you will want to specify at least one of these, so that you don't credit your work to us under the LGPL.</p> <p>To set them do something similar to the following in the first part of your postamble section in Makefile.PL. All occurrences of &lt;br&gt; in the copyright are replaced with newlines, to make it easier to put in a multi-line string.</p>  <pre>  POD_SET=Glib::GenPod::set_copyright(qq{Copyright 1999 team-foobar&lt;br&gt;LGPL});
    </pre> <p><b>Glib::MakeHelper::postamble_docs_full()</b> does this sort of thing for you.</p> </dd>
</dl> <h3>Helpers</h3>
<dl> 
<dt>$perl_type = convert_type ($ctypestring)</dt> 
<dd>Convert a C type name to a Perl type name. <p>Uses %Glib::GenPod::basic_types to look for some known basic types, and uses Glib::Type-&gt;package_from_cname to look up the registered package corresponding to a C type name. If no suitable mapping can be found, this just returns the input string.</p> </dd> 
<dt>$string = xsub_to_pod ($xsub, $sigprefix='')</dt> 
<dd>Convert an xsub hash into a string of pod describing it. Includes the call signature, argument listing, and description, honoring special switches in the description pod (arg and signature overrides).</dd> 
<dt>$string = compile_signature ($xsub)</dt> 
<dd>Given an xsub hash, return a string with the call signature for that xsub.</dd> 
<dt>$string = fixup_arg_name ($name)</dt> 
<dd>Prepend a $ to anything that's not the literal ellipsis string '...'.</dd> 
<dt>fixup_default</dt> 
<dd>Mangle default parameter values from C to Perl values. Mostly, this does NULL =&gt; undef.</dd> 
<dt>convert_arg_type</dt> 
<dd>C type to Perl type conversion for argument types.</dd> 
<dt>convert_return_type_to_name</dt> 
<dd>C type to Perl type conversion suitable for return types.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Glib::ParseXSDoc</p> <h2>AUTHORS</h2>
<p>muppet bashed out the xsub signature generation in a few hours on a wednesday night when band practice was cancelled at the last minute; he and ross mcfarland hacked this module together via irc and email over the next few days.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2004, 2010-2013 by the gtk2-perl team</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the Lesser General Public License (LGPL). For more information, see http://www.fsf.org/licenses/lgpl.txt</p>
