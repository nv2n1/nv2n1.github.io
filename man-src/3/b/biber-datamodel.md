---
title: "Biber::DataModel(3)"
name: "biber-datamodel"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-datamodel/"
description: "Biber::DataModel – Biber::DataModel objects"
---

<p>Biber::DataModel – Biber::DataModel objects</p> <h3>new</h3>
<pre>    Initialize a Biber::DataModel object
    We are passing in an array of datamodels as there may be more than one in tool
    mode - the one from biber-tool.conf and modifications in a user .conf
    We first merge these before extracting data. In case of conflicts, user .conf
    datamodel takes precedence.
</pre> <h3>get_outcase</h3>
<pre>    Returns the original datamodel field/entrytype case for output
</pre> <h3>constants</h3>
<pre>    Returns array ref of constant names
</pre> <h3>get_constant_type</h3>
<pre>    Returns a constant type
</pre> <h3>get_constant_value</h3>
<pre>    Returns a constant value
</pre> <h3>is_multiscript</h3>
<pre>    Returns boolean to say if a field is a multiscript field
</pre> <h3>fieldtypes</h3>
<pre>    Returns array ref of legal fieldtypes
</pre> <h3>datatypes</h3>
<pre>    Returns array ref of legal datatypes
</pre> <h3>is_field</h3>
<pre>    Returns boolean to say if a field is a legal field.
    Allows for fields with meta markers whose marked field should be in
    the datamodel.
</pre> <h3>entrytypes</h3>
<pre>    Returns array ref of legal entrytypes
</pre> <h3>is_entrytype</h3>
<pre>    Returns boolean to say if an entrytype is a legal entrytype
</pre> <h3>is_field_for_entrytype</h3>
<pre>    Returns boolean to say if a field is legal for an entrytype
</pre> <h3>entrytype_is_skipout</h3>
<pre>    Returns boolean depending on whether an entrytype is to be skipped on output
</pre> <h3>get_fields_of_fieldtype</h3>
<pre>    Retrieve fields of a certain biblatex fieldtype from data model
    Return in sorted order so that bbl order doesn't change when changing
    .bcf. This really messes up tests otherwise.
</pre> <h3>get_fields_of_fieldformat</h3>
<pre>    Retrieve fields of a certain format from data model
    Return in sorted order so that bbl order doesn't change when changing
    .bcf. This really messes up tests otherwise.
</pre> <h3>get_fields_of_datatype</h3>
<pre>    Retrieve fields of a certain biblatex datatype from data model
    Return in sorted order so that bbl order doesn't change when changing
    .bcf. This really messes up tests otherwise.
</pre> <h3>get_fields_of_type</h3>
<pre>    Retrieve fields of a certain biblatex type from data model
    Return in sorted order so that bbl order doesn't change when changing
    .bcf. This really messes up tests otherwise.
</pre> <h3>is_fields_of_type</h3>
<pre>  Returns boolean to say if the given fieldtype/datatype/format is a valid combination
</pre> <h3>get_fieldtype</h3>
<pre>    Returns the fieldtype of a field
</pre> <h3>get_datatype</h3>
<pre>    Returns the datatype of a field
</pre> <h3>get_fieldformat</h3>
<pre>    Returns the format of a field
</pre> <h3>get_dm_for_field</h3>
<pre>    Returns the fieldtype, datatype and format of a field
</pre> <h3>field_is_fieldtype</h3>
<pre>    Returns boolean depending on whether a field is a certain biblatex fieldtype
</pre> <h3>field_is_datatype</h3>
<pre>    Returns boolean depending on whether a field is a certain biblatex datatype
</pre> <h3>field_is_type</h3>
<pre>    Returns boolean depending on whether a field is a certain biblatex fieldtype
    and datatype
</pre> <h3>field_is_nullok</h3>
<pre>    Returns boolean depending on whether a field is ok to be null
</pre> <h3>field_is_skipout</h3>
<pre>    Returns boolean depending on whether a field is to be skipped on output
</pre> <h3>check_mandatory_constraints</h3>
<pre>    Checks constraints of type &quot;mandatory&quot; on entry and
    returns an array of warnings, if any
</pre> <h3>check_conditional_constraints</h3>
<pre>    Checks constraints of type &quot;conditional&quot; on entry and
    returns an array of warnings, if any
</pre> <h3>check_data_constraints</h3>
<pre>    Checks constraints of type &quot;data&quot; on entry and
    returns an array of warnings, if any
</pre> <h3>check_datatypes</h3>
<pre>    Checks datatypes of fields against fields. These are not explicit constraints
    in the datamodel but rather checks of the datatype of fields in the datamodel.
</pre> <h3>dump</h3>
<pre>    Dump Biber::DataModel object
</pre> <h3>generate_bltxml_schema</h3>
<pre>    Generate a RelaxNG XML schema from the datamodel for BibLaTeXML datasources
</pre> <h3>generate_bblxml_schema</h3>
<pre>    Generate a RelaxNG XML schema from the datamodel for bblXML output
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
