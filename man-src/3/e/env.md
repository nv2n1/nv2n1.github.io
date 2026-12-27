---
title: "Env(3)"
name: "env"
section: "3"
letter: "e"
url: "/docs/linux/man/3-env/"
description: "Env – perl module that imports environment variables as scalars or arrays"
---

<p>Env – perl module that imports environment variables as scalars or arrays</p> <h2>SYNOPSIS</h2>
<pre><code>    use Env;
    use Env qw(PATH HOME TERM);
    use Env qw($SHELL @LD_LIBRARY_PATH);</code></pre><h2>DESCRIPTION</h2>
<p>Perl maintains environment variables in a special hash named %ENV. For when this access method is inconvenient, the Perl module &quot;Env&quot; allows environment variables to be treated as scalar or array variables.</p>
<p>The Env::import() function ties environment variables with suitable names to global Perl variables with the same names. By default it ties all existing environment variables (&quot;keys %ENV&quot;) to scalars. If the &quot;import&quot; function receives arguments, it takes them to be a list of variables to tie; it's okay if they don't yet exist. The scalar type prefix '$' is inferred for any element of this list not prefixed by '$' or '@'. Arrays are implemented in terms of &quot;split&quot; and &quot;join&quot;, using $Config::Config{path_sep} as the delimiter.</p>
<p>After an environment variable is tied, merely use it like a normal variable. You may access its value</p>

<pre>    @path = split(/:/, $PATH);
    print join(&quot;\n&quot;, @LD_LIBRARY_PATH), &quot;\n&quot;;
</pre>
<p>or modify it</p>

<pre>    $PATH .= &quot;:/any/path&quot;;
    push @LD_LIBRARY_PATH, $dir;
</pre>
<p>however you'd like. Bear in mind, however, that each access to a tied array variable requires splitting the environment variable's string anew.</p>
<p>The code:</p>

<pre>    use Env qw(@PATH);
    push @PATH, '/any/path';
</pre>
<p>is almost equivalent to:</p>

<pre>    use Env qw(PATH);
    $PATH .= &quot;:/any/path&quot;;
</pre>
<p>except that if $ENV{PATH} started out empty, the second approach leaves it with the (odd) value &quot;&quot;:/any/path&quot;&quot;, but the first approach leaves it with &quot;&quot;/any/path&quot;&quot;.</p>
<p>To remove a tied environment variable from the environment, assign it the undefined value</p>

<pre>    undef $PATH;
    undef @LD_LIBRARY_PATH;
</pre> <h2>LIMITATIONS</h2>
<p>On VMS systems, arrays tied to environment variables are read-only. Attempting to change anything will cause a warning.</p> <h2>AUTHOR</h2>
<p>Chip Salzenberg &lt;<i>chip@fin.uucp</i>&gt; and Gregor N. Purdy &lt;<i>gregor@focusresearch.com</i>&gt;</p>
