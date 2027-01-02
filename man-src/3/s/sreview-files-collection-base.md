---
title: "SReview::Files::Collection::Base(3)"
name: "sreview-files-collection-base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-files-collection-base/"
description: "SReview::Files::Collection::Base – Base class for file collections"
---

<p>SReview::Files::Collection::Base – Base class for file collections</p> <h2>DESCRIPTION</h2>
<p>This class is used as a base class for all &quot;SReview::Files::Collection&quot; classes.</p>
<p>For SReview, a collection is a &quot;container&quot; of files, like a directory. The implementation requires that each file object in the collection has a URL created by the collection's &quot;baseurl&quot; property, followed by a slash, and the relative name of the file.</p> <h2>PROPERTIES</h2> <h3>children</h3>
<p>An array of SReview::Files::Base objects, one for each file in the collection.</p>
<p>This is a lazy property, and will be computed on demand based on the files that are, at that point in time, actually available in the collection, through its builder, &quot;_probe_children&quot;, which needs to be implemented by the implementing class if indexing of files is supported.</p>
<p>Some implementations do not support this. These implementations (e.g., SReview::Files::Collection::HTTP) do not need to implement the &quot;_probe_children&quot; method.</p>
<p>Note: the definition allows for collections to contain more collections. However, this turned out to be problematic, and so the current implementation expects that the &quot;children&quot; property of collections created by &quot;create&quot; in SReview::Files::Factory only returns SReview::Files::Access objects. However, as some implementations might want to internally use a collection that <i>does</i> use a collection of collections, this is not enforced at the API level.</p> <h3>baseurl</h3>
<p>The base URL of the collection. Either this property or the &quot;globpattern&quot; one is required.</p>
<p>Defaults to the leading part of the &quot;globpattern&quot; up to the last character before the first &quot;*&quot; character, with trailing slashes, if any, removed.</p>
<p>Need not be a valid absolute URL; e.g., the SReview::Files::Collection::direct implementation uses an absolute path that contains the collection.</p> <h3>globpattern</h3>
<p>The globpattern is used by some implementations' &quot;children&quot; property to find the files in the collection.</p>
<p>Either this property or the &quot;baseurl&quot; one is required.</p> <h3>fileclass</h3>
<p>The name of the SReview::Files::Access::Base subclass used for files found in the collection.</p>
<p>Required.</p> <h3>collection_name</h3>
<p>The name of the collection. Used in some debugging methods.</p> <h2>METHODS</h2> <h3>get_file</h3>
<p>Helper method to create an object of the &quot;fileclass&quot; class for files that already exist in the collection.</p>
<p>Any valid properties for the &quot;fileclass&quot; class can be specified as arguments. It explicitly sets the &quot;create&quot; property to false.</p> <h3>add_file</h3>
<p>Helper method to create an object of the &quot;fileclass&quot; class for files that do not yet exist in the collection.</p>
<p>Any valid properties for the &quot;fileclass&quot; class can be specified as arguments. It explicitly sets the &quot;create&quot; property to true.</p> <h3>has_file</h3>
<p>Helper method to determine if the file with the given &quot;relname&quot; property exists in the collection.</p>
<p>The default implementation is an inefficient search over the list of files returned by the &quot;children&quot; property. Where possible, subclasses should implement a more efficient method of testing the file's existence.</p> <h3>delete_files</h3>
<p>Helper method to delete multiple files in the collection.</p>
<p>Can be called in one of two ways.</p>
<ul> <li>Use the &quot;files&quot; argument to pass an arrayref of absolute filenames:  <pre>  $coll-&gt;delete_files(files =&gt; [&quot;/foo/bar&quot;, &quot;/foo/baz&quot;]);
    </pre> </li> <li>Use the &quot;relnames&quot; argument to pass an arrayref of relative filenames:  <pre>  $coll-&gt;delete_files(relnames =&gt; [&quot;bar&quot;, &quot;baz&quot;]);
    </pre> </li>
</ul>
<p>Either way, the list of files to delete <i>must</i> be within the collection; any files that are not a part of the collection will not be deleted.</p>
<p>A file is deleted if it shares a prefix with one of the items in the list; e.g., if the absolute path of the collection is &quot;/foo&quot;, and the collection contained files &quot;bar/test123&quot;, &quot;baz&quot;, and &quot;bazy&quot;, then in the above two examples all those files would be removed.</p>
<p>If a prefix passed does not exist within the collection, a warning is printed but this will not be considered an error.</p> <h3>delete</h3>
<p>Helper method to delete the collection.</p>
<p>The default implementation only deletes all the files in the collection. Subclasses should implement deleting the collection itself (e.g., by deleting an S3 bucket, or deleting the directory in which the files of the collection are found).</p>
