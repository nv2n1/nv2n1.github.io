---
title: "Biber::DataList(3)"
name: "biber-datalist"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-datalist/"
description: "Biber::DataList – Biber::DataList objects"
---

<p>Biber::DataList – Biber::DataList objects</p> <h3>new</h3>
<pre>    Initialize a Biber::DataList object
</pre> <h3>set_section</h3>
<pre>    Sets the section of a data list
</pre> <h3>get_section</h3>
<pre>    Gets the section of a data list
</pre> <h3>reset_state</h3>
<pre>    Resets all state data. Used mainly in tests which call Biber::prepare()
    multiple times without re-creating datalists
</pre> <h3>incr_seenpa</h3>
<pre>    Increment the count of occurrences of a primary author base name
    if it has a different non-base part. How many variants of the basename
    are there in the dlist?
</pre> <h3>get_seenpa</h3>
<pre>    Get the count of unique (i.e. with different hash) occurrences of a primary
    author base name
</pre> <h3>reset_entryfields</h3>
<pre>    Resets all entryfield data in a list
</pre> <h3>get_entryfield</h3>
<pre>    Retrieves per-list datafield information for an entry
</pre> <h3>set_entryfield</h3>
<pre>    Records per-list datafield information for an entry
</pre> <h3>add_uniquenamecount</h3>
<pre>    Add a name to the list of name contexts which have the name in it
    (only called for visible names)
</pre> <h3>add_uniquenamecount_all</h3>
<pre>    Add a name to the list of name contexts which have the name in it
    (called for all names)
</pre> <h3>get_uniquelistcount</h3>
<pre>    Get the number of uniquelist entries for a (possibly partial) list
</pre> <h3>add_uniquelistcount</h3>
<pre>    Increment the count for a list part to the data for a name
</pre> <h3>add_uniquelistcount_final</h3>
<pre>    Increment the count for a complete list to the data for a name
</pre> <h3>add_uniquelistcount_minyear</h3>
<pre>    Increment the count for a list and year for a name
    Used to track uniquelist = minyear
</pre> <h3>get_uniquelistcount_minyear</h3>
<pre>    Get the count for a list and year for a name
    Used to track uniquelist = minyear
</pre> <h3>get_uniquelistcount_final</h3>
<pre>    Get the number of uniquelist entries for a full list
</pre> <h3>reset_uniquelistcount</h3>
<pre>    Reset the count for list parts and complete lists
</pre> <h3>reset_uniquenamecount</h3>
<pre>    Reset the list of names which have the name part in it
</pre> <h3>get_basenamestring</h3>
<pre>  Get a basenamestring for a particular name
</pre> <h3>get_namestring</h3>
<pre>  Get a namestring for a particular name
</pre> <h3>get_namestrings</h3>
<pre>  Get namestrings for a particular name
</pre> <h3>set_namedis</h3>
<pre>  Set name disambiguation metadata
</pre> <h3>is_unbasepart</h3>
<pre>  Return boolean to say if a namepart is a base part according to
  template which created the information
</pre> <h3>get_namehash</h3>
<pre>  Get hash for a name
</pre> <h3>set_namehash</h3>
<pre>  Set hash for a name
</pre> <h3>get_unmininfo</h3>
<pre>  Get uniquename minimalness info for a name
</pre> <h3>set_unmininfo</h3>
<pre>  Set uniquename minimalness info for a name
</pre> <h3>get_namedisschema</h3>
<pre>  Get a name disambiguation schema for a name
</pre> <h3>get_unsummary</h3>
<pre>  Get legacy uniquename summary for a name
</pre> <h3>get_unpart</h3>
<pre>  Get uniquename summary part for a name
</pre> <h3>get_unparts</h3>
<pre>  Get uniquename parts for a name
</pre> <h3>set_unparts</h3>
<pre>  Set uniquename parts for a name
</pre> <h3>_get_uniquename</h3>
<pre>    Get the list of name contexts which contain a name
    Mainly for use in tests
</pre> <h3>get_uniquename</h3>
<pre>  Get uniquename for a name
</pre> <h3>set_uniquename</h3>
<pre>  Set uniquename for a name
</pre> <h3>reset_uniquename</h3>
<pre>  Reset uniquename for a name
</pre> <h3>get_uniquename_all</h3>
<pre>  Get uniquename for a name, regardless of visibility
</pre> <h3>set_uniquename_all</h3>
<pre>  Set uniquename for a name, regardless of visibility
</pre> <h3>count_uniquelist</h3>
<pre>    Count the names in a string used to determine uniquelist.
</pre> <h3>get_uniquelist</h3>
<pre>  Gets a uniquelist setting for a namelist
</pre> <h3>set_uniquelist</h3>
<pre>  Sets a uniquelist setting for a namelist
</pre> <h3>get_visible_cite</h3>
<pre>  Gets citation name list visibility
</pre> <h3>set_visible_cite</h3>
<pre>  Gets citation name list visibility
</pre> <h3>get_visible_bib</h3>
<pre>  Gets bib name list visibility
</pre> <h3>set_visible_bib</h3>
<pre>  Gets bib name list visibility
</pre> <h3>get_visible_sort</h3>
<pre>  Gets sort name list visibility
</pre> <h3>set_visible_sort</h3>
<pre>  Gets sort name list visibility
</pre> <h3>get_visible_alpha</h3>
<pre>  Gets alpha name list visibility
</pre> <h3>set_visible_alpha</h3>
<pre>  Gets alpha name list visibility
</pre> <h3>get_numofuniquenames</h3>
<pre>    Get the number of uniquenames entries for a visible name
</pre> <h3>get_numofuniquenames_all</h3>
<pre>    Get the number of uniquenames entries for a name
</pre> <h3>get_unul_done</h3>
<pre>    Return a boolean saying whether uniquenename+uniquelist processing is finished
</pre> <h3>set_unul_changed</h3>
<pre>    Set a boolean saying whether uniquename+uniquelist has changed
</pre> <h3>reset_seen_extra</h3>
<pre>    Reset the counters for extra*
</pre> <h3>incr_seen_extradate</h3>
<pre>    Increment and return the counter for extradate
</pre> <h3>incr_seen_extraname</h3>
<pre>    Increment and return the counter for extraname
</pre> <h3>incr_seen_labelname</h3>
<pre>    Increment and return a counter used to track extraname
</pre> <h3>incr_seen_extratitle</h3>
<pre>    Increment and return the counter for extratitle
</pre> <h3>incr_seen_extratitleyear</h3>
<pre>    Increment and return the counter for extratitleyear
</pre> <h3>incr_seen_extraalpha</h3>
<pre>    Increment and return the counter for extraalpha
</pre> <h3>get_seen_nametitledateparts</h3>
<pre>    Get the count of an labelname/dateparts combination for tracking
    extradate. It uses labelyear plus name as we need to disambiguate
    entries with different labelyear (like differentiating 1984--1986 from
    just 1984)
</pre> <h3>incr_seen_nametitledateparts</h3>
<pre>    Increment the count of an labelname/labeltitle+dateparts combination for extradate
    We pass in the name/title and date strings separately as we have to
    be careful and only increment this counter beyond 1 if there is
    a name/title component. Otherwise, extradate gets defined for all
    entries with no name/title but the same year etc.
</pre> <h3>get_seen_labelname</h3>
<pre>    Get the count of a labelname hash for tracking extraname
</pre> <h3>get_seen_nametitle</h3>
<pre>    Get the count of an labelname/labeltitle combination for tracking
    extratitle.
</pre> <h3>incr_seen_nametitle</h3>
<pre>    Increment the count of an labelname/labeltitle combination for extratitle
    We pass in the name and year strings separately as we have to
    be careful and only increment this counter beyond 1 if there is
    a title component. Otherwise, extratitle gets defined for all
    entries with no title.
</pre> <h3>get_seen_titleyear</h3>
<pre>    Get the count of an labeltitle/labelyear combination for tracking
    extratitleyear
</pre> <h3>incr_seen_titleyear</h3>
<pre>    Increment the count of an labeltitle/labelyear combination for extratitleyear
    We pass in the title and year strings separately as we have to
    be careful and only increment this counter beyond 1 if there is
    a title component. Otherwise, extratitleyear gets defined for all
    entries with no title.
</pre> <h3>reset_workuniqueness</h3>
<pre>  Reset various work uniqueness counters
</pre> <h3>get_seenname</h3>
<pre>    Get the count of occurrences of a labelname or labeltitle
</pre> <h3>incr_seenname</h3>
<pre>    Increment the count of occurrences of a labelname or labeltitle
</pre> <h3>get_seentitle</h3>
<pre>    Get the count of occurrences of a labeltitle
</pre> <h3>incr_seentitle</h3>
<pre>    Increment the count of occurrences of a labeltitle
</pre> <h3>get_seenbaretitle</h3>
<pre>    Get the count of occurrences of a labeltitle when there is
    no labelname
</pre> <h3>incr_seenbaretitle</h3>
<pre>    Increment the count of occurrences of a labeltitle
    when there is no labelname
</pre> <h3>get_seenwork</h3>
<pre>    Get the count of occurrences of a labelname and labeltitle
</pre> <h3>incr_seenwork</h3>
<pre>    Increment the count of occurrences of a labelname and labeltitle
</pre> <h3>incr_la_disambiguation</h3>
<pre>    Increment a counter to say we have seen this labelalpha
</pre> <h3>get_la_disambiguation</h3>
<pre>    Get the disambiguation counter for this labelalpha.
    Return a 0 for undefs to avoid spurious errors.
</pre> <h3>set_sortingtemplatename</h3>
<pre>    Sets the sortingtemplate name of a data list
</pre> <h3>get_attrs</h3>
<pre>    Gets the attributes of a data list
</pre> <h3>get_sortingtemplatename</h3>
<pre>    Gets the sortingtemplatename of a data list
</pre> <h3>set_sortingnamekeytemplatename</h3>
<pre>    Sets the sortingnamekeytemplate name of a data list
</pre> <h3>get_sortingnamekeytemplatename</h3>
<pre>    Gets the sortingnamekeytemplatename of a data list
</pre> <h3>set_uniquenametemplatename</h3>
<pre>    Sets the uniquenametemplate name of a data list
</pre> <h3>get_uniquenametemplatename</h3>
<pre>    Gets the uniquenametemplate name of a data list
</pre> <h3>set_labelalphanametemplatename</h3>
<pre>    Sets the labelalphanametemplate name of a data list
</pre> <h3>get_labelalphanametemplatename</h3>
<pre>    Gets the labelalphanametemplate name of a data list
</pre> <h3>set_namehashtemplatename</h3>
<pre>    Sets the namehashtemplate name of a data list
</pre> <h3>get_namehashtemplatename</h3>
<pre>    Gets the namehashtemplate name of a data list
</pre> <h3>set_sortinit_collator</h3>
<pre>    Sets the sortinit collator for this list
</pre> <h3>get_sortinit_collator</h3>
<pre>    Gets the sortinit collator for this list
</pre> <h3>get_labelprefix</h3>
<pre>    Gets the labelprefix setting of a data list
</pre> <h3>set_labelprefix</h3>
<pre>    Sets the labelprefix setting of a data list
</pre> <h3>set_name</h3>
<pre>    Sets the name of a data list
</pre> <h3>get_name</h3>
<pre>    Gets the name of a data list
</pre> <h3>set_type</h3>
<pre>    Sets the type of a data list
</pre> <h3>get_type</h3>
<pre>    Gets the type of a section list
</pre> <h3>set_keys</h3>
<pre>    Sets the keys for the list
</pre> <h3>get_keys</h3>
<pre>    Gets the keys for the list
</pre> <h3>count_keys</h3>
<pre>    Count the keys for the list
</pre> <h3>get_namelistdata</h3>
<pre>  Gets  name list data
</pre> <h3>set_namelistdata</h3>
<pre>  Saves name list data
</pre> <h3>get_labelalphadata</h3>
<pre>  Gets  labelalpha field data
</pre> <h3>set_labelalphadata</h3>
<pre>  Saves labelalpha data
</pre> <h3>get_labelalphadata_for_key</h3>
<pre>  Gets  labelalpha field data for a key
</pre> <h3>set_labelalphadata_for_key</h3>
<pre>  Saves labelalpha field data for a key
</pre> <h3>set_extradatedata_for_key</h3>
<pre>  Saves extradate field data for a key
</pre> <h3>set_extranamedata_for_key</h3>
<pre>  Saves extraname field data for a key
</pre> <h3>get_extranamedata_for_key</h3>
<pre>    Gets the extraname field data for a key
</pre> <h3>set_extradatedata</h3>
<pre>    Saves extradate field data for all keys
</pre> <h3>get_extradatedata_for_key</h3>
<pre>    Gets the extradate field data for a key
</pre> <h3>set_extratitledata_for_key</h3>
<pre>  Saves extratitle field data for a key
</pre> <h3>set_extratitledata</h3>
<pre>    Saves extratitle field data for all keys
</pre> <h3>get_extratitledata</h3>
<pre>    Gets the extratitle field data for a key
</pre> <h3>set_extratitleyeardata_for_key</h3>
<pre>  Saves extratitleyear field data for a key
</pre> <h3>set_extratitleyeardata</h3>
<pre>    Saves extratitleyear field data for all keys
</pre> <h3>get_extratitleyeardata</h3>
<pre>    Gets the extratitleyear field data for a key
</pre> <h3>set_extraalphadata_for_key</h3>
<pre>    Saves extraalpha field data for a key
</pre> <h3>set_extraalphadata</h3>
<pre>    Saves extraalpha field data for all keys
</pre> <h3>get_extraalphadata</h3>
<pre>    Gets the extraalpha field data for a key
</pre> <h3>get_sortdataschema</h3>
<pre>    Gets the sortdata schema for a sortlist
</pre> <h3>set_sortdataschema</h3>
<pre>    Saves the sortdata schema for a sortlist
</pre> <h3>set_sortdata</h3>
<pre>    Saves sorting data in a list for a key
</pre> <h3>get_sortdata_for_key</h3>
<pre>    Gets the sorting data in a list for a key
</pre> <h3>set_sortinitdata_for_key</h3>
<pre> Saves sortinit data for a specific key
</pre> <h3>set_sortinitdata</h3>
<pre> Saves sortinit data for all keys
</pre> <h3>get_sortinit_for_key</h3>
<pre>    Gets the sortinit in a list for a key
</pre> <h3>set_sortingtemplate</h3>
<pre>    Sets the sortingtemplate of a list
</pre> <h3>get_sortingtemplate</h3>
<pre>    Gets the sortingtemplate of a list
</pre> <h3>add_filter</h3>
<pre>    Adds a filter to a list object
</pre> <h3>get_filters</h3>
<pre>    Gets all filters for a list object
</pre> <h3>instantiate_entry</h3>
<pre>  Do any dynamic information replacement for information
  which varies in an entry between lists. This is information which
  needs to be output to the .bbl for an entry but which is a property
  of the reference context and not the entry per se so it cannot be stored
  statically in the entry and must be retrieved from the specific datalist
  when outputting the entry.
</pre> <h3>namelist_differs_index</h3>
<pre>    Returns the index where the name list begins to differ from any other list
    Assuming these lists
    [a, b]
    [a, b, d, e, f, g, h, i, j]
    [a, b, d, e, f]
    [a, b, e, z, z, y]
    namelist_differs_index([a, b, c, d, e]) -&gt; 2
    namelist_differs_index([a]) -&gt; 1
</pre> <h3>namelist_differs_nth</h3>
<pre>    Returns true if some other name list differs at passed nth place
    and is at least as long
    namelist_differs_nth([a, b, c, d, e], 3) = 1
    if there is another name list like any of these:
    [a, b, d, e, f]
    [a, b, e, z, z, y]
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
