---
title: "Env::Dot(3)"
name: "env-dot"
section: "3"
letter: "e"
url: "/docs/linux/man/3-env-dot/"
description: "Env::Dot – Read environment variables from .env file"
---

<p>Env::Dot – Read environment variables from .env file</p> <h2>VERSION</h2>
<p>version 0.022</p>  <h2>DESCRIPTION</h2>
<p>More flexibility in how you manage and use your <i>.env</i> file.</p> <h2>STATUS</h2>
<p>This module is currently being developed so changes in the API are possible, though not likely.</p>

<pre>    # If your dotenv file is `.env`:
    use Env::Dot;
    # or
    use Env::Dot 'read';
    print $ENV{'VAR_DEFINED_IN_DOTENV_FILE'};
    # If you have a dotenv file in a different filepath:
    use Env::Dot read =&gt; {
        dotenv_file =&gt; '/other/path/my_environment.env',
    };
    # When you absolutely require `.env` file:
    use Env::Dot read =&gt; {
        required =&gt; 1,
    };
</pre>
<p><b>Attn. Existing environment variables always take precedence to dotenv variables!</b> A dotenv variable (variable from a file) does not overwrite an existing environment variable. This is by design because a dotenv file is to augment the environment, not to replace it.</p>
<p>This means that you can override a variable in `.env` file by creating its counterpart in the environment. For instance:</p>

<pre>    unset VAR
    echo &quot;VAR='Good value'&quot; &gt;&gt; .env
    perl -e 'use Env::Dot; print &quot;VAR:$ENV{VAR}\n&quot;;'
    # VAR:Good value
    VAR='Better value'; export VAR
    perl -e 'use Env::Dot; print &quot;VAR:$ENV{VAR}\n&quot;;'
    # VAR:Better value
</pre> <h3>Features</h3>
<dl> 
<dt>If no <b>.env</b> file is present, then do nothing</dt> 
<dd>By default, Env::Dot will do nothing if there is no <b>.env</b> file. You can also configure Env::Dot to break execution, if there is no `.env` file in the current working directory.  <pre>    use Env::Dot read =&gt; {
        required =&gt; 1,
    };
    </pre> </dd> 
<dt>Specify other dotenv files with path</dt> 
<dd>If your <b>.env</b> file is located in another path, not the current working directory, you can use the environment variable <b>ENVDOT_FILEPATHS</b> to tell where your dotenv file is located. You can specify several file paths; just separate them by <b>:</b>. Env::Dot will load the files in the <b>reverse order</b>, starting from the last. This is the same ordering as used in <b>PATH</b> variable: the first overrules the following ones, that is, when reading from the last path to the first path, if same variable is present in more than one file, the later one replaces the one already read. <p>Attn. If you are using Windows, separate the paths by <b>;</b>!</p> <p>For example, if you have the following directory structure:</p>  <pre>    project-root
    | .env
    + - sub-project
      | .env
    </pre> <p>and you specify <b>ENVDOT_FILEPATHS=project-root/sub-project/.env:project-root/.env</b>, then the variables in file <b>project-root/.env</b> will get replaced by the more specific variables in <b>project-root/sub-project/.env</b>.</p> <p>In Windows, this would be <b>ENVDOT_FILEPATHS=project-root\sub-project\.env;project-root\.env</b></p> <p>N.B. The ordering has changed in version 0.0.9.</p> </dd> 
<dt>Support different types of .env files</dt> 
<dd>Unix Shell <i>source</i> command compatible dotenv files use double or single quotation marks (<b>&quot;</b> or <b>'</b>) to define a variable which has spaces. But, for instance, Docker compatible <i>.env</i> files do not use quotation marks. The variable's value begins with <b>=</b> sign and ends with linefeed. <p>You can specify in the dotenv file itself - by using meta commands - which type of file it is.</p> </dd> 
<dt>Use executable <b>envdot</b> to bring the variables into your shell</dt> 
<dd>The executable is distributed together with Env::Dot package. It is in the directory <i>script</i>. <p>The executable <i>script/envdot</i> is not Windows compatible!</p> <p>A Windows (MS Command and Powershell compatible) version, <i>script\envdot.bat</i>, is possible in a future release. Please contact the author if you are interested in it.</p>  <pre>    eval &quot;$(envdot)&quot;
    </pre> <p>N.B. If your <b>.env</b> file(s) contain variables which need interpolating, for example, to combine their value from other variables or execute a command to produce their value, you have to use the <b>envdot</b> program. <b>Env::Dot</b> does not do any interpolating. It cannot because that would involve running the variable in the shell context.</p> </dd>
</dl> <h3>DotEnv File Meta Commands</h3>
<p>The <b>var:</b> commands affect only the subsequent variable definition. If there is another <b>envdot</b> command, the second overwrites the first and default values are applied again.</p>
<dl> 
<dt>read:from_parent</dt> 
<dd>By setting this option to <b>true</b>, <b>Env::Dot</b> or <b>envdot</b> command will search for <i>.env</i> files in the file system tree upwards. It will load the first <i>.env</i> file it finds from the current directory upwards to root. <p>Using <b>read:from_parent</b> will only find and read one <b>.env</b> file in a parent directory. If you want to chain the <b>.env</b> files, they all must set <b>read:from_parent</b> - except the top one.</p> <p>This functionality can be useful in situations where you have parallel projects which share common environment variables in one <i>.env</i> file in a parent directory.</p> <p>If there is no parent <i>.env</i> file, Env::Dot will break execution and give an error.</p> <p>By default this setting is off.</p> </dd> 
<dt>read:allow_missing_parent</dt> 
<dd>When using option <b>read:from_parent</b>, if the parent <i>.env</i> file does not exist, by default Env::Dot will emit an error and break execution. In some situations, it might be normal that a parent <i>.env</i> file could be missing. Turn on option <b>read:allow_missing_parent</b> if you do not want an error in that case. <p>By default this setting is off.</p> </dd> 
<dt>file:type</dt> 
<dd>Changes how <b>Env::Dot</b> reads lines below from this commands. Default is:  <pre>    # envdot (file:type=shell)
    VAR=&quot;value&quot;
    </pre> <p>Other possible value of <b>file:type</b> is:</p>  <pre>    # envdot (file:type=plain)
    VAR=My var value
    </pre> </dd> 
<dt>var:allow_interpolate</dt> 
<dd>By default, when writing variable definitions for the shell, every variable is treated as static and surrounded with single quotation marks <b>'</b> in Unix shell which means shell will read the variable content as is. By setting this to <b>1</b> or <b>true</b>, you allow shell to interpolate. This meta command is only useful when running <b>envdot</b> command to create variable definitions for <b>eval</b> command to read.  <pre>    # envdot (var:allow_interpolate)
    DYNAMIC_VAR=&quot;$(pwd)/${ANOTHER_VAR}&quot;
    </pre> </dd>
</dl> <h2>DEPENDENCIES</h2>
<p>No external dependencies outside Perl's standard distribution.</p> <h2>FUNCTIONS</h2>
<p>No functions exported to the calling namespace.</p> <h3>load_vars</h3>
<p>Load variables from <i>.env</i> file or files in environment variable <b>ENVDOT_FILEPATHS</b>.</p> <h2>SEE ALSO</h2>
<p>Env::Assert will verify that you certainly have those environmental variables you need. It also has an executable which can, for example, perform the check in the beginning of a <b>docker</b> container run.</p>
<p>Dotenv and ENV::Util &lt;https://metacpan.org/pod/ENV::Util&gt; are packages which also implement functionality to use <i>.env</i> files in Perl.</p>
<p>Config::ENV and Config::Layered::Source::ENV provide other means to configure application with the help of environment variables.</p>
<p>shdotenv &lt;https://github.com/ko1nksm/shdotenv&gt; is a project to provide dotenv for shells with support for POSIX-compliant and multiple .env file syntax.</p> <h2>AUTHOR</h2>
<p>Mikko Koivunalho &lt;mikkoi@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Mikko Koivunalho.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
