---
title: "Parse::CPAN::Packages::Distribution(3)"
name: "parse-cpan-packages-distribution"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-cpan-packages-distribution/"
description: "Parse::CPAN::Packages::Distribution – represents a CPAN distribution"
---

<p>Parse::CPAN::Packages::Distribution – represents a CPAN distribution</p> <h2>DESCRIPTION</h2>
<p>Represents a CPAN distribution. Note: The functions list_files and get_file_from_tarball work only if a mirror directory was supplied for parsing or the package file was situated inside a cpan mirror structure.</p> <h2>METHODS</h2> <h3>contains</h3>
<p>Returns the packages in the distribution.</p> <h3>add_package</h3>
<p>Adds a package to the distribution.</p> <h3>list_files</h3>
<p>Tries to list all files in the distribution.</p> <h3>get_file_from_tarball( $filename )</h3>
<p>Tries to retrieve the contents of a file from the distribution.</p>
