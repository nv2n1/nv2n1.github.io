---
title: "ExtUtils::XSBuilder::WrapXS(3)"
name: "extutils-xsbuilder-wrapxs"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xsbuilder-wrapxs/"
description: "ExtUtils::XSBuilder::WrapXS – create perl XS wrappers for C functions"
---

<p>ExtUtils::XSBuilder::WrapXS – create perl XS wrappers for C functions</p> <h3>DESCRIPTION</h3>
<p>For more information, see ExtUtils::XSBuilder</p> <h3>new_parsesource (o)</h3>
<p>Returns an array ref of new ParseSource objects for all source files that should be used to generate XS files</p> <h3>new_typemap (o)</h3>
<p>Returns a new typemap object</p> <h3>new_podtemplate (o)</h3>
<p>Returns a new podtemplate object</p> <h3>xs_includes (o)</h3>
<p>Returns a list of XS include files.</p>
<p>Default: use all include files that &quot;ParseSource::find_includes&quot; returns, but strip path info</p> <h3>xs_glue_dirs (o)</h3>
<p>Returns a list of additional XS glue directories to seach for maps in.</p> <h3>xs_base_dir (o)</h3>
<p>Returns a directory which serves as a base for other directories.</p>
<p>Default: '.'</p> <h3>xs_map_dir (o)</h3>
<p>Returns the directory to search for map files in</p>
<p>Default: &quot;&lt;xs_base_dir&quot;/xsbuilder/maps&gt;</p> <h3>xs_incsrc_dir (o)</h3>
<p>Returns the directory to search for files to include into the source. For example, &quot;&lt;xs_incsrc_dir&quot;/Apache/DAV/Resource/Resource_pm&gt; will be included into the &quot;Apache::DAV::Resource&quot; module.</p>
<p>Default: &quot;&lt;xs_base_dir&quot;/xsbuilder&gt;</p> <h3>xs_include_dir (o)</h3>
<p>Returns a directory to search for include files for pm and XS</p>
<p>Default: &quot;&lt;xs_base_dir&quot;/xsinclude&gt;</p> <h3>xs_target_dir (o)</h3>
<p>Returns the directory to write generated XS and header files in</p>
<p>Default: &quot;&lt;xs_base_dir&quot;/xs&gt;</p> <h3>makefilepl_text (o)</h3>
<p>Returns text for Makefile.PL</p> <h3>h_filename_prefix (o)</h3>
<p>Defines a prefix for generated header files</p>
<p>Default: 'xs_'</p> <h3>my_xs_prefix (o)</h3>
<p>Defines a prefix used for all XS functions</p>
<p>Default: 'xs_'</p> <h3>my_cnv_prefix (o)</h3>
<p>Defines a prefix used for all conversion functions/macros.</p>
<p>Default: &quot;my_xs_prefix&quot;</p> <h3>needs_prefix (o, name)</h3>
<p>Returns true if the passed name should be prefixed</p> <h3>pm_text (o, module, isa, code)</h3>
<p>Returns the text of a &quot;.pm&quot; file, or undef if no &quot;.pm&quot; file should be written.</p>
<p>Default: Create a &quot;.pm&quot; file which bootstraps the XS code</p> <h3>mapline_elem (o, elem)</h3>
<p>Called for each structure element that is written to the map file by checkmaps. Allows the user to change the element name, for example adding a different perl name.</p>
<p>Default: returns the element unmodified</p> <h3>mapline_func (o)</h3>
<p>Called for each function that is written to the map file by checkmaps. Allows the user to change the function name, for example adding a different perl name.</p>
<p>Default: returns the element unmodified</p>
