---
title: "Minilla::CLI::Migrate(3)"
name: "minilla-cli-migrate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minilla-cli-migrate/"
description: "Minilla::CLI::Migrate – Migrate existed distribution repo"
---

<p>Minilla::CLI::Migrate – Migrate existed distribution repo</p> <h2>SYNOPSIS</h2>
<pre><code>    % minil migrate</code></pre><h2>DESCRIPTION</h2>
<p>This sub-command migrate existed distribution repository to minil ready repository.</p> <h2>HOW IT WORKS</h2>
<p>This module runs script like following shell script.</p>

<pre>    # Generate META.json from Module::Build or EU::MM
    perl Build.PL
    # Create cpanfile from META.json
    mymeta-cpanfile &gt; cpanfile
    # MANIFEST, MANIFEST.SKIP is no longer needed.
    git rm MANIFEST MANIFEST.SKIP
    # generate META.json
    minil build
    git add -f META.json
    # remove META.json from ignored file list
    perl -i -pe 's!^META.json\n$!!' .gitignore
    echo '.build/' &gt;&gt; .gitignore
    # remove .shipit if it's exists.
    if [ -f '.shipit' ]; then git rm .shipit; fi
    # add things
    git add .
</pre>
