---

title: "tidy_changelog(1)"
name: "tidy_changelog"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tidy_changelog/"
description: "tidy_changelog – command-line tool for CPAN::Changes"
---

<p>tidy_changelog – command-line tool for CPAN::Changes</p> <h2>SYNOPSIS</h2>
<pre><code>    $ tidy_changelog Changelog</code></pre><h2>DESCRIPTION</h2>
<p>Takes a changelog file, parse it using CPAN::Changes and prints out the resulting output. If a file is not given, the program will see if there is one file in the current directory beginning by 'change' (case-insensitive) and, if so, assume it to be the changelog.</p> <h2>ARGUMENTS</h2> <h3>--next</h3>
<p>If provided, assumes that there is a placeholder header for an upcoming next release. The placeholder token is given via <i>--token</i>.</p> <h3>--token</h3>
<p>Regular expression to use to detect the token for an upcoming release if <i>--next</i> is used. If not explicitly given, defaults to &quot;\{\{\$NEXT\}\}&quot;.</p> <h3>--headers</h3>
<p>If given, only print out the release header lines, without any of the changes.</p> <h3>--reverse</h3>
<p>Prints the releases in reverse order (from the oldest to latest).</p> <h3>--check</h3>
<p>Only check if the changelog is formatted properly using the changes_file_ok function of Test::CPAN::Changes.</p> <h3>--help</h3>
<p>This help</p>
