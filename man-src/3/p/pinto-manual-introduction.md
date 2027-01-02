---
title: "Pinto::Manual::Introduction(3)"
name: "pinto-manual-introduction"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-manual-introduction/"
description: "Pinto::Manual::Introduction – Why Pinto exists"
---

<p>Pinto::Manual::Introduction – Why Pinto exists</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>GOALS</h2>
<p>Pinto has two primary goals. First, Pinto seeks to address the problem of instability in the CPAN mirrors. Distribution archives are constantly added and removed from the CPAN, so if you use it to build a system or application, you may not get the same result twice. Second, Pinto seeks to encourage developers to use the CPAN toolchain for building, testing, and dependency management of their own local software, even if they never plan to release it to the CPAN.</p>
<p>Pinto accomplishes these goals by providing tools for creating and managing your own custom repositories of distribution archives. These repositories can contain any distribution archives you like, and can be used with the standard CPAN toolchain. The tools also support various operations that enable you to deal with common problems that arise during the development process.</p> <h2>PRIOR ART</h2>
<p>Over the last few years, I personally used various combinations of those modules to create custom repositories at several organizations. But they always required some wrapping and/or glue to make them usable in the development process. And none of them seemed to be designed for extension.</p>
<p>I wanted a tool that would work out-of-the-box, would accommodate a wide range of use cases, would scale to a large number of users, and could grow in unexpected directions. And so, Pinto was born.</p> <h2>COMPONENTS</h2>
<p>The Pinto suite consists of several components, which are all included in this distribution. For most use cases, you should treat Pinto as an external application rather than a library that is integrated with your own application code. I strongly recommend reading Pinto::Manual::Installing for tips on installing Pinto in the manner that is most appropriate for your needs.</p> <h3>pinto</h3>
<p>pinto is a command line application for creating and managing a Pinto repository. It works transparently with both remote and local repositories. However, repositories can only be created locally.</p> <h3>pintod</h3>
<p>pintod provides a web service interface to your Pinto repository. This allows multiple (possibly remote) developers to manage a central repository. pintod also functions as the back end HTTP server for installer clients like cpan, cpanp, and cpanm.</p> <h3>Pinto and Pinto::Remote</h3>
<p>Pinto and Pinto::Remote are the backend libraries for the pinto application. These are fairly stable, but not officially public and not documented. If you want to hack on Pinto's internals, or create a new application around Pinto, you should start looking at these.</p> <h3>Pinto::Server</h3>
<p>Pinto::Server is the backend library for the pintod server application. It is still immature, and subject to radical change. It is based on raw Plack, so if you are brave you could wrap it with various middlewares to do interesting things.</p> <h2>TERMINOLOGY</h2>
<p>Some of the terminology related to the CPAN is overloaded, which can lead to some confusion. So I'll try to define some of the key terms that I use throughout the documentation and the code.</p> <h3>Archive</h3>
<p>An &quot;archive&quot; is the file that developers ship, which contains all their application/library code, test cases, build scripts etc. Conversely, the archive is the file that users must fetch to install the application/library. Sometimes I also refer to these as &quot;distributions&quot;.</p> <h3>Package</h3>
<p>A &quot;package&quot; is something inside a distribution archive that provides some unit of functionality. In Perl, packages are declared with the &quot;package&quot; keyword. Some folks call these &quot;modules&quot; but I try to avoid that term because it is frequently misused.</p> <h3>Prerequisite</h3>
<p>A &quot;prerequisite&quot; is a package that must be installed for the sake of another distribution archive. Sometimes I call these &quot;dependencies&quot;. Pinto does not currently distinguish between different flavors of prerequisites, such as &quot;build-time&quot; or &quot;run-time&quot; prerequisites.</p> <h2>CONCEPTS</h2> <h3>Stack</h3>
<p>All CPAN-like repositories have an index which maps the latest version of each package to the archive that contains it. Usually, there is only one such index. But with Pinto, there can be many indexes. Each of these indexes is called a &quot;stack&quot;. This allows you to create different stacks of dependencies within a single repository. So you could have a &quot;development&quot; stack and a &quot;production&quot; stack. Whenever you add a distribution or upgrade a prerequisite, it only affects one stack.</p> <h3>Pin</h3>
<p>Only one version of a package can exist within a stack. So when you upgrade a package in a stack, the newer version replaces the older one. But sometimes, you discover that a newer version of package is incompatible with your application, and you want to stay with the older version until you have an opportunity to fix the problem. In those situations, Pinto allows you to &quot;pin&quot; a particular version of a package to the stack. This prevents the package from being upgraded (either directly or as a prerequisite for some other package).</p> <h2>WHY IS IT CALLED PINTO</h2>
<p>Pinto is a name that I sometimes use for my son Wesley (as in &quot;pinto bean&quot;). Daddy loves you, Wes!</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Pinto::Manual::Tutorial</dt> 
<dd>Presents a narrative explanation of how to use Pinto.</dd> 
<dt>Pinto::Manual::QuickStart</dt> 
<dd>Presents a condensed summary of pinto commands.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
