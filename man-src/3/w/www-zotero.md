---
title: "WWW::Zotero(3)"
name: "www-zotero"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-zotero/"
description: "WWW::Zotero – Perl interface to the Zotero API"
---

<p>WWW::Zotero – Perl interface to the Zotero API</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Zotero;
    my $client = WWW::Zotero-&gt;new;
    my $client = WWW::Zotero-&gt;new(key =&gt; 'API-KEY');
    my $data = $client-&gt;itemTypes();
    for my $item (@$data) {
        print "%s\n" , $item-&gt;itemType;
    }
    my $data   = $client-&gt;itemFields();
    my $data   = $client-&gt;itemTypeFields('book');
    my $data   = $client-&gt;itemTypeCreatorTypes('book');
    my $data   = $client-&gt;creatorFields();
    my $data   = $client-&gt;itemTemplate('book');
    my $key    = $client-&gt;keyPermissions();
    my $groups = $client-&gt;userGroups($userID);
    my $data   = $client-&gt;listItems(user =&gt; '475425', limit =&gt; 5);
    my $data   = $client-&gt;listItems(user =&gt; '475425', format =&gt; 'atom');
    my $generator = $client-&gt;listItems(user =&gt; '475425', generator =&gt; 1);
    while (my $item = $generator-&gt;()) {
        print "%s\n" , $item-&gt;{title};
    }
    my $data = $client-&gt;listItemsTop(user =&gt; '475425', limit =&gt; 5);
    my $data = $client-&gt;listItemsTrash(user =&gt; '475425');
    my $data = $client-&gt;getItem(user =&gt; '475425', itemKey =&gt; 'TTJFTW87');
    my $data = $client-&gt;getItemTags(user =&gt; '475425', itemKey =&gt; 'X42A7DEE');
    my $data = $client-&gt;listTags(user =&gt; '475425');
    my $data = $client-&gt;listTags(user =&gt; '475425', tag =&gt; 'Biography');
    my $data = $client-&gt;listCollections(user =&gt; '475425');
    my $data = $client-&gt;listCollectionsTop(user =&gt; '475425');
    my $data = $client-&gt;getCollection(user =&gt; '475425', collectionKey =&gt; 'A5G9W6AX');
    my $data = $client-&gt;listSubCollections(user =&gt; '475425', collectionKey =&gt; 'QM6T3KHX');
    my $data = $client-&gt;listCollectionItems(user =&gt; '475425', collectionKey =&gt; 'QM6T3KHX');
    my $data = $client-&gt;listCollectionItemsTop(user =&gt; '475425', collectionKey =&gt; 'QM6T3KHX');
    my $data = $client-&gt;listCollectionItemsTags(user =&gt; '475425', collectionKey =&gt; 'QM6T3KHX');
    my $data = $client-&gt;listSearches(user =&gt; '475425');</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>baseurl</dt> 
<dd>The base URL for all API requests. Default 'https://api.zotero.org'.</dd> 
<dt>version</dt> 
<dd>The API version. Default '3'.</dd> 
<dt>key</dt> 
<dd>The API key which can be requested via https://api.zotero.org.</dd> 
<dt>modified_since</dt> 
<dd>Include a UNIX time to be used in a If-Modified-Since header to allow for caching of results by your application.</dd>
</dl> <h2>METHODS</h2> <h3>username2userID</h3>
<p>Find the userID based on a username</p> <h3><b>itemTypes()</b></h3>
<p>Get all item types. Returns a Perl array.</p> <h3><b>itemTypes()</b></h3>
<p>Get all item fields. Returns a Perl array.</p> <h3>itemTypes($type)</h3>
<p>Get all valid fields for an item type. Returns a Perl array.</p> <h3>itemTypeCreatorTypes($type)</h3>
<p>Get valid creator types for an item type. Returns a Perl array.</p> <h3><b>creatorFields()</b></h3>
<p>Get localized creator fields. Returns a Perl array.</p> <h3>itemTemplate($type)</h3>
<p>Get a template for a new item. Returns a Perl hash.</p> <h3>keyPermissions($key)</h3>
<p>Return the userID and premissions for the given API key.</p> <h3>userGroups($userID)</h3>
<p>Return an array of the set of groups the current API key as access to.</p> <h3>listItems(user =&gt; $userID, %options)</h3> <h3>listItems(group =&gt; $groupID, %options)</h3>
<p>List all items for a user or ar group. Optionally provide a list of options:</p>

<pre>    sort      - dateAdded, dateModified, title, creator, type, date, publisher,
           publicationTitle, journalAbbreviation, language, accessDate,
           libraryCatalog, callNumber, rights, addedBy, numItems (default dateModified)
    direction - asc, desc
    limit     - integer 1-100* (default 25)
    start     - integer
    format    - perl, atom, bib, json, keys, versions , bibtex , bookmarks,
                coins, csljson, mods, refer, rdf_bibliontology , rdf_dc ,
                rdf_zotero, ris , tei , wikipedia (default perl)
    when format =&gt; 'json'
        include   - bib, data
    when format =&gt; 'atom'
        content   - bib, html, json
    when format =&gt; 'bib' or content =&gt; 'bib'
        style     - chicago-note-bibliography, apa, ...  (see: https://www.zotero.org/styles/)
    itemKey    - A comma-separated list of item keys. Valid only for item requests. Up to
                 50 items can be specified in a single request.
    itemType   - Item type search
    q          - quick search
    qmode      - titleCreatorYear, everything
    since      - integer
    tag        - Tag search
</pre>
<p>See: https://www.zotero.org/support/dev/web_api/v3/basics#user_and_group_library_urls for the search syntax.</p>
<p>Returns a Perl HASH containing the total number of hits plus the results:</p>

<pre>    {
        total =&gt; '132',
        results =&gt; &lt;data&gt;
    }
</pre> <h3>listItems(user =&gt; $userID | group =&gt; $groupID, generator =&gt; 1 , %options)</h3>
<p>Same as listItems but this return a generator for every record found. Use this method to sequentially read the complete resultset. E.g.</p>

<pre>    my $generator = $self-&gt;listItems(user =&gt; '231231', generator);
    while (my $record = $generator-&gt;()) {
        printf &quot;%s\n&quot; , $record-&gt;{title};
    }
</pre>
<p>The format is implicit 'perl' in this case.</p> <h3>listItemsTop(user =&gt; $userID | group =&gt; $groupID, %options)</h3>
<p>The set of all top-level items in the library, excluding trashed items.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p> <h3>listItemsTrash(user =&gt; $userID | group =&gt; $groupID, %options)</h3>
<p>The set of items in the trash.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p> <h3>getItem(itemKey =&gt; ... , user =&gt; $userID | group =&gt; $groupID, %options)</h3>
<p>A specific item in the library.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the item if found.</p> <h3>getItemChildren(itemKey =&gt; ... , user =&gt; $userID | group =&gt; $groupID, %options)</h3>
<p>The set of all child items under a specific item.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the children if found.</p> <h3>getItemTags(itemKey =&gt; ... , user =&gt; $userID | group =&gt; $groupID, %options)</h3>
<p>The set of all tags associated with a specific item.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the tags if found.</p> <h3>listTags(user =&gt; $userID | group =&gt; $groupID, [tag =&gt; $name] , %options)</h3>
<p>The set of tags (i.e., of all types) matching a specific name.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the list of tags.</p> <h3>listCollections(user =&gt; $userID | group =&gt; $groupID , %options)</h3>
<p>The set of all collections in the library.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the list of collections.</p> <h3>listCollectionsTop(user =&gt; $userID | group =&gt; $groupID , %options)</h3>
<p>The set of all top-level collections in the library.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the list of collections.</p> <h3>getCollection(collectionKey =&gt; ... , user =&gt; $userID | group =&gt; $groupID, %options)</h3>
<p>A specific item in the library.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the collection if found.</p> <h3>listSubCollections(collectionKey =&gt; ...., user =&gt; $userID | group =&gt; $groupID , %options)</h3>
<p>The set of subcollections within a specific collection in the library.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the list of (sub)collections.</p> <h3>listCollectionItems(collectionKey =&gt; ...., user =&gt; $userID | group =&gt; $groupID , %options)</h3>
<p>The set of all items within a specific collection in the library.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the list of items.</p> <h3>listCollectionItemsTop(collectionKey =&gt; ...., user =&gt; $userID | group =&gt; $groupID , %options)</h3>
<p>The set of top-level items within a specific collection in the library.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the list of items.</p> <h3>listCollectionItemsTags(collectionKey =&gt; ...., user =&gt; $userID | group =&gt; $groupID , %options)</h3>
<p>The set of tags within a specific collection in the library.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the list of items.</p> <h3>listSearches(user =&gt; $userID | group =&gt; $groupID , %options)</h3>
<p>The set of all saved searches in the library.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the list of saved searches.</p> <h3>getSearch(searchKey =&gt; ... , user =&gt; $userID | group =&gt; $groupID, %options)</h3>
<p>A specific saved search in the library.</p>
<p>See 'listItems(...)' functions above for all the execution options.</p>
<p>Returns the saved search if found.</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Francois Rappaz</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2015 Patrick Hochstenbach</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
