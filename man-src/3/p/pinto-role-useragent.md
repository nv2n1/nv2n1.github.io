---
title: "Pinto::Role::UserAgent(3)"
name: "pinto-role-useragent"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-role-useragent/"
description: "Pinto::Role::UserAgent – Something that makes network requests"
---

<p>Pinto::Role::UserAgent – Something that makes network requests</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>METHODS</h2> <h3>mirror(RESOURCE =&gt; PATH)</h3>
<p>Mirrors the resource located at &quot;from&quot; to the file located at PATH, if the RESOURCE is newer than the file at PATH. If the intervening directories do not exist, they will be created for you. Returns a true value if the file has changed, returns false if it has not changed. Throws an exception if anything goes wrong.</p>
<p>The RESOURCE can be either a URI or Path::Class::File object, or a string that represents either of those. The PATH can be a Path::Class::File object or a string that represents one.</p> <h3>mirror_temporary(RESOURCE)</h3>
<p>Mirrors RESOURCE to a file in a temporary directory. The file will have the same basename as the RESOURCE. Returns a Path::Class::File that points to the new file. Throws and exception if anything goes wrong. Note the temporary directory and all its contents will be deleted when the process terminates.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
