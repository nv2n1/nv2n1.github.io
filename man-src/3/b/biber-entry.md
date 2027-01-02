---
title: "Biber::Entry(3)"
name: "biber-entry"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-entry/"
description: "Biber::Entry – Biber::Entry objects"
---

<p>Biber::Entry – Biber::Entry objects</p> <h3>new</h3>
<pre>    Initialize a Biber::Entry object
    There are three types of field possible in an entry:
    * data    - These are fields which derive directly from or are themselves fields in the
                data source. Things like YEAR, MONTH, DAY etc. are such fields which are
                derived from, for example, the DATE field. They are part of the original
                data implicitly, derived from a field.
    * derived - These are fields, often meta-information like labelname, labelalpha etc.
                which are more removed from the data fields.
    The reason for this division is largely the entry cloning required for the related entry and
    inheritance features. When we clone an entry or copy some fields from one entry to another
    we generally don't want the &quot;derived&quot; category as such derived meta-fields will often need
    to be re-created or ignored so we need to know which are the actual &quot;data&quot; fields to
    copy/clone.
</pre> <h3>relclone</h3>
<pre>    Recursively create related entry clones starting with an entry
</pre> <h3>clone</h3>
<pre>    Clone a Biber::Entry object and return a copy
    Accepts optionally a key for the copy
</pre> <h3>notnull</h3>
<pre>    Test for an empty object
</pre> <h3>add_xdata_ref</h3>
<pre>  Add an XDATA reference to the entry
  Reference can be simply to an entire XDATA entry or a particular field+position in field
  Record reference and target positions so that the XDATA marker can be removed as otherwise
  it would break further parsing
</pre> <h3>get_xdata_refs</h3>
<pre>  Get the XDATA references
</pre> <h3>get_xdata_ref</h3>
<pre>  Get a specific XDATA reference
</pre> <h3>is_xdata_resolved</h3>
<pre>  Checks if an XDATA reference was resolved. Returns false also for
  &quot;no such reference&quot;.
</pre> <h3>set_labelname_info</h3>
<pre>  Record the labelname information. This is special
  meta-information so we have a separate method for this
  Takes a hash ref with the information.
</pre> <h3>get_labelname_info</h3>
<pre>  Retrieve the labelname information. This is special
  meta-information so we have a separate method for this
  Returns a hash ref with the information.
</pre> <h3>set_labelnamefh_info</h3>
<pre>  Record the fullhash labelname information. This is special
  meta-information so we have a separate method for this
  Takes a hash ref with the information.
</pre> <h3>get_labelnamefh_info</h3>
<pre>  Retrieve the fullhash labelname information. This is special
  meta-information so we have a separate method for this
  Returns a hash ref with the information.
</pre> <h3>set_labeltitle_info</h3>
<pre>  Record the labeltitle information. This is special
  meta-information so we have a separate method for this
  Takes a hash ref with the information.
</pre> <h3>get_labeltitle_info</h3>
<pre>  Retrieve the labeltitle information. This is special
  meta-information so we have a separate method for this
  Returns a hash ref with the information.
</pre> <h3>set_labeldate_info</h3>
<pre>  Record the labeldate information. This is special
  meta-information so we have a separate method for this
  Takes a hash ref with the information.
</pre> <h3>get_labeldate_info</h3>
<pre>  Retrieve the labeldate information. This is special
  meta-information so we have a separate method for this
  Returns a hash ref with the information.
</pre> <h3>set_field</h3>
<pre>  Set a derived field for a Biber::Entry object, that is, a field
  which was not an actual bibliography field
</pre> <h3>get_field</h3>
<pre>    Get a field for a Biber::Entry object
    Uses // as fields can be null (end dates etc).
</pre> <h3>set_datafield</h3>
<pre>    Set a field which is in the .bib data file
</pre> <h3>get_datafield</h3>
<pre>    Get a field that was in the original data file
</pre> <h3>del_field</h3>
<pre>    Delete a field in a Biber::Entry object
</pre> <h3>del_datafield</h3>
<pre>    Delete an original data source data field in a Biber::Entry object
</pre> <h3>field_exists</h3>
<pre>    Check whether a field exists (even if null)
</pre> <h3>date_fields_exist</h3>
<pre>    Check whether any parts of a date field exist when passed a datepart field name
</pre> <h3>delete_date_fields</h3>
<pre>    Delete all parts of a date field when passed any datepart field name
</pre> <h3>datafields</h3>
<pre>    Returns a sorted array of the fields which came from the data source
</pre> <h3>count_datafields</h3>
<pre>    Returns the number of datafields
</pre> <h3>derivedfields</h3>
<pre>    Returns a sorted array of the fields which were added during processing
</pre> <h3>fields</h3>
<pre>    Returns a sorted array of all field names, including ones
    added during processing which are not necessarily fields
    which came from the data file
</pre> <h3>count_fields</h3>
<pre>    Returns the number of fields
</pre> <h3>has_keyword</h3>
<pre>    Check if a Biber::Entry object has a particular keyword in
    in the KEYWORDS field.
</pre> <h3>add_warning</h3>
<pre>    Append a warning to a Biber::Entry object
</pre> <h3>set_inherit_from</h3>
<pre>    Inherit fields from first child entry
    $entry-&gt;set_inherit_from($firstchild);
    Takes a second Biber::Entry object as argument
    The purpose here is to inherit fields so that sorting/labelling defaults
    can be generated for set parents from the first child set member data, unless
    the set parent itself already has some fields set that will do this. Set
    parents only have certain fields output in the .bbl and those that output but
    are not used in sorting/labelling data generation should not be inherited.
</pre> <h3>resolve_xdata</h3>
<pre>    Recursively resolve XDATA in an entry. Sets a flag in the XDATA metadata to
    say if the reference was successfully resolved.
    $entry-&gt;resolve_xdata($xdata);
</pre> <h3>inherit_from</h3>
<pre>    Inherit fields from parent entry (as indicated by the crossref field)
    $entry-&gt;inherit_from($parententry);
    Takes a second Biber::Entry object as argument
    Uses the crossref inheritance specifications from the .bcf
</pre> <h3>dump</h3>
<pre>    Dump Biber::Entry object
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
