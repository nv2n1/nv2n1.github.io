---
title: "envdot(1)"
name: "envdot"
section: "1"
letter: "e"
url: "/docs/linux/man/1-envdot/"
description: "envdot – Read .env file and turn its content into environment variables for different shells."
---

<p>envdot – Read .env file and turn its content into environment variables for different shells.</p> <h2>VERSION</h2>
<p>version 0.022</p> <h2>SYNOPSIS</h2>
<p>envdot [options]</p><pre><code>    eval `envdot`</code></pre><p>Options: --help --man --version --export --no-export --shell -s --dotenv -e</p><h3>CLI interface without dependencies</h3><p>The envdot command is also available as a self contained executable. You can download it and run it as it is without additional installation of CPAN packages. Of course, you still need Perl, but Perl comes with any normal Linux installation.</p><p>This can be convenient if you want to, for instance, include envdot in a docker container build.</p><pre><code>    curl -LSs -o envdot https://raw.githubusercontent.com/mikkoi/env-dot/main/envdot.self-contained
    chmod +x ./envdot</code></pre><h2>DESCRIPTION</h2>
<p><b>envdot</b> reads your <i>.env</i> file and converts it into environment variable commands suitable for different shells (shell families): <b>sh</b>, <b>csh</b> and <b>fish</b>.</p>
<p><i>.env</i> files can be written in different flavors. <b>envdot</b> supports the often used <b>sh</b> compatible flavor and the <b>docker</b> flavor which are not compatible with each other.</p>
<p>If you have several <i>.env</i> files, you can read them in at one go with the help of the environment variable <b>ENVDOT_FILEPATHS</b>. Separate the full paths with '<b>:</b>' character.</p>
<p>Env::Dot will load the files in the <b>reverse order</b>, starting from the last. This is the same ordering as used in <b>PATH</b> variable: the first overrules the following ones, that is, when reading from the last path to the first path, if same variable is present in more than one file, the later one replaces the one already read.</p>
<p>If you have set the variable ENVDOT_FILEPATHS, then <b>envdot</b> will use that. Otherwise, it uses the command line parameter. If no parameter, then default value is used. Default is the file <i>.env</i> in the current directory.</p> <h2>NAME</h2>
<p>envdot - Read .env file and turn its content into environment variables for different shells.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the version and exits.</dd> 
<dt><b>--export</b>, <b>--no-export</b></dt> 
<dd>Write commands to set variables for local shell or for exporting them. You usually want to export the variables to all subsequent programs and subshells, i.e. make them into <i>environment variables</i>. <p>Default: export</p> </dd> 
<dt><b>-s</b>, <b>--shell</b></dt> 
<dd>Which shell (family) are you using? Supported: sh, csh, fish. <p>Default: sh</p> </dd> 
<dt><b>-e</b>, <b>--dotenv</b></dt> 
<dd>Path to <i>.env</i> file. <p>Default: current directory <i>.env</i></p> </dd>
</dl> <h2>EXAMPLES</h2>
<pre>    eval `envdot --no-export --shell csh`
    eval `envdot --dotenv subdir/.env`
    ENVDOT_FILEPATHS='../.env:subdir/.env:.env' eval `envdot`
</pre> <h2>DEPENDENCIES</h2>
<p>No external dependencies outside Perl's standard distribution.</p> <h2>SEE ALSO</h2>
<p>Env::Assert will verify that you certainly have those environmental variables you need. It also has an executable which can, for example, perform the check in the beginning of a <b>docker</b> container run.</p>
<p>Dotenv and ENV::Util &lt;https://metacpan.org/pod/ENV::Util&gt; are packages which also implement functionality to use <i>.env</i> files in Perl.</p>
<p>Config::ENV and Config::Layered::Source::ENV provide other means to configure application with the help of environment variables.</p>
<p>shdotenv &lt;https://github.com/ko1nksm/shdotenv&gt; is a project to provide dotenv for shells with support for POSIX-compliant and multiple .env file syntax.</p> <h2>AUTHOR</h2>
<p>Mikko Koivunalho &lt;mikkoi@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Mikko Koivunalho.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
