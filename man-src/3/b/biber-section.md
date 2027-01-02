---
title: "Biber::Section(3)"
name: "biber-section"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-section/"
description: "Biber::Section – Biber::Section objects"
---

<p>Biber::Section – Biber::Section objects</p> <h3>new</h3>
<pre>    Initialize a Biber::Section object
</pre> <h2>citecount</h2> <h3>set_citecount</h3>
<pre>    Set the citecount of a key. This comes from biblatex via the
    citecounter option and reflects the actual number of citations using
    this key, taking into account things like \citeauthor etc. which are not
    real citations.
</pre> <h3>get_keycount</h3>
<pre>    Get the citecount of a key. This comes from biblatex via the
    citecounter option and reflects the actual number of citations using
    this key, taking into account things like \citeauthor etc. which are not
    real citations. A zero or undef value needs to be less than 0 which does
    not fail if() checks - required for the delicate sorting dispatch logic
</pre> <h2>seenkey</h2> <h3>get_seenkey</h3>
<pre>    Get the count of a key
</pre> <h3>incr_seenkey</h3>
<pre>    Increment the seen count of a key
</pre> <h3>set_seenkey</h3>
<pre>    Set the seen count of a key
</pre> <h3>reset_caches</h3>
<pre>    Reset section caches which need it
</pre> <h3>set_np_length</h3>
<pre>  Check and record max namepart length. Needed to construct sort keys for names
</pre> <h3>get_np_length</h3>
<pre>  Return max namepart length. Needed to construct sort keys for names
</pre> <h3>set_set_pc</h3>
<pre>  Record a parent-&gt;child set relationship
</pre> <h3>set_set_cp</h3>
<pre>  Record a child-&gt;parent set relationship
</pre> <h3>get_set_pc</h3>
<pre>  Return a boolean saying if there is a parent-&gt;child set relationship
</pre> <h3>get_set_cp</h3>
<pre>  Return a boolean saying if there is a child-&gt;parent set relationship
</pre> <h3>get_set_children</h3>
<pre>  Return a list of children for a parent set
</pre> <h3>get_set_parents</h3>
<pre>  Return a list of parents for a child of a set
</pre> <h3>set_keytods</h3>
<pre>  Save information about citekey-&gt;datasource name mapping. Used for error reporting.
</pre> <h3>get_keytods</h3>
<pre>  Get information about citekey-&gt;datasource name mapping. Used for error reporting.
</pre> <h3>has_badcasekey</h3>
<pre>    Returns a value to say if we've seen a key differing only in case before
    &lt;previouskey&gt;  - we've seen a differently cased variant of this key so we can warn about this
    undef  - Not seen this key at all in any case variant before
</pre> <h3>is_specificcitekey</h3>
<pre>    Check if a key is specifically cited by \cite{key} or \nocite{key}
</pre> <h3>add_related</h3>
<pre>    Record that a key is used as a related entry
</pre> <h3>is_related</h3>
<pre>    Check if a key is used as a related entry key
</pre> <h3>keytorelclone</h3>
<pre>    Record a key&lt;-&gt;clone key mapping.
</pre> <h3>get_keytorelclone</h3>
<pre>    Fetch a related entry clone key, given a cite key
</pre> <h3>get_relclonetokey</h3>
<pre>    Fetch a related entry key, given a clone key
</pre> <h3>has_keytorelclone</h3>
<pre>    Return boolean saying if a cite key has a related entry clone in the current section
</pre> <h3>has_relclonetokey</h3>
<pre>    Return boolean saying if a related clone key has a citekey in the current section
</pre> <h3>add_cite</h3>
<pre>    Adds a key to the list of those that came via \cite
</pre> <h3>is_cite</h3>
<pre>    Returns a boolean to say if a key came via \cite
</pre> <h3>add_nocite</h3>
<pre>    Adds a key to the list of those that came via \nocite
</pre> <h3>is_nocite</h3>
<pre>    Returns a boolean to say if a key came via \nocite
</pre> <h3>add_everykey</h3>
<pre>    Adds a datasource key to the section list of all datasource keys
</pre> <h3>del_everykeys</h3>
<pre>  Delete everykey cache. For use in tests.
</pre> <h3>has_everykey</h3>
<pre>    Returns a boolean to say if we've seen a key in any datasource for this section.
    This used to be an array ref which was checked using first() and it
    was twenty times slower.
</pre> <h3>set_allkeys_nocite</h3>
<pre>    Sets flag to say citekey '*' occurred through \nocite
    We allow setting it to false too because it's useful in tests
</pre> <h3>set_allkeys</h3>
<pre>    Sets flag to say citekey '*' occurred in citekeys
    We allow setting it to false too because it's useful in tests
</pre> <h3>is_allkeys_nocite</h3>
<pre>    Checks flag which says citekey '*' occurred in via \nocite
</pre> <h3>is_allkeys</h3>
<pre>    Checks flag which says citekey '*' occurred in citekeys
</pre> <h3>bibentry</h3>
<pre>    Returns a Biber::Entry object for the given citation key
    Understands citekey aliases
</pre> <h3>bibentries</h3>
<pre>    Return Biber::Entries object for this section
</pre> <h3>del_bibentries</h3>
<pre>    Delete all Biber::Entry objects from the Biber::Section object
</pre> <h3>set_citekeys</h3>
<pre>    Sets the citekeys in a Biber::Section object
</pre> <h3>set_orig_order_citekeys</h3>
<pre>    Sets the original order of citekeys in a Biber::Section object
</pre> <h3>get_citekeys</h3>
<pre>    Gets the citekeys of a Biber::Section object
    Returns a normal array
</pre> <h3>get_static_citekeys</h3>
<pre>    Gets the citekeys of a Biber::Section object
    excluding dynamic set entry keys
    Returns a normal array
</pre> <h3>has_cited_citekey</h3>
<pre>    Returns true when $key was one of the actually cited keys in the section
</pre> <h3>add_undef_citekey</h3>
<pre>    Adds a citekey to the Biber::Section object as an undefined
    key. This allows us to output this information to the .bbl and
    so biblatex can do better reporting to external utils like latexmk
</pre> <h3>get_undef_citekeys</h3>
<pre>    Gets the list of undefined citekeys of a Biber::Section object
    Returns a normal array
</pre> <h3>get_orig_order_citekeys</h3>
<pre>    Gets the citekeys of a Biber::Section object in their original order
    This is just to ensure we have a method that will return this, just in
    case we mess about with the order at some point. This is needed by
    citeorder sorting.
</pre> <h3>has_citekey</h3>
<pre>    Returns true when $key is in the Biber::Section object
    Understands key alaises
</pre> <h3>del_citekey</h3>
<pre>    Deletes a citekey from a Biber::Section object
</pre> <h3>del_citekeys</h3>
<pre>    Deletes all citekeys from a Biber::Section object
</pre> <h3>add_citekeys</h3>
<pre>    Adds citekeys to the Biber::Section object
</pre> <h3>set_citekey_alias</h3>
<pre>    Set citekey alias information
</pre> <h3>get_citekey_alias</h3>
<pre>    Get citekey alias information
</pre> <h3>del_citekey_alias</h3>
<pre>    Delete citekey alias
</pre> <h3>get_citekey_aliases</h3>
<pre>    Get a list of all citekey aliases for the section
</pre> <h3>set_labelcache_v</h3>
<pre>    Sets the variable label disambiguation cache for a field
</pre> <h3>get_labelcache_v</h3>
<pre>    Gets the variable label disambiguation cache for a field
</pre> <h3>set_labelcache_l</h3>
<pre>    Sets the list label disambiguation cache for a field
</pre> <h3>get_labelcache_l</h3>
<pre>    Gets the list label disambiguation cache for a field
</pre> <h3>is_dynamic_set</h3>
<pre>    Test if a key is a dynamic set
</pre> <h3>set_dynamic_set</h3>
<pre>    Record a mapping of dynamic key to member keys
</pre> <h3>get_dynamic_set</h3>
<pre>    Retrieve member keys for a dynamic set key
    Check that reference returning anything to stop spurious warnings
    about empty dereference in return.
</pre> <h3>dynamic_set_keys</h3>
<pre>    Retrieve all dynamic set keys
</pre> <h3>has_dynamic_sets</h3>
<pre>    Returns true of false depending on whether the section has any dynamic set keys
</pre> <h3>add_datasource</h3>
<pre>    Adds a data source to a section
</pre> <h3>set_datasources</h3>
<pre>    Sets the data sources for a section
</pre> <h3>get_datasources</h3>
<pre>    Gets an array of data sources for this section
</pre> <h3>number</h3>
<pre>    Gets the section number of a Biber::Section object
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
