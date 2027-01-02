---
title: "Minilla::CLI::Release(3)"
name: "minilla-cli-release"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minilla-cli-release/"
description: "Minilla::CLI::Release – Release the module to CPAN!"
---

<p>Minilla::CLI::Release – Release the module to CPAN!</p> <h2>SYNOPSIS</h2>
<pre><code>    % minil release
        --no-test         Do not run test scripts
        --trial           Trial release
        --dry-run         Dry run mode
        --pause-config    Path to a CPAN::Uploader configuration file</code></pre><h2>DESCRIPTION</h2>
<p>This sub-command release the module to CPAN.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>FAKE_RELEASE</dt> 
<dd> <pre>    &gt; FAKE_RELEASE=1 minil release
    </pre> <p>If this is your first conversion to Minilla and want to make sure you're not going to mess CPAN with a bad archive when something goes wrong, you can run the release command with FAKE_RELEASE environment variable. This will run all the other release process, except the UploadToCPAN step.</p> <p>Note, this runs &quot;git tag&quot; and &quot;git push&quot;.</p> </dd>
</dl>
