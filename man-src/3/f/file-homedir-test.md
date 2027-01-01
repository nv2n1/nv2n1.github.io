---
title: "File::HomeDir::Test(3)"
name: "file-homedir-test"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-homedir-test/"
description: "File::HomeDir::Test – Prevent the accidental creation of user-owned files during testing"
---

<p>File::HomeDir::Test – Prevent the accidental creation of user-owned files during testing</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More test =&gt; 1;
  use File::HomeDir::Test;
  use File::HomeDir;</code></pre><h2>DESCRIPTION</h2>
<p><b>File::HomeDir::Test</b> is a File::HomeDir driver intended for use in the test scripts of modules or applications that write files into user-owned directories.</p>
<p>It is designed to prevent the pollution of user directories with files that are not part of the application install itself, but were created during testing. These files can leak state information from the tests into the run-time usage of an application, and on Unix systems also prevents tests (which may be executed as root via sudo) from writing files which cannot later be modified or removed by the regular user.</p> <h2>SUPPORT</h2>
<p>See the support section of the main File::HomeDir documentation.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2011 Adam Kennedy.</p>
<p>Copyright 2017 - 2020 Jens Rehsack</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
