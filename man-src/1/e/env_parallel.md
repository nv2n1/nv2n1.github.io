---
title: "env_parallel(1)"
name: "env_parallel"
section: "1"
letter: "e"
url: "/docs/linux/man/1-env_parallel/"
description: "env_parallel – export environment to GNU parallel"
---

<p>env_parallel – export environment to GNU parallel</p> <h2>SYNOPSIS</h2>
<pre><code>env_parallel [--record-env|--session|--end-session]
  
   [options for GNU Parallel]</code></pre><h2>DESCRIPTION</h2>
<p><b>env_parallel</b> is a shell function that exports the current environment to GNU <b>parallel</b>.</p>
<p>If the shell function is not loaded, a dummy script will be run instead that explains how to install the function.</p>
<p><b>env_parallel</b> is 100 ms slower at startup than pure GNU <b>parallel</b>, and takes up to 30% longer to start a job (typically 15 ms).</p>
<p>Due to the problem with environment space (see below) you are recommended only to transfer the environment that you need.</p>
<p>To help you do that, you can mark names that should not be transferred. This can be done with either <b>--session</b> or <b>--record-env</b>.</p>

<pre>  # Record the &quot;clean&quot; environment (this only needs to be run once)
  env_parallel --record-env
  # Optionally edit ~/.parallel/ignored_vars (only needed once)
  # Define whatever you want to use
  myfunc() { myalias and functions $myvar work. $1.; }
  alias myalias='echo Aliases'
  myvar='and variables'
  # Use --env _ to only transfer the names not in the &quot;empty&quot; environment
  env_parallel --env _ -S localhost myfunc ::: Hooray
</pre>
<p>Or:</p>

<pre>  # Do --record-env into $PARALLEL_IGNORED_NAMES
  env_parallel --session
  # Define whatever you want to use
  myfunc() { myalias and functions $myvar work. $1.; }
  alias myalias='echo Aliases'
  myvar='and variables'
  # env_parallel will not export names in $PARALLEL_IGNORED_NAMES
  env_parallel -S localhost myfunc ::: Hooray
  # Optionally
  env_parallel --end-session
</pre>
<p>In <b>csh</b> <b>--session</b> is not supported:</p>

<pre>  # Record the &quot;clean&quot; environment - this only needs to be run once
  env_parallel --record-env
  # Optionally edit ~/.parallel/ignored_vars - only needed once
  # Define whatever you want to use
  alias myalias 'echo Aliases $myvar \!*.'
  set myvar='and variables'
  # Use --env _ to only transfer the names not in the &quot;empty&quot; environment
  env_parallel --env _ -S localhost myalias ::: work
</pre> <h3>Environment space</h3>
<p>By default <b>env_parallel</b> will export all environment variables, arrays, aliases, functions and shell options (see details for the individual shells below).</p>
<p>But this only works if the size of the current environment is smaller than the maximal length of a command and smaller than half of the max if running remotely. E.g. The max size of Bash's command is 128 KB, so <b>env_parallel</b> will fail if '<b>set | wc -c</b>' is bigger than 128 KB. Technically the limit is in <b>execve</b>(1) which IPC::open3 uses.</p>
<p>Bash completion functions are well-known for taking up well over 128 KB of environment space and the primary reason for causing <b>env_parallel</b> to fail.</p>
<p>Instead you can use <b>--env</b> to specify which variables, arrays, aliases and functions to export as this will only export those with the given name. Or follow the recommended usage in shown in DESCRIPTION.</p> <h2>OPTIONS</h2>
<p>Same as GNU <b>parallel</b> in addition to these:</p>
<dl> 
<dt><b>--end-session</b></dt> 
<dd>Undo last <b>--session</b></dd> 
<dt><b>--record-env</b></dt> 
<dd>Record all names currently defined to be ignored every time running <b>env_parallel</b> in the future.</dd> 
<dt><b>--session</b></dt> 
<dd>Ignore all names currently defined. Aliases, variables, arrays, and functions currently defined will not be transferred. <p>But names defined <i>after</i> running <b>parallel --session</b> <i>will</i> be transferred.</p> <p>This is only valid in the running shell, and can be undone with <b>parallel --end-session</b>.</p> <p>You can run multiple <b>--session</b> inside each other:</p>  <pre>  env_parallel --session
  var=not
  # var is transferred
  env_parallel -Slocalhost 'echo var is $var' ::: ignored
  env_parallel --session
  # var is not transferred
  env_parallel -Slocalhost 'echo var is $var' ::: ignored
  env_parallel --end-session
  # var is transferred again
  env_parallel -Slocalhost 'echo var is $var' ::: ignored
    </pre> </dd>
</dl> <h2>SUPPORTED SHELLS</h2> <h3>Ash</h3>
<p><i>Installation</i></p>
<p>Put this in $HOME/.profile:</p>

<pre>  . env_parallel.ash
</pre>
<p>E.g. by doing:</p>

<pre>  echo '. env_parallel.ash' &gt;&gt; $HOME/.profile
</pre>
<p><i>Supported use</i></p>
<p><b>--env</b> is supported to export only the variable, or alias with the given name. Multiple <b>--env</b>s can be given.</p>
<p><b>--session</b> is supported.</p>
<dl> 
<dt>aliases</dt> 
<dd> <pre>  alias myecho='echo aliases'
  env_parallel myecho ::: work
  env_parallel -S server myecho ::: work
  env_parallel --env myecho myecho ::: work
  env_parallel --env myecho -S server myecho ::: work
  alias multiline='echo multiline
    echo aliases'
  env_parallel multiline ::: work
  env_parallel -S server multiline ::: work
  env_parallel --env multiline multiline ::: work
  env_parallel --env multiline -S server multiline ::: work
    </pre> </dd> 
<dt>functions</dt> 
<dd> <pre>  ash cannot list defined functions - thus is not supported.
    </pre> </dd> 
<dt>variables</dt> 
<dd> <pre>  myvar=variables
  env_parallel echo '$myvar' ::: work
  env_parallel -S server echo '$myvar' ::: work
  env_parallel --env myvar echo '$myvar' ::: work
  env_parallel --env myvar -S server echo '$myvar' ::: work
    </pre> </dd> 
<dt>arrays</dt> 
<dd>Arrays are not supported by Ash.</dd>
</dl> <h3>Bash</h3>
<p><i>Installation</i></p>
<p>Put this in $HOME/.bashrc:</p>

<pre>  . env_parallel.bash
</pre>
<p>E.g. by doing:</p>

<pre>  echo '. env_parallel.bash' &gt;&gt; $HOME/.bashrc
</pre>
<p><i>Supported use</i></p>
<p><b>--env</b> is supported to export only the variable, alias, function, or array with the given name. Multiple <b>--env</b>s can be given.</p>
<p><b>--session</b> is supported.</p>
<dl> 
<dt>aliases</dt> 
<dd> <pre>  alias myecho='echo aliases'
  env_parallel myecho ::: work
  env_parallel -S server myecho ::: work
  env_parallel --env myecho myecho ::: work
  env_parallel --env myecho -S server myecho ::: work
  alias multiline='echo multiline
    echo aliases'
  env_parallel 'multiline {};
    echo but only when followed by a newline' ::: work
  env_parallel -S server 'multiline {};
    echo but only when followed by a newline' ::: work
  env_parallel --env multiline 'multiline {};
    echo but only when followed by a newline' ::: work
  env_parallel --env multiline -S server 'multiline {};
    echo but only when followed by a newline' ::: work
    </pre> </dd> 
<dt>functions</dt> 
<dd> <pre>  myfunc() { echo functions $*; }
  env_parallel myfunc ::: work
  env_parallel -S server myfunc ::: work
  env_parallel --env myfunc myfunc ::: work
  env_parallel --env myfunc -S server myfunc ::: work
    </pre> </dd> 
<dt>variables</dt> 
<dd> <pre>  myvar=variables
  env_parallel echo '$myvar' ::: work
  env_parallel -S server echo '$myvar' ::: work
  env_parallel --env myvar echo '$myvar' ::: work
  env_parallel --env myvar -S server echo '$myvar' ::: work
    </pre> </dd> 
<dt>arrays</dt> 
<dd> <pre>  myarray=(arrays work, too)
  env_parallel -k echo '${myarray[{}]}' ::: 0 1 2
  env_parallel -k -S server echo '${myarray[{}]}' ::: 0 1 2
  env_parallel -k --env myarray echo '${myarray[{}]}' ::: 0 1 2
  env_parallel -k --env myarray -S server \
    echo '${myarray[{}]}' ::: 0 1 2
    </pre> </dd>
</dl>
<p><i>BUGS</i></p>
<p>Due to a bug in Bash, aliases containing newlines must be followed by a newline in the command. Some systems are not affected by this bug, but will print a warning anyway.</p> <h3>csh</h3>
<p><b>env_parallel</b> for <b>csh</b> breaks <b>$PARALLEL</b><b></b>, so do not use <b></b><b>$PARALLEL</b><b></b>.</p>
<p><i>Installation</i></p>
<p>Put this in $HOME/.cshrc:</p>

<pre>  source `which env_parallel.csh`
</pre>
<p>E.g. by doing:</p>

<pre>  echo 'source `which env_parallel.csh`' &gt;&gt; $HOME/.cshrc
</pre>
<p><i>Supported use</i></p>
<p><b>--env</b> is supported to export only the variable, alias, or array with the given name. Multiple <b>--env</b>s can be given.</p>
<dl> 
<dt>aliases</dt> 
<dd> <pre>  alias myecho 'echo aliases'
  env_parallel myecho ::: work
  env_parallel -S server myecho ::: work
  env_parallel --env myecho myecho ::: work
  env_parallel --env myecho -S server myecho ::: work
    </pre> </dd> 
<dt>functions</dt> 
<dd>Not supported by <b>csh</b>.</dd> 
<dt>variables</dt> 
<dd> <pre>  set myvar=variables
  env_parallel echo '$myvar' ::: work
  env_parallel -S server echo '$myvar' ::: work
  env_parallel --env myvar echo '$myvar' ::: work
  env_parallel --env myvar -S server echo '$myvar' ::: work
    </pre> </dd> 
<dt>arrays with no special chars</dt> 
<dd> <pre>  set myarray=(arrays work, too)
  env_parallel -k echo \$'{myarray[{}]}' ::: 1 2 3
  env_parallel -k -S server echo \$'{myarray[{}]}' ::: 1 2 3
  env_parallel -k --env myarray echo \$'{myarray[{}]}' ::: 1 2 3
  env_parallel -k --env myarray -S server \
    echo \$'{myarray[{}]}' ::: 1 2 3
    </pre> </dd>
</dl> <h3>Dash</h3>
<p><i>Installation</i></p>
<p>Put this in $HOME/.profile:</p>

<pre>  . env_parallel.dash
</pre>
<p>E.g. by doing:</p>

<pre>  echo '. env_parallel.dash' &gt;&gt; $HOME/.profile
</pre>
<p><i>Supported use</i></p>
<p><b>--env</b> is supported to export only the variable, or alias with the given name. Multiple <b>--env</b>s can be given.</p>
<p><b>--session</b> is supported.</p>
<dl> 
<dt>aliases</dt> 
<dd> <pre>  alias myecho='echo aliases'
  env_parallel myecho ::: work
  env_parallel -S server myecho ::: work
  env_parallel --env myecho myecho ::: work
  env_parallel --env myecho -S server myecho ::: work
  alias multiline='echo multiline
    echo aliases'
  env_parallel multiline ::: work
  env_parallel -S server multiline ::: work
  env_parallel --env multiline multiline ::: work
  env_parallel --env multiline -S server multiline ::: work
    </pre> </dd> 
<dt>functions</dt> 
<dd> <pre>  dash cannot list defined functions - thus is not supported.
    </pre> </dd> 
<dt>variables</dt> 
<dd> <pre>  myvar=variables
  env_parallel echo '$myvar' ::: work
  env_parallel -S server echo '$myvar' ::: work
  env_parallel --env myvar echo '$myvar' ::: work
  env_parallel --env myvar -S server echo '$myvar' ::: work
    </pre> </dd> 
<dt>arrays</dt> 
<dd> <pre>  dash does not support arrays.
    </pre> </dd>
</dl> <h3>fish</h3>
<p><i>Installation</i></p>
<p>Put this in $HOME/.config/fish/config.fish:</p>

<pre>  source (which env_parallel.fish)
</pre>
<p>E.g. by doing:</p>

<pre>  echo 'source (which env_parallel.fish)' \
    &gt;&gt; $HOME/.config/fish/config.fish
</pre>
<p><i>Supported use</i></p>
<p><b>--env</b> is supported to export only the variable, alias, function, or array with the given name. Multiple <b>--env</b>s can be given.</p>
<p><b>--session</b> is supported.</p>
<dl> 
<dt>aliases</dt> 
<dd> <pre>  alias myecho 'echo aliases'
  env_parallel myecho ::: work
  env_parallel -S server myecho ::: work
  env_parallel --env myecho myecho ::: work
  env_parallel --env myecho -S server myecho ::: work
    </pre> </dd> 
<dt>functions</dt> 
<dd> <pre>  function myfunc
    echo functions $argv
  end
  env_parallel myfunc ::: work
  env_parallel -S server myfunc ::: work
  env_parallel --env myfunc myfunc ::: work
  env_parallel --env myfunc -S server myfunc ::: work
    </pre> </dd> 
<dt>variables</dt> 
<dd> <pre>  set myvar variables
  env_parallel echo '$myvar' ::: work
  env_parallel -S server echo '$myvar' ::: work
  env_parallel --env myvar echo '$myvar' ::: work
  env_parallel --env myvar -S server echo '$myvar' ::: work
    </pre> </dd> 
<dt>arrays</dt> 
<dd> <pre>  set myarray arrays work, too
  env_parallel -k echo '$myarray[{}]' ::: 1 2 3
  env_parallel -k -S server echo '$myarray[{}]' ::: 1 2 3
  env_parallel -k --env myarray echo '$myarray[{}]' ::: 1 2 3
  env_parallel -k --env myarray -S server \
    echo '$myarray[{}]' ::: 1 2 3
    </pre> </dd>
</dl> <h3>ksh</h3>
<p><i>Installation</i></p>
<p>Put this in $HOME/.kshrc:</p>

<pre>  source env_parallel.ksh
</pre>
<p>E.g. by doing:</p>

<pre>  echo 'source env_parallel.ksh' &gt;&gt; $HOME/.kshrc
</pre>
<p><i>Supported use</i></p>
<p><b>--env</b> is supported to export only the variable, alias, function, or array with the given name. Multiple <b>--env</b>s can be given.</p>
<p><b>--session</b> is supported.</p>
<dl> 
<dt>aliases</dt> 
<dd> <pre>  alias myecho='echo aliases'
  env_parallel myecho ::: work
  env_parallel -S server myecho ::: work
  env_parallel --env myecho myecho ::: work
  env_parallel --env myecho -S server myecho ::: work
  alias multiline='echo multiline
    echo aliases'
  env_parallel multiline ::: work
  env_parallel -S server multiline ::: work
  env_parallel --env multiline multiline ::: work
  env_parallel --env multiline -S server multiline ::: work
    </pre> </dd> 
<dt>functions</dt> 
<dd> <pre>  myfunc() { echo functions $*; }
  env_parallel myfunc ::: work
  env_parallel -S server myfunc ::: work
  env_parallel --env myfunc myfunc ::: work
  env_parallel --env myfunc -S server myfunc ::: work
    </pre> </dd> 
<dt>variables</dt> 
<dd> <pre>  myvar=variables
  env_parallel echo '$myvar' ::: work
  env_parallel -S server echo '$myvar' ::: work
  env_parallel --env myvar echo '$myvar' ::: work
  env_parallel --env myvar -S server echo '$myvar' ::: work
    </pre> </dd> 
<dt>arrays</dt> 
<dd> <pre>  myarray=(arrays work, too)
  env_parallel -k echo '${myarray[{}]}' ::: 0 1 2
  env_parallel -k -S server echo '${myarray[{}]}' ::: 0 1 2
  env_parallel -k --env myarray echo '${myarray[{}]}' ::: 0 1 2
  env_parallel -k --env myarray -S server \
    echo '${myarray[{}]}' ::: 0 1 2
    </pre> </dd>
</dl> <h3>mksh</h3>
<p><i>Installation</i></p>
<p>Put this in $HOME/.mkshrc:</p>

<pre>  source env_parallel.mksh
</pre>
<p>E.g. by doing:</p>

<pre>  echo 'source env_parallel.mksh' &gt;&gt; $HOME/.mkshrc
</pre>
<p><i>Supported use</i></p>
<p><b>--env</b> is supported to export only the variable, alias, function, or array with the given name. Multiple <b>--env</b>s can be given.</p>
<p><b>--session</b> is supported.</p>
<dl> 
<dt>aliases</dt> 
<dd> <pre>  alias myecho='echo aliases'
  env_parallel myecho ::: work
  env_parallel -S server myecho ::: work
  env_parallel --env myecho myecho ::: work
  env_parallel --env myecho -S server myecho ::: work
  alias multiline='echo multiline
    echo aliases'
  env_parallel multiline ::: work
  env_parallel -S server multiline ::: work
  env_parallel --env multiline multiline ::: work
  env_parallel --env multiline -S server multiline ::: work
    </pre> </dd> 
<dt>functions</dt> 
<dd> <pre>  myfunc() { echo functions $*; }
  env_parallel myfunc ::: work
  env_parallel -S server myfunc ::: work
  env_parallel --env myfunc myfunc ::: work
  env_parallel --env myfunc -S server myfunc ::: work
    </pre> </dd> 
<dt>variables</dt> 
<dd> <pre>  myvar=variables
  env_parallel echo '$myvar' ::: work
  env_parallel -S server echo '$myvar' ::: work
  env_parallel --env myvar echo '$myvar' ::: work
  env_parallel --env myvar -S server echo '$myvar' ::: work
    </pre> </dd> 
<dt>arrays</dt> 
<dd> <pre>  myarray=(arrays work, too)
  env_parallel -k echo '${myarray[{}]}' ::: 0 1 2
  env_parallel -k -S server echo '${myarray[{}]}' ::: 0 1 2
  env_parallel -k --env myarray echo '${myarray[{}]}' ::: 0 1 2
  env_parallel -k --env myarray -S server \
    echo '${myarray[{}]}' ::: 0 1 2
    </pre> </dd>
</dl> <h3>pdksh</h3>
<p><i>Installation</i></p>
<p>Put this in $HOME/.profile:</p>

<pre>  source env_parallel.pdksh
</pre>
<p>E.g. by doing:</p>

<pre>  echo 'source env_parallel.pdksh' &gt;&gt; $HOME/.profile
</pre>
<p><i>Supported use</i></p>
<p><b>--env</b> is supported to export only the variable, alias, function, or array with the given name. Multiple <b>--env</b>s can be given.</p>
<p><b>--session</b> is supported.</p>
<dl> 
<dt>aliases</dt> 
<dd> <pre>  alias myecho=&quot;echo aliases&quot;;
  env_parallel myecho ::: work;
  env_parallel -S server myecho ::: work;
  env_parallel --env myecho myecho ::: work;
  env_parallel --env myecho -S server myecho ::: work
    </pre> </dd> 
<dt>functions</dt> 
<dd> <pre>  myfunc() { echo functions $*; };
  env_parallel myfunc ::: work;
  env_parallel -S server myfunc ::: work;
  env_parallel --env myfunc myfunc ::: work;
  env_parallel --env myfunc -S server myfunc ::: work
    </pre> </dd> 
<dt>variables</dt> 
<dd> <pre>  myvar=variables;
  env_parallel echo &quot;\$myvar&quot; ::: work;
  env_parallel -S server echo &quot;\$myvar&quot; ::: work;
  env_parallel --env myvar echo &quot;\$myvar&quot; ::: work;
  env_parallel --env myvar -S server echo &quot;\$myvar&quot; ::: work
    </pre> </dd> 
<dt>arrays</dt> 
<dd> <pre>  myarray=(arrays work, too);
  env_parallel -k echo &quot;\${myarray[{}]}&quot; ::: 0 1 2;
  env_parallel -k -S server echo &quot;\${myarray[{}]}&quot; ::: 0 1 2;
  env_parallel -k --env myarray echo &quot;\${myarray[{}]}&quot; ::: 0 1 2;
  env_parallel -k --env myarray -S server \
    echo &quot;\${myarray[{}]}&quot; ::: 0 1 2
    </pre> </dd>
</dl> <h3>sh</h3>
<p><i>Installation</i></p>
<p>Put this in $HOME/.profile:</p>

<pre>  . env_parallel.sh
</pre>
<p>E.g. by doing:</p>

<pre>  echo '. env_parallel.sh' &gt;&gt; $HOME/.profile
</pre>
<p><i>Supported use</i></p>
<p><b>--env</b> is supported to export only the variable, or alias with the given name. Multiple <b>--env</b>s can be given.</p>
<p><b>--session</b> is supported.</p>
<dl> 
<dt>aliases</dt> 
<dd> <pre>  sh does not support aliases.
    </pre> </dd> 
<dt>functions</dt> 
<dd> <pre>  myfunc() { echo functions $*; }
  env_parallel myfunc ::: work
  env_parallel -S server myfunc ::: work
  env_parallel --env myfunc myfunc ::: work
  env_parallel --env myfunc -S server myfunc ::: work
    </pre> </dd> 
<dt>variables</dt> 
<dd> <pre>  myvar=variables
  env_parallel echo '$myvar' ::: work
  env_parallel -S server echo '$myvar' ::: work
  env_parallel --env myvar echo '$myvar' ::: work
  env_parallel --env myvar -S server echo '$myvar' ::: work
    </pre> </dd> 
<dt>arrays</dt> 
<dd> <pre>  sh does not support arrays.
    </pre> </dd>
</dl> <h3>tcsh</h3>
<p><b>env_parallel</b> for <b>tcsh</b> breaks <b>$PARALLEL</b><b></b>, so do not use <b></b><b>$PARALLEL</b><b></b>.</p>
<p><i>Installation</i></p>
<p>Put this in $HOME/.tcshrc:</p>

<pre>  source `which env_parallel.tcsh`
</pre>
<p>E.g. by doing:</p>

<pre>  echo 'source `which env_parallel.tcsh`' &gt;&gt; $HOME/.tcshrc
</pre>
<p><i>Supported use</i></p>
<p><b>--env</b> is supported to export only the variable, alias, or array with the given name. Multiple <b>--env</b>s can be given.</p>
<dl> 
<dt>aliases</dt> 
<dd> <pre>  alias myecho 'echo aliases'
  env_parallel myecho ::: work
  env_parallel -S server myecho ::: work
  env_parallel --env myecho myecho ::: work
  env_parallel --env myecho -S server myecho ::: work
    </pre> </dd> 
<dt>functions</dt> 
<dd>Not supported by <b>tcsh</b>.</dd> 
<dt>variables</dt> 
<dd> <pre>  set myvar=variables
  env_parallel echo '$myvar' ::: work
  env_parallel -S server echo '$myvar' ::: work
  env_parallel --env myvar echo '$myvar' ::: work
  env_parallel --env myvar -S server echo '$myvar' ::: work
    </pre> </dd> 
<dt>arrays with no special chars</dt> 
<dd> <pre>  set myarray=(arrays work, too)
  env_parallel -k echo \$'{myarray[{}]}' ::: 1 2 3
  env_parallel -k -S server echo \$'{myarray[{}]}' ::: 1 2 3
  env_parallel -k --env myarray echo \$'{myarray[{}]}' ::: 1 2 3
  env_parallel -k --env myarray -S server \
    echo \$'{myarray[{}]}' ::: 1 2 3
    </pre> </dd>
</dl> <h3>Zsh</h3>
<p><i>Installation</i></p>
<p>Put this in $HOME/.zshrc:</p>

<pre>  . env_parallel.zsh
</pre>
<p>E.g. by doing:</p>

<pre>  echo '. env_parallel.zsh' &gt;&gt; $HOME/.zshenv
</pre>
<p><i>Supported use</i></p>
<p><b>--env</b> is supported to export only the variable, alias, function, or array with the given name. Multiple <b>--env</b>s can be given.</p>
<p><b>--session</b> is supported.</p>
<dl> 
<dt>aliases</dt> 
<dd> <pre>  alias myecho='echo aliases'
  env_parallel myecho ::: work
  env_parallel -S server myecho ::: work
  env_parallel --env myecho myecho ::: work
  env_parallel --env myecho -S server myecho ::: work
  alias multiline='echo multiline
    echo aliases'
  env_parallel multiline ::: work
  env_parallel -S server multiline ::: work
  env_parallel --env multiline multiline ::: work
  env_parallel --env multiline -S server multiline ::: work
    </pre> </dd> 
<dt>functions</dt> 
<dd> <pre>  myfunc() { echo functions $*; }
  env_parallel myfunc ::: work
  env_parallel -S server myfunc ::: work
  env_parallel --env myfunc myfunc ::: work
  env_parallel --env myfunc -S server myfunc ::: work
    </pre> </dd> 
<dt>variables</dt> 
<dd> <pre>  myvar=variables
  env_parallel echo '$myvar' ::: work
  env_parallel -S server echo '$myvar' ::: work
  env_parallel --env myvar echo '$myvar' ::: work
  env_parallel --env myvar -S server echo '$myvar' ::: work
    </pre> </dd> 
<dt>arrays</dt> 
<dd> <pre>  myarray=(arrays work, too)
  env_parallel -k echo '${myarray[{}]}' ::: 1 2 3
  env_parallel -k -S server echo '${myarray[{}]}' ::: 1 2 3
  env_parallel -k --env myarray echo '${myarray[{}]}' ::: 1 2 3
  env_parallel -k --env myarray -S server \
    echo '${myarray[{}]}' ::: 1 2 3
    </pre> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>Same as GNU <b>parallel</b>.</p> <h2>AUTHOR</h2>
<p>When using GNU <b>env_parallel</b> for a publication please cite:</p>
<p>O. Tange (2018): GNU Parallel 2018, March 2018, ISBN 9781387509881, DOI: 10.5281/zenodo.1146014.</p>
<p>Copyright (C) 2007-10-18 Ole Tange, http://ole.tange.dk</p>
<p>Copyright (C) 2008-2010 Ole Tange, http://ole.tange.dk</p>
<p>Copyright (C) 2010-2024 Ole Tange, http://ole.tange.dk and Free Software Foundation, Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or at your option any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p> <h3>Documentation license I</h3>
<p>Permission is granted to copy, distribute and/or modify this documentation under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the file LICENSES/GFDL-1.3-or-later.txt.</p> <h3>Documentation license II</h3>
<p>You are free:</p>
<dl> 
<dt><b>to Share</b></dt> 
<dd>to copy, distribute and transmit the work</dd> 
<dt><b>to Remix</b></dt> 
<dd>to adapt the work</dd>
</dl>
<p>Under the following conditions:</p>
<dl> 
<dt><b>Attribution</b></dt> 
<dd>You must attribute the work in the manner specified by the author or licensor (but not in any way that suggests that they endorse you or your use of the work).</dd> 
<dt><b>Share Alike</b></dt> 
<dd>If you alter, transform, or build upon this work, you may distribute the resulting work only under the same, similar or a compatible license.</dd>
</dl>
<p>With the understanding that:</p>
<dl> 
<dt><b>Waiver</b></dt> 
<dd>Any of the above conditions can be waived if you get permission from the copyright holder.</dd> 
<dt><b>Public Domain</b></dt> 
<dd>Where the work or any of its elements is in the public domain under applicable law, that status is in no way affected by the license.</dd> 
<dt><b>Other Rights</b></dt> 
<dd>In no way are any of the following rights affected by the license:</dd>
</dl> <ul> <li>Your fair dealing or fair use rights, or other applicable copyright exceptions and limitations;</li> <li>The author's moral rights;</li> <li>Rights other persons may have either in the work itself or in how the work is used, such as publicity or privacy rights.</li>
</ul> 
<dl> 
<dt><b>Notice</b></dt> 
<dd>For any reuse or distribution, you must make clear to others the license terms of this work.</dd>
</dl>
<p>A copy of the full license is included in the file as LICENCES/CC-BY-SA-4.0.txt</p> <h2>DEPENDENCIES</h2>
<p><b>env_parallel</b> uses GNU <b>parallel</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-parallel/">parallel</a></b>(1), <b>ash</b>(1), <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1), <b><a href="/docs/linux/man/1-dash/">dash</a></b>(1), <b><a href="/docs/linux/man/1-fish/">fish</a></b>(1), <b>ksh</b>(1), <b>pdksh</b>(1) <b><a href="/docs/linux/man/1-tcsh/">tcsh</a></b>(1), <b><a href="/docs/linux/man/1-zsh/">zsh</a></b>(1).</p>
