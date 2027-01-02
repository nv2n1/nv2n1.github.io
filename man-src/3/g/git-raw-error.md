---
title: "Git::Raw::Error(3)"
name: "git-raw-error"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-error/"
description: "Git::Raw::Error – Error class"
---

<p>Git::Raw::Error – Error class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Error represents an error. A Git::Raw::Error may be the result of a libgit2 error, or may be generated internally due to misuse of the API.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>message( )</h3>
<p>Error message.</p> <h3>file( )</h3>
<p>Caller file.</p> <h3>line( )</h3>
<p>Caller line.</p> <h3>code( )</h3>
<p>Error code.</p> <h3>category( )</h3>
<p>The category (class) or source of the error.</p> <h2>CONSTANTS</h2> <h3>OK</h3>
<p>No error.</p> <h3>ERROR</h3>
<p>Generic error.</p> <h3>ENOTFOUND</h3>
<p>The eequested object could not be found.</p> <h3>EEXISTS</h3>
<p>The object already exists.</p> <h3>EAMBIGUOUS</h3>
<p>More than one object matches.</p> <h3>EBUFS</h3>
<p>Output buffer too short to hold data.</p> <h3>EBAREREPO</h3>
<p>The operation is is not allowed on a bare repository.</p> <h3>EUNBORNBRANCH</h3>
<p>&quot;HEAD&quot; refers to a branch with no commits.</p> <h3>EUNMERGED</h3>
<p>A merge is in progress.</p> <h3>ENONFASTFORWARD</h3>
<p>Reference was not fast-forwardable.</p> <h3>EINVALIDSPEC</h3>
<p>Name/ref spec was not in a valid format.</p> <h3>ECONFLICT</h3>
<p>Checkout conflicts prevented operation.</p> <h3>ELOCKED</h3>
<p>Lock file prevented operation.</p> <h3>EMODIFIED</h3>
<p>Reference value does not match expected.</p> <h3>EAUTH</h3>
<p>Authentication error.</p> <h3>ECERTIFICATE</h3>
<p>Server certificate is invalid.</p> <h3>EAPPLIED</h3>
<p>Patch/merge has already been applied.</p> <h3>EPEEL</h3>
<p>The requested peel operation is not possible.</p> <h3>EEOF</h3>
<p>Unepected &quot;EOF&quot;.</p> <h3>EINVALID</h3>
<p>Invalid operation or input.</p> <h3>EUNCOMMITTED</h3>
<p>Uncommited changes in index prevented operation.</p> <h3>EDIRECTORY</h3>
<p>The operation is not valid for a directory.</p> <h3>EMERGECONFLICT</h3>
<p>A merge conflict exists and cannot continue.</p> <h3>PASSTHROUGH</h3>
<p>Passthrough</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
