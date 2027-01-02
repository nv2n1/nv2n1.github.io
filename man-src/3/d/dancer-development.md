---
title: "Dancer::Development(3)"
name: "dancer-development"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-development/"
description: "Dancer::Development – guide for developers interested in contributing"
---

<p>Dancer::Development – guide for developers interested in contributing</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This guide has been written to help anyone interested in contributing to the development of Dancer.</p>
<p>First of all - thank you for your interest in the project! It's the community of helpful contributors who've helped Dancer experience phenomenal growth to get to where it is today.</p>
<p>Please read this guide before contributing to Dancer, to avoid wasted effort and maximizing the chances of your contributions being used.</p> <h2>WAYS TO CONTRIBUTE</h2>
<p>There are many ways to contribute to the project. Dancer is a young yet active project and any kind of help is very much appreciated!</p> <h3>Publicity</h3>
<p>You don't have to start by hacking the code, spreading the word is very valuable as well!</p>
<p>If you have a blog, just feel free to speak about Dancer.</p>
<p>If you're a Twitter user, you can tweet about it with the hashtag &quot;#perl&quot; (and feel free to follow @PerlDancer for news and updates on Dancer!).</p>
<p>Of course, it doesn't have to be limited to blogs or Twitter. Feel free to spread the word in whatever way you consider fit and drop us a line on the Dancer user mailing list noted below.</p>
<p>Also, if you're using and enjoying Dancer, favorite us on MetaCPAN &lt;https://metacpan.org/pod/Dancer&gt;.</p> <h3>Mailing list / IRC community</h3>
<p>Subscribing to the mailing list and/or hanging out on our IRC channel and providing assistance to new users is incredibly valuable.</p>
<ul> <li>Mailing list: &lt;http://lists.preshweb.co.uk/mailman/listinfo/dancer-users&gt; to subscribe or view archives</li> <li>IRC: &quot;#dancer&quot; on &quot;irc.perl.org&quot;, or &lt;http://www.perldancer.org/irc&gt; for a quick web client.</li>
</ul> <h3>Documentation</h3>
<p>While we value documentation very much, it's difficult to keep it up-to-date. If you find a typo or an error in the documentation please do let us know - ideally by submitting a patch with your fix (see &quot;Patch Submission&quot;).</p> <h3>Contribute to CPAN Testers</h3>
<p>If you have access to perl on rare operating systems, please consider contributing tests. See &lt;http://wiki.cpantesters.org/wiki/TestDuringInstall&gt; for more information.</p> <h3>Code</h3>
<p>You can write extensions (plugins) for Dancer extending Dancer's core functionality or contribute to Dancer's core code, see &quot;Patch Submission&quot; below.</p> <h2>GENERAL DEVELOPMENT GUIDELINES</h2>
<p>This section lists high-level recommendations for developing Dancer, for more detailed guidelines, see &quot;Coding Guidelines&quot; below.</p> <h3>Quality Assurance</h3>
<p>Dancer should be able to install for all Perl versions since 5.8, on any platform for which Perl exists. We focus mainly on GNU/Linux (any distribution), *BSD and Windows (native and Cygwin).</p>
<p>We should avoid regressions as much as possible and keep backwards compatibility in mind when refactoring. Stable releases should not break functionality and new releases should provide an upgrade path and upgrade tips such as warning the user about deprecated functionality.</p> <h3>Quality Supervision</h3>
<p>We can measure our quality using the CPAN testers platform: &lt;http://www.cpantesters.org&gt;.</p>
<p>A good way to help the project is to find a failing build log on the CPAN testers: &lt;http://www.cpantesters.org/distro/D/Dancer.html&gt;</p>
<p>If you find a failing test report, feel free to report it as a GitHub issue: &lt;https://github.com/PerlDancer/Dancer/issues&gt;.</p> <h3>Reporting Bugs</h3>
<p>We prefer to have all our bug reports on GitHub, in the issues section: &lt;https://github.com/PerlDancer/Dancer/issues&gt;. It's possible though to report bugs on RT as well: &lt;https://rt.cpan.org/Dist/Display.html?Queue=Dancer&gt;</p>
<p>Please make sure the bug you're reporting does not yet exist. In doubt please ask on IRC.</p> <h3>Patch Submission</h3>
<p>The Dancer development team uses GitHub to collaborate. We greatly appreciate contributions submitted via GitHub, as it makes tracking these contributions and applying them much, much easier. This gives your contribution a much better chance of being integrated into Dancer quickly!</p>
<p>To help us achieve high-quality, stable releases, git-flow workflow is used to handle pull-requests, that means contributors must work on their &quot;devel&quot; branch rather than on their &quot;master&quot;. (Master should be touched only by the core dev team when preparing a release to CPAN; all ongoing development happens in branches which are merged to the &quot;devel&quot; branch.)</p>
<p>Here is the workflow for submitting a patch:</p>
<ul> <li>Fork the repository &lt;https://github.com/PerlDancer/Dancer&gt; (click &quot;Fork&quot;)</li> <li>Clone your fork to have a local copy using the following command:  <pre>    $ git clone git://github.com/myname/Dancer.git
    </pre> </li> <li>As a contributor, you should <b>always</b> work on the &quot;devel&quot; branch of your clone (&quot;master&quot; is used only for building releases).  <pre>    $ git remote add upstream https://github.com/PerlDancer/Dancer.git
    $ git fetch upstream
    $ git checkout -b devel upstream/devel
    </pre> <p>This will create a local branch in your clone named &quot;devel&quot; and that will track the official &quot;devel&quot; branch. That way, if you have more or less commits than the upstream repo, you'll be immediately notified by git.</p> </li> <li>You want to isolate all your commits in a <i>topic</i> branch, this will make the reviewing much easier for the core team and will allow you to continue working on your clone without worrying about different commits mixing together. <p>To do that, first create a local branch to build your pull request:</p>  <pre>    # you should be in devel here
    git checkout -b pr/$name
    </pre> <p>Now you have created a local branch named <i>pr/$name</i> where <i>$name</i><i></i> is the name you want (it should describe the purpose of the pull request you're preparing).</p> <p>In that branch, do all the commits you need (the more the better) and when done, push the branch to your fork:</p>  <pre>    # ... commits ...
    git push origin pr/$name
    </pre> <p>You are now ready to send a pull request.</p> </li> <li>Send a <i>pull request</i> via the GitHub interface. Make sure your pull request is based on the <i>pr/$name</i> branch you've just pushed, so that it incorporates the appropriate commits only. <p>It's also a good idea to summarize your work in a report sent to the users mailing list (see below), in order to make sure the team is aware of it.</p> <p>You could also notify the core team on IRC, on &quot;irc.perl.org&quot;, channel &quot;#dancer&quot; or &lt;http://www.perldancer.org/irc&gt;.</p> </li> <li>When the core team reviews your pull request, it will either accept (and then merge into <i>devel</i>) or refuse your request. <p>If it's refused, try to understand the reasons explained by the team for the denial. Most of the time, communicating with the core team is enough to understand what the mistake was. Above all, please don't be offended.</p> <p>If your pull-request is merged into <i>devel</i>, then all you have to do is to remove your local and remote <i>pr/$name</i> branch:</p>  <pre>    git checkout devel
    git branch -D pr/$name
    git push origin :pr/$name
    </pre> <p>And then, of course, you need to sync your local devel branch with the upstream:</p>  <pre>    git pull upstream devel
    git push origin devel
    </pre> <p>You're now ready to start working on a new pull request!</p> </li>
</ul> <h2>About the Release Cycle</h2>
<p>Since version 1.2, the team has decided to take a step further toward production concerns: Dancer now promises to provide an API-stable and feature frozen release, whose updates will only be about bugfixes and documentation updates.</p>
<p>After some discussion with the core-team members, it has been agreed that the 1.2xx release series will be the first of this kind, and will live as long as 1.3xx lives.</p>
<p>As soon as the last 1.3xx release is mature enough and the core team is happy with, it will be uploaded as the first version of the 1.4xx series, and 1.2xx will become obsolete.</p>
<p>This lets us evolve quickly in our main track (devel in GitHub will contain all the daily work we want to make 1.3xx better) but as well, it lets us assure maintainability for the 1.2 series, as we will probably have to fix a bug somewhere in 1.2 without merging with new stuff contained in the devel branch.</p>
<p>That's why a maintenance branch is added to the repo. To be very clear, this branch is named &quot;<i>frozen</i>&quot;, to reflect the idea that the source-code in this branch is not meant to evolve regarding features. It should only contains fixes for bug or documentation updates.</p>
<p>If you want to submit a pull-request to the frozen branch (that means 1.3xx is out and you've found a bug in 1.2xx) you need to base your work on the &quot;frozen&quot; branch. Use the same procedure explained before, but with the &quot;frozen&quot; branch.</p> <h2>RESOURCES FOR DEVELOPERS</h2> <h3>Mailing Lists</h3>
<p>A mailing list is available here: &lt;http://lists.preshweb.co.uk/mailman/listinfo/dancer-users&gt;</p> <h3>IRC Channels</h3>
<p>You can reach the development team on irc.perl.org, channel #dancer or via a web chat interface at &lt;http://www.perldancer.org/irc&gt;. We're always happy to hear from users and contributors.</p> <h3>Repositories</h3>
<p>The official repository is hosted on GitHub at the following location: &lt;https://github.com/PerlDancer/Dancer&gt;.</p>
<p>Official developers have write access to this repository, contributors are invited to fork it if they want to submit patches, as explained in the <i>Patch submission</i> section.</p>
<p>The repository layout is organized as follows:</p>
<ul> <li>&quot;master&quot; <p>This branch is dedicated to prepare CPAN releases. We push to that branch only for packaging a new release. Every CPAN version are made from this branch.</p> </li> <li>&quot;devel&quot; <p>This is the development branch. New features are pushed here, and will be merged to master when the next release is being prepared.</p> </li>
</ul>
<p><i>Working with the devel branch</i></p>
<p>The distribution is managed with Dist::Zilla. This means than many of the usual files you might expect are not in the repository, but are generated at release time.</p>
<p>However, you can run tests directly using the 'prove' tool:</p>

<pre>    $ prove -l
    $ prove -lv t/some_test_file.t
    $ prove -lvr t/
</pre>
<p>In most cases, 'prove' is entirely sufficient for you to test any patches you have.</p>
<p>You may need to satisfy some dependencies. The easiest way to satisfy dependencies is to install the last release -- this is available at &lt;https://metacpan.org/release/Dancer&gt;.</p>
<p>If you use cpanminus, you can do it without downloading the tarball first:</p>

<pre>    $ cpanm --reinstall --installdeps --with-recommends Dancer
</pre>
<p>Dist::Zilla is a very powerful authoring tool, but requires a number of author-specific plugins. If you would like to use it for contributing, install it from CPAN, then run one of the following commands, depending on your CPAN client:</p>

<pre>    # with cpanminus
    $ dzil authordeps --missing | cpanm
    # with  cpan
    $ cpan `dzil authordeps --missing`
</pre>
<p>You should then also install any additional requirements not needed by the dzil build but may be needed by tests or other development:</p>

<pre>    # with cpanminus
    $ dzil listdeps --author --missing | cpanm
    # or just plain cpan...
    $ cpan `dzil listdeps --author --missing`
</pre>
<p>You can also do this via cpanm directly:</p>

<pre>    $ cpanm --reinstall --installdeps --with-develop --with-recommends Dancer
</pre>
<p>Once installed, here are some dzil commands you might try:</p>
<dl> 
<dt>$ dzil build</dt> 
<dd>Build the code as it would appears on the final release. The tarball of the new distribution will be present in the root directory of the repository, and a called &quot;build/&lt;this_branch&quot;&gt;, where <i>this_branch</i> is the current working branch, will also have the product of the dzillification of the code.</dd> 
<dt>$ dzil test</dt> 
<dd>Run all tests in <i>/t</i> against the built code.</dd> 
<dt>$ dzil xtest</dt> 
<dd>Run the author tests (in <i>/xt</i>) against the built code.</dd> 
<dt>$ dzil listdeps --json</dt> 
<dd>List all the dependencies, in JSON.</dd> 
<dt>$ dzil build --notgz</dt> 
<dd>Build the code, but don't generate the tarball.</dd>
</dl>
<p><i>This Is Complicated. Is There an Easier Way?</i></p>
<p>Actually, yes there is. You can also branch out directly from the <b>master</b> branch, which corresponds to the code is generated by Dist::Zilla and what is uploaded to CPAN. It won't contain any of the changes brought to the codebase since the last CPAN release, but for a small patch that shouldn't be a problem.</p> <h2>CODING GUIDELINES</h2>
<p>This section describes standards and requirements for coding. For more broad guidelines, see &quot;GENERAL DEVELOPMENT GUIDELINES&quot; above.</p> <h3>About Dependencies</h3>
<p>Dancer is intended to be a micro-framework. That means among other things that it should remain lightweight. For this reason we try very hard to keep the dependencies as low as possible. On the other hand, we don't want to reinvent the wheel either.</p>
<p>We not likely to accept a new dependency to the core unless there is a very good reason.</p>
<p>If a patch provides a new feature that depends on a module, the solution is to perform a dynamic loading. Dancer has a class dedicated to that job: Dancer::ModuleLoader. Here is an example of how to use it:</p>

<pre>    package Dancer::Some::Thing;
    use Carp;
    sub init {
        Dancer::ModuleLoader-&gt;load('Some::Deps')
            or croak &quot;the feature provided by Dancer::Some::Thing needs Some::Deps&quot;;
    }
</pre>
<p>That way, an optional feature doesn't block Dancer from being installed since the dependency check is performed at runtime.</p> <h3>Perltidy</h3> <h3>Tests</h3> <h2>RELEASING</h2> <h3>Public Releases</h3>
<p>Public and stable releases are those without an underline ('_') in the version number. The latest stable release can be downloaded from CPAN and github.com.</p> <h3>Developer Releases</h3>
<p>Developer releases are those which include an underline ('_') in the version number. Whenever the devel branch has been merged into the master branch, the CPAN release built must be a developer version (the version number contains a '_').</p>
<p>Before a new release is made, the uploaders must wait for the CPAN testers reports. This is done to make sure the new merge doesn't bring regressions.</p> <h3>Roadmap</h3>
<p>For current information on Dancer's plans for the future, see the file TODO at &lt;https://github.com/PerlDancer/Dancer/blob/master/TODO&gt;.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
