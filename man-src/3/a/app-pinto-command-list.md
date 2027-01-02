---
title: "App::Pinto::Command::list(3)"
name: "app-pinto-command-list"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-list/"
description: "App::Pinto::Command::list – show the packages in a stack"
---

<p>App::Pinto::Command::list – show the packages in a stack</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT list [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command lists the packages that are currently registered on a particular stack, or all the packages in the entire repository. You can format the output to see the specific bits of information that you want.</p>
<p>For a large repository, it can take a long time to list everything. So consider using the &quot;--packages&quot; or &quot;--distributions&quot; options to narrow the scope.</p> <h2>COMMAND ARGUMENTS</h2>
<p>As an alternative to the &quot;--stack&quot; option, you can also specify the stack as an argument. So the following examples are equivalent:</p>

<pre>  pinto --root REPOSITORY_ROOT list --stack dev
  pinto --root REPOSITORY_ROOT list dev
</pre>
<p>A stack specified as an argument in this fashion will override any stack specified with the &quot;--stack&quot; option. If a stack is not specified by neither argument nor option, then it defaults to the stack that is currently marked as the default stack.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--all</dt> 
 
<dt>-a</dt> 
<dd>List every package in every distribution that exists in the entire repository, including distributions that are not currently registered on any stack. When the &quot;--all&quot; option is used, then the stack argument and &quot;--stack&quot; option are not allowed. Also note the pin status is indeterminable when using the &quot;--all&quot; option so it always appears as &quot;?&quot; (see the &quot;--format&quot; option below for more details about that).</dd> 
<dt>--authors=PATTERN</dt> 
 
<dt>-A PATTERN</dt> 
<dd>Limit the listing to records where the distribution's author identity matches &quot;PATTERN&quot;. The &quot;PATTERN&quot; will be interpreted as a case-insensitive regular expression. Take care to use quotes if your &quot;PATTERN&quot; contains any special shell metacharacters.</dd> 
<dt>--distributions=PATTERN</dt> 
 
<dt>-D PATTERN</dt> 
<dd>Limit the listing to records where the distribution archive name matches &quot;PATTERN&quot;. The &quot;PATTERN&quot; will be interpreted as a case-sensitive regular expression. Take care to use quotes if your &quot;PATTERN&quot; contains any special shell metacharacters.</dd> 
<dt>--format FORMAT_SPECIFICATION</dt> 
<dd>Format of the output using &quot;printf&quot;-style placeholders. Valid placeholders are:  <pre>  Placeholder    Meaning
  -----------------------------------------------------------------------------
  %p             Package name
  %P             Package name-version
  %v             Package version
  %x             Package can be indexed:         (x) = true,      (-) = false
  %M             Package is the main module:     (m) = true,      (-) = false
  %y             Package is pinned:              (!) = true,      (-) = false
  %a             Distribution author
  %f             Distribution archive filename
  %m             Distribution maturity:          (d) = developer, (r) = release
  %h             Distribution index path [1]
  %H             Distribution physical path [2]
  %s             Distribution origin:            (l) = local,     (f) = foreign
  %S             Distribution source URL
  %d             Distribution name
  %D             Distribution name-version
  %V             Distribution version
  %u             Distribution URI
  %%             A literal '%'
  [1]: The index path is always a Unix-style path fragment, as it
       appears in the 02packages.details.txt index file.
  [2]: The physical path is always in the native style for this OS,
       and is relative to the root directory of the repository.
    </pre> <p>You can also specify the minimum field widths and left or right justification, using the usual notation. For example, the default format looks something like this:</p>  <pre>  [%m%s%y] %-40p %12v %a/%f
    </pre> <p>When using the &quot;--all&quot; option, the pin status is indeterminable so it always appears as &quot;?&quot;. Also, the indexable status is shown. So the default format looks something like this instead:</p>  <pre>  [%m%s?%x] %-40p %12v %a/%f
    </pre> </dd> 
<dt>--packages=PATTERN</dt> 
 
<dt>-P PATTERN</dt> 
<dd>Limit the listing to records where the package name matches &quot;PATTERN&quot;. The &quot;PATTERN&quot; will be interpreted as a case-sensitive regular expression. Take care to use quotes if your &quot;PATTERN&quot; contains any special shell metacharacters.</dd> 
<dt>--pinned</dt> 
<dd>Limit the listing to records for packages that are pinned. This option has no effect when using the &quot;--all&quot; option.</dd> 
<dt>--stack=NAME</dt> 
 
<dt>-s NAME</dt> 
<dd>List the contents of the stack with the given NAME. Defaults to the name of whichever stack is currently marked as the default stack. Use the stacks command to see the stacks in the repository. This option cannot be used with the &quot;--all&quot; option.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
