---
title: "Pinto::Manual::QuickStart(3)"
name: "pinto-manual-quickstart"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-manual-quickstart/"
description: "Pinto::Manual::QuickStart – A condensed summary of Pinto"
---

<p>Pinto::Manual::QuickStart – A condensed summary of Pinto</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>INSTALLING PINTO</h2>
<pre>  curl -L http://getpinto.stratopan.com | bash
  source ~/opt/local/pinto/etc/bashrc
</pre> <h2>CREATING A REPOSITORY</h2>
<pre>  # A new repository with default stack named &quot;master&quot;
  pinto -r /repo/dir init
  pinto init /repo/dir
  # A new repository with default stack named &quot;dev&quot;
  pinto -r /repo/dir init --stack dev
</pre> <h2>BROWSING A REPOSITORY</h2>
<pre>  # See all packages in the default stack
  pinto -r /repo/dir list
  # See all packages in the default stack matching m/Foo::Bar/i
  pinto -r /repo/dir list -P Foo::Bar
  # See all packages in the default stack by author &quot;JOE&quot;
  pinto -r /repo/dir list -A JOE
  # See all packages in the &quot;dev&quot; stack
  pinto -r /repo/dir list --stack dev
  pinto -r /repo/dir list dev
</pre> <h2>PULLING UPSTREAM DISTRIBUTIONS</h2>
<pre>  # Pull any version of Foo::Bar
  pinto -r /repo/dir pull Foo::Bar
  # Pull version 2.4 or newer of Foo::Bar
  pinto -r /repo/dir pull Foo~2.4
  # Pull exactly version 2.4 of Foo::Bar
  pinto -r /repo/dir pull Foo==2.4
  # Pull a specific distribution
  pinto -r /repo/dir pull AUTHOR/Foo-Bar-1.9.tar.gz
  # Pull and pin at the same time
  pinto -r /repo/dir pull --pin Foo::Bar~2.4
  # Pull many packages or distributions
  pinto -r /repo/dir pull Foo::Bar Baz::Qux ...
  pinto -r /repo/dir pull &lt; LIST_OF_PACKAGES
  # Pull everything for a Dist::Zilla project
  dzil listdeps | pinto -r /repo/dir pull
  # Pull onto the &quot;dev&quot; stack
  pinto -r /repo/dir pull --stack dev Foo::Bar
</pre> <h2>ADDING LOCAL DISTRIBUTIONS</h2>
<pre>  # Add a local dist to the default stack
  pinto -r /repo/dir add My-Dist-1.0.tar.gz
  # Assign to a different author
  pinto -r /repo/dir add --author SHAKESPEARE My-Dist-1.0.tar.gz
  # Add and pin at the same time
  pinto -r /repo/dir add --pin My-Dist-1.0.tar.gz
  # Add to the &quot;dev&quot; stack
  pinto -r /repo/dir add --stack dev My-Dist-1.0.tar.gz
</pre> <h2>INSTALLING THINGS</h2>
<pre>  # Install from the default stack using cpanm
  cpanm --mirror file:///repo/dir --mirror-only Foo::Bar
  # Install from the &quot;dev&quot; stack using cpanm
  cpanm --mirror file:///repo/dir/stacks/dev --mirror-only Foo::Bar
  # Install from the default stack using pinto
  pinto -r /repo/dir install Foo::Bar
  # Install from the &quot;dev&quot; stack using pinto
  pinto -r /repo/dir --stack dev install Foo::Bar
  # Install and populate the repository with missing prereqs
  pinto -r /repo/dir install --do-pull Foo::Bar
</pre> <h2>MANAGING STACKS</h2>
<pre>  # Create an empty stack named &quot;qa&quot;
  pinto -r /repo/dir new qa
  # Create a stack by copying &quot;dev&quot; to &quot;qa&quot;
  pinto -r /repo/dir copy dev qa
  # Delete the dev stack
  pinto -r /repo/dir kill dev
  # Rename the &quot;dev&quot; stack to &quot;prod&quot;
  pinto -r /repo/dir rename dev prod
  # Mark the &quot;qa&quot; stack as the default
  pinto -r /repo/dir default qa
  # Show config properties of the default stack
  pinto -r /repo/dir props
  # Set config properties of the default stack
  pinto -r /repo/dir props --property NAME=VALUE
  # Show all the existing stacks
  pinto -r /repo/dir stacks
</pre> <h2>USING PINS</h2>
<pre>  # Pin a package on the default stack
  pinto -r /repo/dir pin Foo::Bar
  # Pin a package on the &quot;dev&quot; stack
  pinto -r /repo/dir pin --stack dev Foo::Bar
  # Pin a distribution
  pinto -r /repo/dir pin AUTHOR/Foo-Bar-1.0.tar.gz
  # Unpin a package from the default stack
  pinto -r /repo/dir unpin Fo::Bar
  # Unpin a package from the &quot;dev&quot; stack
  pinto -r /repo/dir unpin --stack dev Foo::Bar
  # Unpin a distribution
  pinto -r /repo/dir unpin AUTHOR/Foo-Bar-1.0.tar.gz
</pre> <h2>VERSION CONTROL</h2>
<pre>  # View commit messages for the default stack
  pinto -r /repo/dir log
  # View commit messages for the &quot;dev&quot; stack
  pinto -r /repo/dir log dev
  # Compare the heads of the default and &quot;qa&quot; stacks
  pinto -r /repo/dir diff qa
  # Compare the heads of the &quot;dev&quot; and &quot;qa&quot; stacks
  pinto -r /repo/dir diff dev qa
  # Merge &quot;dev&quot; stack into the &quot;qa&quot; stack (fast-forward only)
  pinto -r /repo/dir merge dev qa
</pre> <h2>MISCELLANY</h2>
<pre>  # Report missing distribution archives
  pinto -r /repo/dir verify
  # Report repo statistics
  pinto -r /repo/dir stats
  # Remove orphan files and tune the database
  pinto -r /repo/dir clean
  # Report top-level distributions of the default stack
  pinto -r /repo/dir roots
</pre> <h2>GETTING MORE HELP</h2>
<pre>  # Show a list of pinto commands
  pinto commands
  # Show a brief summary of a COMMAND
  pinto help COMMAND
  # Show the manual for a COMMAND
  pinto manual COMMAND
</pre> <h2>SEE ALSO</h2>
<p>Pinto::Manual::Tutorial</p>
<p>Pinto::Manual::Installing</p>
<p>Pinto (the library)</p>
<p>pinto (the command)</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
