---
title: "Config::Identity(3)"
name: "config-identity"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-identity/"
description: "Config::Identity – Load (and optionally decrypt via GnuPG) user/pass identity information"
---

<p>Config::Identity – Load (and optionally decrypt via GnuPG) user/pass identity information</p> <h2>VERSION</h2>
<p>version 0.0019</p> <h2>SYNOPSIS</h2>
<p>PAUSE:</p><pre><code>    use Config::Identity::PAUSE;
    # 1. Find either $HOME/.pause-identity or $HOME/.pause
    # 2. Decrypt the found file (if necessary), read, and parse it
    # 3. Throw an exception unless  %identity has 'user' and 'password' defined
    my %identity = Config::Identity::PAUSE-&gt;load_check;
    print "user: $identity{user} password: $identity{password}\n";</code></pre><p>GitHub API:</p><pre><code>    use Config::Identity::GitHub;
    # 1. Find either $HOME/.github-identity or $HOME/.github
    # 2. Decrypt the found file (if necessary) read, and parse it
    # 3. Throw an exception unless %identity has 'login' and 'token' defined
    my %identity = Config::Identity::PAUSE-&gt;load_check;
    print "login: $identity{login} token: $identity{token}\n";</code></pre><h2>DESCRIPTION</h2>
<p>Config::Identity is a tool for loading (and optionally decrypting via GnuPG) user/pass identity information</p>
<p>For GitHub API access, an identity is a &quot;login&quot;/&quot;token&quot; pair</p>
<p>For PAUSE access, an identity is a &quot;user&quot;/&quot;password&quot; pair</p> <h2>USAGE</h2> <h3>%identity = Config::Identity-&gt;load_best( &lt;stub&gt; )</h3>
<p>First attempt to load an identity from $HOME/.&lt;stub&gt;-identity</p>
<p>If that file does not exist, then attempt to load an identity from $HOME/.&lt;stub&gt;</p>
<p>The file may be optionally GnuPG encrypted</p>
<p>%identity will be populated like so:</p>

<pre>    &lt;key&gt; &lt;value&gt;
</pre>
<p>For example:</p>

<pre>    username alice
    password hunter2
</pre>
<p>If an identity file can't be found or read, the method croaks.</p> <h3>%identity = Config::Identity-&gt;load_check( &lt;stub&gt;, &lt;checker&gt; )</h3>
<p>Works like &quot;load_best&quot; but also checks for required keys. The &quot;checker&quot; argument must be an array reference of <b>required</b> keys or a code reference that takes a hashref of key/value pairs from the identity file and returns a list of <b>missing</b> keys. For convenience, the hashref will also be placed in $_.</p>
<p>If any keys are found missing, the method croaks.</p> <h2>Using a custom &quot;gpg&quot; or passing custom arguments</h2>
<p>You can specify a custom &quot;gpg&quot; executable by setting the CI_GPG environment variable</p>

<pre>    export CI_GPG=&quot;$HOME/bin/gpg&quot;
</pre>
<p>You can pass custom arguments by setting the CI_GPG_ARGUMENTS environment variable</p>

<pre>    export CI_GPG_ARGUMENTS=&quot;--no-secmem-warning&quot;
</pre> <h2>Encrypting your identity information with GnuPG</h2>
<p>If you've never used GnuPG before, first initialize it:</p>

<pre>    # Follow the prompts to create a new key for yourself
    gpg --gen-key
</pre>
<p>To encrypt your GitHub identity with GnuPG using the above key:</p>

<pre>    # Follow the prompts, using the above key as the &quot;recipient&quot;
    # Use ^D once you've finished typing out your authentication information
    gpg -ea &gt; $HOME/.github
</pre> <h2>Caching your GnuPG secret key via gpg-agent</h2>
<p>Put the following in your .*rc</p>

<pre>    if which gpg-agent 1&gt;/dev/null
    then
        if test -f $HOME/.gpg-agent-info &amp;&amp; \
            kill -0 `cut -d: -f 2 $HOME/.gpg-agent-info` 2&gt;/dev/null
        then
            . &quot;${HOME}/.gpg-agent-info&quot;
            export GPG_AGENT_INFO
        else
            eval `gpg-agent --daemon --write-env-file &quot;${HOME}/.gpg-agent-info&quot;`
        fi
    else
    fi
</pre> <h2>PAUSE identity format</h2>
<pre>    user &lt;user&gt;
    password &lt;password&gt;
</pre>
<p>&quot;username&quot; can also be used as alias for &quot;user&quot;</p> <h2>GitHub identity format</h2>
<pre>    login &lt;login&gt;
    token &lt;token&gt;
</pre> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Config-Identity&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Config-Identity&gt;</p>

<pre>  git clone https://github.com/dagolden/Config-Identity.git
</pre> <h2>AUTHOR</h2>
<p>Robert Krimen &lt;robertkrimen@gmail.com&gt;</p> <h2>CONTRIBUTOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Robert Krimen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
