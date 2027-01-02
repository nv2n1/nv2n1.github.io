---
title: "Pinto::Manual::Tutorial(3)"
name: "pinto-manual-tutorial"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-manual-tutorial/"
description: "Pinto::Manual::Tutorial – A narrative introduction to Pinto"
---

<p>Pinto::Manual::Tutorial – A narrative introduction to Pinto</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>INTRODUCTION</h2>
<p>This tutorial walks you through some of the typical use cases for a Pinto repository. Along the way, it demonstrates most of the pinto commands. You are encouraged to try the commands as you read along. If you would prefer to get a more condensed summary of features and commands, please read the Pinto::Manual::QuickStart. For detailed instructions on installing the software read Pinto::Manual::Installing.</p> <h2>BASIC OPERATIONS</h2> <h3>Creating a repository</h3>
<p>The first step in using Pinto is to create a repository, using the init command like this:</p>

<pre>  pinto --root ~/repo init
</pre>
<p>This will create a new repository in the <i>~/repo</i> directory. If that directory does not exist, it will be created for you. If it already does exist, then it must be empty.</p>
<p>The &quot;--root&quot; (or &quot;-r&quot;) option specifies where the repository is. This argument is required for every pinto command. But if you get tired of typing it, you can set the &quot;PINTO_REPOSITORY_ROOT&quot; environment variable to point to your repository instead.</p>
<p>The repository is created with a stack called &quot;master&quot; which is also marked as the default stack. We'll talk more about stacks and default stack later.</p> <h3>Inspecting the repository</h3>
<p>Now that you have a repository, let's look inside it. To see the contents of a repository, use the list command:</p>

<pre>  pinto --root ~/repo list
</pre>
<p>You will use the list command quite often. But at this point, the listing will be empty because there is nothing in the repository. So let's go ahead and add something...</p> <h3>Adding dependencies</h3>
<p>Suppose we are working on an application called My-App that contains a package called &quot;My::App&quot;. The application also depends on the URI package. Using the pull command, you can bring the URI package into your repository:</p>

<pre>  pinto --root ~/repo pull URI
</pre>
<p>You will be prompted to enter a log message that describes why this change is happening. The message template will include a semi-informative generated message. Feel free to edit this message as you see fit. Save the file and close your editor when you are done.</p>
<p>Now, you should have URI in your local repository. So lets look and see what we really got. Once again, you use the list command to see inside the repository:</p>

<pre>  pinto --root ~/repo list
</pre>
<p>This time, the listing will look something like this:</p>

<pre>  rf  URI                            1.60  GAAS/URI-1.60.tar.gz
  rf  URI::Escape                    3.31  GAAS/URI-1.60.tar.gz
  rf  URI::Heuristic                 4.20  GAAS/URI-1.60.tar.gz
  ...
</pre>
<p>You can see that the URI package has been added to the repository, as well as all the prerequisites for URI, and all of their prerequisites, and so on.</p> <h3>Adding your own distributions</h3>
<p>Now suppose that you've finished work on My-App and your ready to release the first version. Using your preferred build tool (ExtUtils::MakeMaker, Module::Build, Module::Install etc.) you package a release as <i>My-</i> <i>App-1.0.tar.gz</i>. Now put the distribution into the repository with the add command:</p>

<pre>  pinto --root ~/repo add path/to/My-App-1.0.tar.gz
</pre>
<p>When you list the repository contents now, it will include the &quot;My::App&quot; package and show you as the author of the distribution:</p>

<pre>  rl  My::App                         1.0  JEFF/My-App-1.0.tar.gz
  rf  URI                            1.60  GAAS/URI-1.60.tar.gz
  rf  URI::Escape                    3.31  GAAS/URI-1.60.tar.gz
  rf  URI::Heuristic                 4.20  GAAS/URI-1.60.tar.gz
  ...
</pre> <h3>Installing packages</h3>
<p>Now the repository contains both your application and all of its prerequisites, so you can install it into your environment using the install command:</p>

<pre>  pinto --root ~/repo install My::App
</pre>
<p>When &quot;My::App&quot; is installed, it will only use the prerequisites that are in your repository. Even if a newer version of URI is released to the CPAN in the future, &quot;My::App&quot; will always be built with the same versions of the same prerequisites that you developed and tested against. This ensures your application builds will be stable and predictable.</p>
<p>On the surface, a Pinto repository looks like an ordinary CPAN, so you can also install packages from it using cpanm directly. All you have to do is point them at the URI of your repository (under the hood, this is all the install command is really doing anyway). For example:</p>

<pre>  cpanm --mirror file:///home/jeff/repo --mirror-only My::App
</pre>
<p>The &quot;--mirror-only&quot; flag is important because it tells cpanm to <b>not</b> use the &quot;cpanmetadb&quot; to resolve packages. Instead you only want to use the index from <b>your</b> repository.</p>
<p>You can do the same thing with cpan and cpanp as well. See their documentation for information on how to set the URI of the repository.</p> <h3>Upgrading a dependency</h3>
<p>Suppose that several weeks have passed since you first released My-App and now URI version 1.62 is available on the CPAN. It has some bug critical fixes that you'd like to get. Again, we can bring that into the repository using the pull command. But since your repository already contains a version of URI, you must indicate that you want a *newer* one by specifying the minimum version that you want:</p>

<pre>  pinto --root ~/repo pull URI~1.62
</pre>
<p>If you look at the listing again, this time you'll see the newer version of URI (and possibly other packages as well):</p>

<pre>  rl  My::App                         1.0  JEFF/My-App-1.0.tar.gz
  rf  URI                            1.62  GAAS/URI-1.62.tar.gz
  rf  URI::Escape                    3.38  GAAS/URI-1.62.tar.gz
  rf  URI::Heuristic                 4.20  GAAS/URI-1.62.tar.gz
  ...
</pre>
<p>If the new version of URI requires any new prerequisites, those will be in the repository too. Now when you install &quot;My::App&quot;, you'll get version 1.62 of URI.</p> <h2>WORKING WITH STACKS</h2>
<p>So far in this tutorial, we've treated the repository as a singular resource. For example, when we upgraded URI in the last section, it impacted every person and every application that might have been using the repository. But this kind of broad impact is undesirable. You would prefer to make those kinds of changes in isolation and test them before forcing everyone else to upgrade. This is what stacks are designed for.</p> <h3>What is a stack</h3>
<p>All CPAN-like repositories have an index which maps the latest version of each package to the archive that contains it. Usually, there is only one such index per repository. But with Pinto, there can be many indexes. Each of these indexes is called a &quot;stack&quot;. This allows you to create different stacks of dependencies within a single repository. So you could have a &quot;development&quot; stack and a &quot;production&quot; stack. Whenever you add a distribution or upgrade a prerequisite, it only affects one stack.</p> <h3>The default stack</h3>
<p>Before getting into the gory details, you first need to know about the default stack. For most operations, the name of the stack is an optional parameter. So if you do not specify a stack explicitly, then the operation is applied to whichever stack is marked as the default.</p>
<p>In any repository, there is never more than one default stack. When we created this repository, the &quot;master&quot; stack was marked as the default. You can also change the default stack or change the name of a stack, but we won't go into that here. See the default command to learn more about that.</p>
<p>Just remember that &quot;master&quot; is the name of the stack that was created when the repository was first initialized.</p> <h3>Creating a stack</h3>
<p>Suppose your repository contains version 1.60 of URI, but version 1.62 has been released to the CPAN, just like in the earlier section. You want to try upgrading, but this time you're going to do it on a separate stack.</p>
<p>Thus far, everything you've added or pulled into the repository has gone onto the &quot;master&quot; stack. You could create an entirely new stack, but the &quot;master&quot; stack already has the prerequisites for My-App, so we're just going to make a clone using the copy command:</p>

<pre>  pinto --root ~/repo copy master uri_upgrade
</pre>
<p>This creates a new stack called &quot;uri_upgrade&quot;. If you want to see the contents of that stack, just use the list command with the &quot;--stack&quot; option:</p>

<pre>  pinto --root ~/repo list --stack uri_upgrade
</pre>
<p>The listing should be identical to the &quot;master&quot; stack:</p>

<pre>  rl  My::App                         1.0  JEFF/My-App-1.0.tar.gz
  rf  URI                            1.60  GAAS/URI-1.60.tar.gz
  ...
</pre> <h3>Upgrading a stack</h3>
<p>Now that you've got a separate stack, you can try upgrading URI. Just as before, you'll use the pull command. But this time, you'll tell Pinto that you want the packages to be pulled onto the &quot;uri_upgrade&quot; stack:</p>

<pre>  pinto --root ~/repo pull --stack uri_upgrade URI~1.62
</pre>
<p>Now lets compare the &quot;master&quot; and &quot;uri_upgrade&quot; stacks using the diff command:</p>

<pre>  pinto --root ~/repo diff master uri_upgrade
  +rf URI                                              1.62 GAAS/URI-1.62.tar.gz
  +rf URI::Escape                                      3.31 GAAS/URI-1.62.tar.gz
  +rf URI::Heuristic                                   4.20 GAAS/URI-1.62.tar.gz
  ...
  -rf URI                                              1.60 GAAS/URI-1.60.tar.gz
  -rf URI::Escape                                      3.31 GAAS/URI-1.60.tar.gz
  -rf URI::Heuristic                                   4.20 GAAS/URI-1.60.tar.gz
</pre>
<p>The output is similar to the <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) command. Records starting with a &quot;+&quot; were added and those starting with a &quot;-&quot; have been removed.</p> <h3>Installing from a stack</h3>
<p>With URI upgraded on the &quot;uri_upgrade&quot; stack, you can now try building and testing our application. All you have to do is run the install command and point to the right stack:</p>

<pre>  pinto --root ~/repo install --stack uri_upgrade My::App
</pre>
<p>This will build My::App using only the prerequisites that are on the &quot;uri_upgrade&quot; stack. If the tests pass, then you can confidently upgrade URI on the &quot;dev&quot; stack as well.</p>
<p>As mentioned earlier, you can also use cpanm to install modules from your repository. But when installing from a stack other than the default, you must append &quot;stacks/stack_name&quot; to the URI. For example:</p>

<pre>  cpanm --mirror file:///home/jeff/repo/stacks/uri_upgrade --mirror-only My::App
</pre> <h2>USING PINS</h2>
<p>In the last section, we used a stack to experiment with upgrading a dependency. Fortunately, all the tests passed. But what if the tests didn't pass? If the problem lies within My-App and you can quickly correct it, you might just modify your code, release version 2.0 of My-App, and then proceed to upgrade URI on the &quot;master&quot; stack.</p>
<p>But if the issue is a bug in URI or it will take a long time to fix My-App, then you have a real problem. You don't want someone else to upgrade URI, nor do you want it to be upgraded inadvertently to satisfy some other prerequisite that My-App may have. Until the bug is fixed (in either URI or My-App) you need to prevent URI from being upgraded. This is what pins are for.</p> <h3>Pinning a package</h3>
<p>When you pin a package, that version of the package is forced to stay in a stack. Any attempt to upgrade it (either directly or via another prerequisite) will fail. To pin a package, use the pin command like this:</p>

<pre>  pinto --root ~/repo pin URI
</pre>
<p>If you look at the listing for the &quot;master&quot; stack again, you'll see something like this:</p>

<pre>  ...
  rl  My::App                         1.0  JEFF/My-App-1.0.tar.gz
  rf! URI                            1.60  GAAS/URI-1.60.tar.gz
  rf! URI::Escape                    3.31  GAAS/URI-1.60.tar.gz
  ...
</pre>
<p>The &quot;!&quot; near the beginning of the line indicates the package has been pinned. Notice every package in the <i>URI-1.60.tar.gz</i> distribution has been pinned, so it is impossible to partially upgrade a distribution (this situation could happen when a package moves into a different distribution).</p> <h3>Unpinning a packages</h3>
<p>After a while, suppose you fix the problem in My-App or a new version of URI is released that fixes the bug. When that happens, you can unpin URI from the stack using the unpin command:</p>

<pre>  pinto --root ~/repo unpin URI
</pre>
<p>At this point you're free to upgrade URI to the latest version whenever you're ready. Just as with pinning, when you unpin a package, it unpins every other package it that distribution as well.</p> <h2>USING PINS AND STACKS TOGETHER</h2>
<p>Pins and stacks are used together to help manage change during the development cycle. For example, you could create a stack called &quot;prod&quot; that contains your known-good dependencies. Likewise, you could create a stack called &quot;dev&quot; that contains experimental dependencies for your next release. Initially, the &quot;dev&quot; stack is just a copy of the &quot;prod&quot; stack.</p>
<p>As development proceeds, you may upgrade or add several packages on the &quot;dev&quot; stack. If an upgraded package breaks your application, then you'll place a pin in that package on the &quot;prod&quot; stack to signal that it shouldn't be upgraded.</p> <h3>Pins and Patches</h3>
<p>Sometimes you may find that a new version of a CPAN distribution has a bug but the author is unable or unwilling to fix it (at least not before your next release is due). In that situation, you may elect to make a local patch of the CPAN distribution.</p>
<p>So suppose that you forked the code for URI and made a local version of the distribution called <i>URI-1.60_PATCHED.tar.gz</i>. You can add it to your repository using the add command:</p>

<pre>  pinto --root ~/repo add path/to/URI-1.60_PATCHED.tar.gz
</pre>
<p>In this situation, it is wise to pin the package as well, since you do not want it to be updated until you are sure that the new release includes your patch or the author has fixed the bug by other means.</p>

<pre>  pinto --root ~/repo pin URI
</pre>
<p>When the author of URI releases version 1.62 with your patch, you'll want to try it before deciding to unpin from your locally patched version. Just as before, this can be done by cloning the stack with the copy command. Let's call it the &quot;trial&quot; stack this time:</p>

<pre> pinto --root ~/repo copy master trial
</pre>
<p>But before you can update URI on the &quot;trial&quot; stack, you'll have to unpin it there:</p>

<pre>  pinto --root ~/repo unpin --stack trial URI
</pre>
<p>Now you can proceed to update URI on the stack and try building &quot;My::App&quot; like this:</p>

<pre>  pinto --root ~/repo update --stack trial URI
  pinto --root ~/repo install --stack trial My::App
</pre>
<p>If all the tests pass, then you can merge the changes back to the &quot;master&quot; stack:</p>

<pre>  pinto --root ~/repo merge trial master
</pre> <h3>Reviewing Past Changes</h3>
<p>As you've noticed by now, each command that changes the state of a stack requires a log message to describe it. You can review those messages using the log command:</p>

<pre>  pinto --root ~/repo log
</pre>
<p>That should display something like this:</p>

<pre>  revision 4a62d7ce-245c-45d4-89f8-987080a90112
  Date: Mar 15, 2013 1:58:05 PM
  User: jeff
       Pin GAAS/URI-1.59.tar.gz
       Pinning URI because it is not causes our foo.t script to fail
  revision 4a62d7ce-245c-45d4-89f8-987080a90112
  Date: Mar 15, 2013 1:58:05 PM
  User: jeff
       Pull GAAS/URI-1.59.tar.gz
       URI is required for HTTP support in our application
  ...
</pre>
<p>The header for each message shows who made the change and when it happened. It also has a unique identifier similar to Git's SHA-1 digests. You can use these identifiers to see the diffs between different revisions or to reset the stack back to a prior revision [NB: this feature is not actually implemented yet].</p> <h2>CONCLUSION</h2>
<p>In this tutorial, you've seen the basic pinto commands for pulling dependencies into the repository, and adding your own distributions to the repository. You've also seen how to use stacks and pins to manage your dependencies in the face of some common development obstacles.</p>
<p>Each command has several options that were not discussed in this tutorial, and there are some commands that were not mentioned here at all. So you are encouraged to explore the manual pages for each command and learn more.</p> <h2>SEE ALSO</h2>
<p>Pinto::Manual::QuickStart</p>
<p>Pinto::Manual::Installing</p>
<p>Pinto (the library)</p>
<p>pinto (the application)</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
