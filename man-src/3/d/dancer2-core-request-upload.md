---
title: "Dancer2::Core::Request::Upload(3)"
name: "dancer2-core-request-upload"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-request-upload/"
description: "Dancer2::Core::Request::Upload – Class representing file upload requests"
---

<p>Dancer2::Core::Request::Upload – Class representing file upload requests</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This class implements a representation of file uploads for Dancer2. These objects are accessible within route handlers via the request-&gt;uploads keyword. See Dancer2::Core::Request for details.</p> <h2>ATTRIBUTES</h2> <h3>filename</h3>
<p>Filename as sent by client. optional. May not be undef.</p> <h3>tempname</h3>
<p>The name of the temporary file the data has been saved to. Optional. May not be undef.</p> <h3>headers</h3>
<p>A hash ref of the headers associated with this upload. optional. is read-write and a HashRef.</p> <h3>size</h3>
<p>The size of the upload, in bytes. Optional.</p> <h2>METHODS</h2> <h3>my $filename=$upload-&gt;filename;</h3>
<p>Returns the filename (full path) as sent by the client.</p> <h3>my $tempname=$upload-&gt;tempname;</h3>
<p>Returns the name of the temporary file the data has been saved to.</p>
<p>For example, in directory /tmp, and given a random name, with no file extension.</p> <h3>my $href=$upload-&gt;headers;</h3>
<p>Returns a hashRef of the headers associated with this upload.</p> <h3>my $fh=$upload-&gt;file_handle;</h3>
<p>Returns a read-only file handle on the temporary file.</p> <h3>$upload-&gt;copy_to('/path/to/target')</h3>
<p>Copies the temporary file using File::Copy. Returns true for success, false for failure.</p> <h3>$upload-&gt;link_to('/path/to/target');</h3>
<p>Creates a hard link to the temporary file. Returns true for success, false for failure.</p> <h3>my $content=$upload-&gt;content;</h3>
<p>Returns a scalar containing the contents of the temporary file.</p> <h3>my $basename=$upload-&gt;basename;</h3>
<p>Returns basename for &quot;filename&quot;.</p> <h3>$upload-&gt;type</h3>
<p>Returns the Content-Type of this upload.</p> <h2>SEE ALSO</h2>
<p>Dancer2</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
