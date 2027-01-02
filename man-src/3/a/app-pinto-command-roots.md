---
title: "App::Pinto::Command::roots(3)"
name: "app-pinto-command-roots"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-roots/"
description: "App::Pinto::Command::roots – show the roots of a stack"
---

<p>App::Pinto::Command::roots – show the roots of a stack</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT roots [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>!! THIS COMMAND IS EXPERIMENTAL !!</p>
<p>This command lists the distributions that are the roots of the dependency tree that includes all the distributions in the stack. In other words, it tells you which distributions or packages you would need to install from this stack to get all the other distribution in the stack.</p> <h2>COMMAND ARGUMENTS</h2>
<p>As an alternative to the &quot;--stack&quot; option, you can also specify the stack as an argument. So the following examples are equivalent:</p>

<pre>  pinto --root REPOSITORY_ROOT list --stack dev
  pinto --root REPOSITORY_ROOT list dev
</pre>
<p>A stack specified as an argument in this fashion will override any stack specified with the &quot;--stack&quot; option. If a stack is not specified by neither argument nor option, then it defaults to the stack that is currently marked as the default stack.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--format FORMAT_SPECIFICATION</dt> 
<dd>Format of the output of each record using &quot;printf&quot;-style placeholders. Valid placeholders are:  <pre>  Placeholder    Meaning
  -----------------------------------------------------------------------------
  %p             Package name
  %P             Package name-version
  %v             Package version
  %y             Pin status:                     (!) = is pinned
  %a             Distribution author
  %f             Distribution archive filename
  %m             Distribution maturity:          (d) = developer, (r) = release
  %M             Distribution main module
  %h             Distribution index path [1]
  %H             Distribution physical path [2]
  %s             Distribution origin:            (l) = local,     (f) = foreign
  %S             Distribution source
  %d             Distribution name
  %D             Distribution name-version
  %V             Distribution version
  %u             Distribution URI
  %%             A literal '%'
  [1]: The index path is always a Unix-style path fragment, as it
       appears in the 02packages.details.txt index file.
  [2]: The physical path is always in the native style for this OS,
       and is relative to the root directory of the repository.
    </pre> <p>You can also specify the minimum field widths and left or right justification, using the usual notation. The default format is &quot;%a/%f&quot;.</p> </dd> 
<dt>--stack NAME</dt> 
 
<dt>-s NAME</dt> 
<dd>List the roots of the stack with the given NAME. Defaults to the name of whichever stack is currently marked as the default stack. Use the stacks command to see the stacks in the repository.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Install all modules in the stack in one shot:</p>

<pre>  pinto -r /myrepo roots | cpanm --mirror-only --mirror file:///myrepo
</pre>
<p>Generate a basic <i>cpanfile</i> that would install all modules in the stack:</p>

<pre>  pinto -r /myrepo roots --format 'requires q{%M};' &gt; cpanfile
</pre> <h2>CAVEATS</h2>
<p>This list of roots produced by this command is not always correct. Many Perl distributions use dynamic configuration so you can't truly know what distributions need to be installed until you actually try and install them. Pinto relies entirely on the static META files to determine prerequisites.</p>
<p>But in most cases, this list is pretty accurate. When it is wrong, it typically includes too many distributions rather than too few. At best, this will have no impact because your installer will have already installed them as prerequisites. At worst, you may be installing a distribution that you don't really need.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
