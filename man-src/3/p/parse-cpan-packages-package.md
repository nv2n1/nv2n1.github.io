---
title: "Parse::CPAN::Packages::Package(3)"
name: "parse-cpan-packages-package"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-cpan-packages-package/"
description: "Parse::CPAN::Packages::Package – represents a CPAN package"
---

<p>Parse::CPAN::Packages::Package – represents a CPAN package</p> <h2>DESCRIPTION</h2>
<p>Represents a CPAN Package. Note: The functions filename and file_content work only if a mirror directory was supplied for parsing or the package file was situated inside a cpan mirror structure.</p> <h2>METHODS</h2> <h3>filename</h3>
<p>Tries to guess the name of the file containing this package by looking through the files contained in the distribution it belongs to.</p> <h3>file_content</h3>
<p>Tries to return the contents of the file returned by <b>filename()</b>.</p> <h3>subs</h3>
<p>Experimental function. Tries to return the names of all subs in the package.</p> <h3>has_matching_sub( $regex )</h3>
<p>Experimental function. Tries to see if any sub name in the package matches the regex.</p>
