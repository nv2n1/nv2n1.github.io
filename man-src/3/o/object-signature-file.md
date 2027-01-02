---
title: "Object::Signature::File(3)"
name: "object-signature-file"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-signature-file/"
description: "Object::Signature::File – Extended signature API for storing objects in file"
---

<p>Object::Signature::File – Extended signature API for storing objects in file</p> <h2>DESCRIPTION</h2>
<p>Whereas the basic Object::Signature class provides for only a raw cryptographic signature, <b>Object::Signature::File</b> extends the signature method to add specialised information for objects that want some control over how they are stored as files.</p>
<p>For example, some objects may want the cached object to have a matching file extension (for example a gif image) so that web-accessible cache path could be used in a web page.</p>
<p>The image would then be sent out to the browser with the correct mime type.</p> <h2>METHODS</h2> <h3>signature_ext</h3>
<p>The &quot;signature_ext&quot; method indicates the preferable file extension for the content of the object, if applicable.</p>
<p>If the method returns a string, it indicates the object should be stored in a file with a specific extension.</p>
<p>If the method returns a null string, it indicates that the file should be stored with no extension.</p>
<p>If the method return &quot;undef&quot; (the default value), it indicates no preference for the extension of the file.</p> <h3>signature_name</h3>
<p>This <b>signature_name</b> method is the least-useful part of this extended API, and is rarely used. It is included mostly for completeness.</p>
<p>If the method returns a string, it indicates the name part of a file name that the object should be stored in, if possible.</p>
<p>If the method return a null string, it explicitly indicates there is no file name or a file name is not possible.</p>
<p>If the method returns &quot;undef&quot; (the default value), it indicates no preference for the name of the file.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004 - 2007 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
