---
title: "Minilla::Tutorial(3)"
name: "minilla-tutorial"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minilla-tutorial/"
description: "Minilla::Tutorial – Tutorial document for Minilla"
---

<p>Minilla::Tutorial – Tutorial document for Minilla</p> <h2>The Minilla workflow</h2> <h3>Installing</h3>
<pre>    &gt; cpanm --with-recommends Minilla
</pre>
<p>You can install Minilla from CPAN.</p>
<p>Unlike dzil, you don't need to do any setup. Minilla aggregates user name and e-mail address from your &quot;~/.gitconfig&quot; (You already set, isn't it?)</p> <h3>Making new distribution</h3>
<p>Now it's time to make a new distribution.</p>

<pre>    &gt; minil new Dist-Name
    &gt; cd Dist-Name/
</pre>
<p>At this point, you will have a really simple Dist-Name directory that contains your module file with as minimum boilerplate as possible.</p>
<p>minil done &quot;git init&quot; and &quot;git add .&quot;. You need to commit it ASAP.</p>

<pre>    &gt; git commit -m 'initial import'
</pre>
<p>Now start writing your code, edit the docs, tests and manage CPAN dependencies with cpanfile.</p>

<pre>    &gt; $EDITOR lib/Dist/Name.pm t/dist-name.t cpanfile
</pre> <h3>Making the first release</h3>
<p>When you get confident and it's about time to ship to CPAN, use the test and release command. Before doing so, make sure your git directory is not dirty i.e. all changes are committed.</p>

<pre>    &gt; git commit -a -m &quot;Done initial version&quot;
</pre>
<p>Minilla assumes you have a git remote setup so that you can push all your changes to. I recommend you to use either hub gem or App::ph to create a new github repository.</p>

<pre>    # Use hub rubygem
    &gt; hub create
    # Use App::ph
    &gt; ph import
</pre>
<p>Alternatively, if you prefer to use GitLab you can create a project in their web interface and follow the instructions it provides to <i>Push an existing Git repository</i>.</p>
<p>Now, make sure you have Changes file ready and have a new entry under &quot;{{$NEXT}}&quot;, which will be expanded to the next version of your module.</p>

<pre>    &gt; $EDITOR Changes
    &gt; minil test
</pre>
<p>Before you proceed to release step, please ensure the &quot;~/.pause&quot; file is configured correctly because Minilla uses CPAN::Uploader to upload your distribution to CPAN. You can specify the location of PAUSE configuration file on <i>minil.toml</i> if you want to. See &quot;CONFIGURATION&quot; in Minilla for further information.</p>

<pre>    &gt; minil release
</pre>
<p>And your first release is done. The release is tagged on git and all the changes automatically made are committed to git as well.</p>
<p>If this is your first conversion to Minilla and want to make sure you're not going to mess CPAN with a bad archive when something goes wrong, you can run the release command with FAKE_RELEASE environment variable. This will run all the other release process, except the UploadToCPAN step.</p>

<pre>    &gt; FAKE_RELEASE=1 minil release
</pre>
<p>Wait for PAUSE processing it and your module showing up on MetaCPAN in a few minutes. Congratulations!</p> <h3>Making a maintenance release</h3>
<p>You have new features, bugs, pull requests and get ready to make a next version of your module. Great, making a new release is equally easy.</p>
<p>First, make sure all your code has been committed to git and there's no dirty files in the working directory.</p>
<p>Then make sure to edit Changes file and contain entries for the next release under &quot;{{$NEXT}}&quot;. You don't need to commit the change to the <i>Changes</i> file, yet.</p>
<p>Now, make a release!</p>

<pre>    &gt; minil test
    &gt; minil release
</pre>
<p>The release command will automatically bump the version for you - if you have 0.10, the next version will be 0.11 by default, but you will be prompted to confirm that version in case you need a major bump.</p>
<p>You can annotate any lines for which you would like the automatic version bump to be skipped by appending, `# No BumpVersion`.</p>
<p>This will update &quot;Changes&quot;, &quot;META.json&quot; and bump $VERSION in your main module. These changes made by Minilla will be automatically committed, tagged and pushed to the remote.</p> <h2>MIGRATING</h2>
<p>This section describes how to migrate your current authoring process to Minilla.</p> <h3>Migrate by &quot;minil migrate&quot;</h3>
<p>You just type &quot;minil migrate&quot;.</p>
<p>It can migrate your distribution automatically. If you can't do it, please report to Github issues &lt;https://github.com/tokuhirom/Minilla/issues&gt;.</p> <h3>Manually migrating from other build tools</h3>
<p><i>Module Dependencies to cpanfile</i></p>
<p>First, move the prereq declaration from Makefile.PL or Build.PL to cpanfile.</p>
<p>The easiest way to convert existing dependencies to cpanfile is to use the command line tool mymeta-cpanfile, which is installed with Module::CPANfile. Run the configuration with Makefile.PL for the one last time, then run the mymeta-cpanfile command:</p>

<pre>    &gt; perl Makefile.PL
    &gt; mymeta-cpanfile --no-configure
    requires 'DBI', '1.000';
    on test =&gt; sub {
        requires 'Test::More', '0.86';
    }
    ...
</pre>
<p>You can redirect the output to cpanfile if you like. It is important to pass --no-configure option here, since otherwise modules like ExtUtils::MakeMaker will be included. It is not required with Minilla setup, since Minilla knows which configuration tool (installer) to use and include them in META files upon the releases. You can leave that out from the cpanfile.</p>
<p>If you decide to manually construct new cpanfile, the format is mostly compatible to Module::Install's requirement DSL.</p>

<pre>    # Makefile.PL
    test_requires 'Test::More', 0.90;
    requires 'Plack', '1.000';
</pre>
<p>becomes:</p>

<pre>    # cpanfile
    test_requires 'Test::More', 0.90;
    requires 'Plack', '1.000';
</pre>
<p>which is exactly the same. If you use Module::Build or ExtUtils::MakeMaker, that will be more manual process, but basically the same thing. See cpanfile for the available syntax.</p>
<p><i>Remove boilerplate</i></p>
<p>Next, remove unnecessary boilerplate files.</p>

<pre>    &gt; git rm {Makefile,Build}.PL MANIFEST MANIFEST.SKIP README .shipit
</pre>
<p><i>Edit configurations</i></p>
<p>Edit .gitignore and add the following lines:</p>

<pre>    /Dist-Name-*
    /.build
    !META.json
</pre>
<p>You're almost done, and your directory will look like:</p>

<pre>    cpanfile
    lib/Dist/Name.pm
    t/...
</pre>
<p>&quot;git add&quot; the newly created files and commit it.</p>
<p><i>Make a new build</i></p>
<p>Now you're ready to make the first build.</p>

<pre>    &gt; minil build
</pre>
<p>and if it was successful, you get a build in a directory called &quot;Dist-Name-v0.1.0&quot; under your current directory. They can be later removed with &quot;minil clean&quot; command.</p>
<p>Also, new &quot;Build.PL&quot;, &quot;META.json&quot; and &quot;README.md&quot; are added in your working directory for git-friendliness. &quot;git add&quot; them and commit it.</p>

<pre>   &gt; git add Build.PL META.json README.md &amp;&amp; git commit -m &quot;git stuff&quot;
</pre>
<p>Now you're ready to roll a new release with Minilla. Before doing so, convert your &quot;Changes&quot; file format a little bit, and make sure you have a following header in the top:</p>

<pre>  {{$NEXT}}
    - Change log entry for the next version
</pre>
<p>The &quot;{{$NEXT}}&quot; is a template variable that gets replaced with the version and date string, when you make a next release. This is almost the <i>only</i> change you're required to make in your code base.</p>
<p>Now, run the release command:</p>

<pre>    &gt; minil release
</pre>
<p>to make a new release, in the same way described above for a new Minilla setup. You can set &quot;FAKE_RELEASE&quot; environment variable if this is your first conversion and want to double check what happens, before uploading to CPAN.</p>
<p>When this is not your first release, the version number gets automatically bumped by Minilla, but you will be prompted if that is exactly the version you want, and if you want a major version up, you can specify to do so.</p> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno</p>
<p>Tatsuhiko Miyagawa (Most of documents are taken from Dist::Milla::Tutorial!)</p> <h2>SEE ALSO</h2>
<p>Minilla, Dist::Milla::Tutorial</p>
