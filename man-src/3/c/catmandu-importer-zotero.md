---
title: "Catmandu::Importer::Zotero(3)"
name: "catmandu-importer-zotero"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-zotero/"
description: "Catmandu::Importer::Zotero – Import records from Zotero web"
---

<p>Catmandu::Importer::Zotero – Import records from Zotero web</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # From the command line
    $ catmandu convert Zotero --userID &lt;userID&gt; to JSON
    $ catmandu convert Zotero --groupID &lt;groupID&gt; to JSON
  
    # From Perl
    use Catmandu;
    my $importer = Catmandu-&gt;importer('Zotero', userID =&gt; '...');
    $importer-&gt;each(sub {
       my $item = shift;
       print "%s %s\n", $item-&gt;{_id} , $item-&gt;{title}-&gt;[0];
   });</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>userID</dt> 
<dd>User identifier (given at &lt;https://www.zotero.org/settings/keys&gt;). Required unless &quot;groupID&quot; is set.</dd> 
<dt>groupID</dt> 
<dd>Group identifier (numeric part of the RSS library feed of a group)</dd> 
<dt>collectionID</dt> 
<dd>Collection key (alphanumeric identifier)</dd> 
<dt>apiKey</dt> 
<dd>Zotero API key for authenticated access</dd> 
<dt>sort</dt> 
<dd>&quot;dateAdded&quot;, &quot;dateModified&quot; (default), &quot;title&quot;, &quot;creator&quot;, &quot;type&quot;, &quot;date&quot;, &quot;publisher&quot;, &quot;publicationTitle&quot;, &quot;journalAbbreviation&quot;, &quot;language&quot;, &quot;accessDate&quot;, &quot;libraryCatalog&quot;, &quot;callNumber&quot;, &quot;rights&quot;, &quot;addedBy&quot;, or &quot;numItems&quot;</dd> 
<dt>direction</dt> 
<dd>&quot;asc&quot; or &quot;desc&quot;</dd> 
<dt>itemKey</dt> 
<dd>A comma-separated list of item keys. Valid only for item requests. Up to 50 items can be specified in a single request.</dd> 
<dt>itemType</dt> 
<dd>Item type search. See &lt;https://www.zotero.org/support/dev/web_api/v3/basics#search_syntax&gt; for boolean search syntax.</dd> 
<dt>q</dt> 
<dd>Quick search to search titles and individual creator fields, or all fields if qmode is set to &quot;everything&quot;.</dd> 
<dt>qmode</dt> 
<dd>&quot;titleCreatorYear&quot; (default) or &quot;everything&quot;</dd> 
<dt>since</dt> 
<dd>Return only objects modified after the specified library version.</dd> 
<dt>tag</dt> 
<dd>Tag search. Supports Boolean search like item type search.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This Catmandu::Importer imports bibliographic data from Zotero &lt;https://www.zotero.org&gt; reference management service.</p> <h2>SEE ALSO</h2>
<p>WWW::Zotero, Catmandu::Importer, Catmandu::Iterable</p>
