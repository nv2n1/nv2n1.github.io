---
title: "cpanfile-faq(3)"
name: "cpanfile-faq"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanfile-faq/"
description: "cpanfile-faq – cpanfile FAQ"
---

<p>cpanfile-faq – cpanfile FAQ</p> <h2>QUESTIONS</h2> <h3>Does cpanfile replace Makefile.PL/Build.PL or META.yml/json?</h3>
<p>No, it doesn't. &quot;cpanfile&quot; is a simpler way to declare CPAN dependencies, mainly for <i>your application</i> rather than CPAN distributions.</p>
<p>However, while CPAN distributions do not need to <b>switch</b> to &quot;cpanfile&quot;, you can certainly <i>manage</i> the dependencies in &quot;cpanfile&quot;, then export them into &quot;META.json&quot; files when shipping to CPAN, using tools such as Dist::Milla or Module::Install::CPANfile</p> <h3>Why do we need yet another format?</h3>
<p>Here are some of the reasons that motivates the new cpanfile format.</p>
<dl> 
<dt>Not everything is a CPAN distribution</dt> 
<dd>First of all, it is annoying to write (a dummy) &quot;Makefile.PL&quot; when what you develop is not a CPAN distribution, just so that installation like &quot;cpanm --installdeps .&quot; would work. <p>It gets more painful when you develop a web application that you want to deploy on a different environment using version control system (such as PaaS/cloud infrastructure), because it requires you to often commit the META file or &quot;inc/&quot; directory (or even worse, both) to a repository.</p> <p>Many web application frameworks generate a boiler-plate &quot;Makefile.PL&quot; for dependency declaration and to let you install dependencies with &quot;cpanm --installdeps .&quot;, but that doesn't always mean they are meant to be installed. Things can be often much simpler if you run the application from the checkout directory.</p> <p>With cpanfile, dependencies can be installed either globally or locally using supported tools such as cpanm or Carton. Because &quot;cpanfile&quot; lists all the dependencies of your entire application and will be updated over time, it makes perfect sense to commit the file to a version control system, and push the file for a deployment.</p> </dd> 
<dt>Familiar DSL syntax</dt> 
<dd>This is a new file type, but the format and syntax isn't entirely new. The metadata it can declare is exactly a subset of &quot;Prereqs&quot; in CPAN Meta Spec. <p>The syntax borrows a lot from Module::Install. Module::Install is a great way to easily declare module metadata such as name, author and dependencies. cpanfile format is simply to extract the dependencies into a separate file, which means most of the developers are familiar with the syntax.</p> </dd> 
<dt>Complete CPAN Meta Spec v2 support</dt> 
<dd>&quot;cpanfile&quot; basically allows you to declare CPAN::Meta::Spec prerequisite specification using an easy Perl DSL syntax. This makes it easy to declare per-phase dependencies and newer version 2 features such as conflicts and version ranges.</dd>
</dl> <h3>How can I start using &quot;cpanfile&quot;?</h3>
<p>First of all, most distributions on CPAN are not required to update to this format.</p>
<p>If your application currently uses &quot;Makefile.PL&quot; etc. for dependency declaration because of the current toolchain implementation (e.g. &quot;cpanm --installdeps .&quot;), you can upgrade to &quot;cpanfile&quot; while keeping the build file based installation working for the backward compatibility.</p>
<p>If you are an author of CPAN module and want to manage CPAN module prerequisites using &quot;cpanfile&quot; you can use one of the following tools:</p>
<dl> 
<dt>Dist::Milla</dt> 
<dd>Dist::Milla is a profile for Dist::Zilla that has a &quot;cpanfile&quot; support to declare dependencies for your module.</dd> 
<dt>Dist::Zilla</dt> 
<dd>Dist::Zilla::Plugin::Prereqs::FromCPANfile provides a way to merge dependencies declared in &quot;cpanfile&quot; into META files as well as build files. You can combine them using other prerequisite scanners like &quot;AutoPrereqs&quot;.</dd> 
<dt>Minilla</dt> 
<dd>Minilla is a yet another authoring tool that supports &quot;cpanfile&quot; as a way to describe dependencies for your CPAN module.</dd> 
<dt>Module::Install</dt> 
<dd>Module::Install::CPANfile provides a &quot;cpanfile&quot; DSL that reads &quot;cpanfile&quot; to merge prerequisites when dumping &quot;MYMETA&quot; files upon installation.</dd> 
<dt>Module::Build</dt> 
<dd>Module::Build::Pluggable::CPANfile merges &quot;cpanfile&quot; dependencies from &quot;Build.PL&quot; when dumping out MYMETA information. <p>However you're recommended to switch to an authoring system that emits &quot;Build.PL&quot; with parsed CPANfile information, like Dist::Zilla mentioned above.</p> </dd> 
<dt>ExtUtils::MakeMaker</dt> 
<dd>ExtUtils::MakeMaker::CPANfile merges &quot;cpanfile&quot; prerequisites when dumping &quot;MYMETA&quot; files upon installation. <p>However you're recommended to switch to an authoring system that emits &quot;Makefile.PL&quot; with parsed CPANfile information, like Dist::Zilla mentioned above.</p> </dd>
</dl>
