---
title: "SReview::Files::Access::Base(3)"
name: "sreview-files-access-base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-files-access-base/"
description: "SReview::Files::Access::Base – Base class for file access methods"
---

<p>SReview::Files::Access::Base – Base class for file access methods</p> <h2>DESCRIPTION</h2>
<p>This class is used as a base class for all &quot;SReview::Files&quot; classes that provide access to files (as opposed to directories). It should not be used directly, but it defines the API to access files using the &quot;SReview::Files&quot; API.</p> <h2>PROPERTIES</h2> <h3>relname</h3>
<p>The relative name of the file, inside the collection. Required at object creation time. Should contain the full path from the root of the collection.</p> <h3>filename</h3>
<p>An absolute pathname that points to a readable version of the data file, <i>on the local filesystem</i>. Its builder, &quot;_get_file&quot;, <i>must</i> be implemented by subclasses.</p>
<p>If the file is not currently available on the local filesystem, the &quot;_get_file&quot; method should do whatever is required to ensure that it somehow is (e.g., download the file to a temporary directory), and then return the filename to the file that it now made available. The created file <i>must</i> have the same extension so that other parts of SReview can correctly recognize the file type, but is not otherwise required to have any part of &quot;relname&quot; in the name.</p>
<p>If the &quot;create&quot; property is true, the caller wants to create or overwrite the contents of the file. In this case, the &quot;_get_file&quot; method should not download a file, but should still return a filename with the correct extension.</p> <h3>mtime</h3>
<p>The modification time of the file. Used by sreview-detect to determine if a file has changed since it was last seen.</p> <h3>baseurl</h3>
<p>A copy of the containing collection's baseurl property. Done as an optimization, so that an implementation doesn't have to look up the collection in use in order to build the full URL when needed.</p> <h3>basepath</h3>
<p>The base path of the filename; the part that comes before the &quot;valid_path_filename&quot;. For the SReview::Files::Access::direct implementation, this is the same as &quot;baseurl&quot;. For other implementations, this could be the name of a temporary directory or something along those lines.</p> <h3>create</h3>
<p>Boolean. The caller should set this property to true if it wants to write to the file, and to false if it wants to read from the file.</p>
<p>Creating an object that can be used both for reading and writing at the same time is not supported.</p> <h3>is_stored</h3>
<p>Boolean. Indicates that the file has been uploaded to the server, if required. Used by the destructor to detect forgotten &quot;store_file&quot; calls, and make them implicit.</p> <h2>METHODS</h2> <h3>valid_path_filename</h3>
<p>The &quot;valid_path_filename&quot; method should be implemented by subclasses to return the path to the file on the local filesystem. It differs from the &quot;filename&quot; property in that the returned filename <i>must</i> end with the value of the &quot;relname&quot; property. However, it <i>may</i> do this by way of a symlink to the file pointed to by the &quot;filename&quot; property.</p>
<p>Future versions of this API may implement this as a lazy property rather than a subroutine.</p> <h3>store_file</h3>
<p>This method should be implemented by subclasses to write the contents of the file to the correct location on the server. After successfully uploading the file, the &quot;is_stored&quot; property should be set to true.</p>
<p>Read-only implementations of the &quot;SReview::Files&quot; API (e.g., SReview::Files::Access::HTTP) do not need to provide this method.</p>
<p>If no upload is required, the method should still set the &quot;is_stored&quot; property to true.</p> <h3>delete</h3>
<p>This method should be implemented by subclasses to delete the file from the collection.</p>
<p>Read-only implementations of the &quot;SReview::Files&quot; API (e.g., SReview::Files::Access::HTTP) do not need to provide this method.</p> <h2>AUTHOR</h2>
<p>Wouter Verhelst &lt;w@uter.be&gt;</p>
