---
title: "Fvwm2Perl(1)"
name: "fvwm2perl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm2perl/"
description: "FvwmPerl – the fvwm perl manipulator and preprocessor"
---

<p>FvwmPerl – the fvwm perl manipulator and preprocessor</p> <h2>SYNOPSIS</h2>
<p>FvwmPerl should be spawned by <a href="/docs/linux/man/1-fvwm/">fvwm</a>(1) for normal functionality.</p><p>To run this module, place this command somewhere in the configuration:</p><pre><code>    Module FvwmPerl [params]</code></pre><p>or:</p><pre><code>    ModuleSynchronize FvwmPerl [params]</code></pre><p>if you want to immediately start to send commands to FvwmPerl.</p><h2>DESCRIPTION</h2>
<p>This module is intended to extend fvwm commands with the perl scripting power.  It enables to embed perl expressions in the fvwm config files and construct fvwm commands.</p> <h2>INVOCATION</h2>
<p>If you want to invoke the unique and persistent instanse of FvwmPerl, it is suggested to do this from the <i>StartFunction</i>.  Calling it from the top is also possible, but involves some issues not discussed here.</p>

<pre>    AddToFunc StartFunction I Module FvwmPerl
</pre>
<p>There are several command line switches:</p>
<p><b>FvwmPerl</b> [ <b>--eval</b> line ] [ <b>--load</b> file ] [ <b>--preprocess</b> [ <b>--quote</b> char ] [ <b>--winid</b> wid ] [ <b>--cmd</b> ] [ <b>--nosend</b> ] [ <b>--noremove</b> ] [ line | file ] ] [ <b>--export</b> [names] ] [ <b>--stay</b> ] [ <b>--nolock</b> ] [ alias ]</p>
<p>Long switches may be abbreviated to short one-letter switches.</p>
<p><b>-e</b>|<b>--eval</b> line - evaluate the given perl code</p>
<p><b>-l</b>|<b>--load</b> file - evaluate perl code in the given file</p>
<p><b>-p</b>|<b>--preprocess</b> [ file ] - preprocess the given fvwm config file</p>
<p>The following 5 options are only valid together with <b>--preprocess</b> option.</p>
<p><b>-c</b>|<b>--cmd</b> line - an fvwm command to be preprocessed instead of file</p>
<p><b>-q</b>|<b>--quote</b> char - change the default '%' quote</p>
<p><b>-w</b>|<b>--winid</b> wid - set explicit window context (should begin with digit, may be in oct or hex form; this window id overwrites implicit window context if any)</p>
<p><b>--nosend</b> - do not send the preprocessed file to <i>fvwm</i> for <b>Read</b>ing, the default is send. Useful for preprocessing non fvwm config files.</p>
<p><b>--noremove</b> - do not remove the preprocessed file after sending it to <i>fvwm</i> for <b>Read</b>ing, the default is remove. Useful for debugging.</p>
<p><b>-x</b>|<b>--export</b> [names] - define fvwm shortcut functions (by default, two functions named &quot;Eval&quot; and &quot;.&quot;).  This option implies <b>--stay</b>.</p>
<p><b>-s</b>|<b>--stay</b> - continues an execution after <b>--eval</b>, <b>--load</b> or <b>--preprocess</b> are processed.  By default, the module is not persistent in this case, i.e. <b>--nostay</b> is assumed.</p>
<p><b>--nolock</b> - when one of the 3 action options is given, this option causes unlocking <i>fvwm</i> immediately. By default the requested action is executed synchronously; this only makes difference when invoked like:</p>

<pre>    ModuleSynchronous FvwmPerl --preprocess someconfig.ppp
</pre>
<p>If <b>--nolock</b> is added here, <b>ModuleSynchronous</b> returns immediately. Note that <b>Module</b> returns immediately regardless of this option.</p> <h2>USING ALIAS</h2>
<p>Aliases allow one to have several module invocations and work separately with all invocations, here is an example:</p>

<pre>    ModuleSynchronous FvwmPerl FvwmPerl-JustTest
    SendToModule FvwmPerl-JustTest eval $a = 2 + 2; $b = $a
    SendToModule FvwmPerl-JustTest eval cmd(&quot;Echo 2 + 2 = $b&quot;)
    KillModule FvwmPerl FvwmPerl-JustTest
</pre> <h2>PREPROCESSING EXAMPLE</h2>
<p>One of the effective proprocessing solutions is to pass the whole fvwm configuration with embedded perl code to &quot;FvwmPerl --preprocess&quot;. An alternative approach is to write a perl script that produces fvwm commands and sends them for execution, this script may be loaded using &quot;FvwmPerl --load&quot;. There are however intermediate solutions that preprocess only separate configuration lines (or alternatively, execute separate perl commands that produce fvwm commands).</p>
<p>The following code snippet adds ability of arithmetics and string scripting to certain lines that need this. To use this, you want to start FvwmPerl as your first command so that other commands may be asked to be preprosessed.</p>

<pre>    ModuleSynchronize FvwmPerl
    AddToFunc .
    + I SendToModule FvwmPerl preprocess -c -- $*
    . Exec exec xterm -name xterm-%{++$i}%   # use unique name
    . GotoDesk 0 %{ $[desk.n] + 1 }%         # go to next desk
    . Exec exec %{ -x &quot;/usr/bin/X11/aterm&quot; ? &quot;aterm&quot; : &quot;xterm&quot; }% -sb
    # center a window
    Next (MyWindow) . Move \
      %{($WIDTH - $[w.width]) / 2}%p %{($HEIGHT - $[w.height]) / 2}%p
    . Exec exec xmessage %{2 + 2}%           # simple calculator
    . %{main::show_message(2 + 2, &quot;Yet another Calculator&quot;); &quot;&quot;}%
</pre> <h2>ACTIONS</h2>
<p>There are several actions that FvwmPerl may perform:</p>
<dl> 
<dt><b>eval</b> perl-code</dt> 
<dd>Evaluate a line of perl code. <p>A special function <b>cmd(</b>&quot;command&quot;<b>)</b> may be used in perl code to send commands back to fvwm.</p> <p>If perl code contains an error, it is printed to the standard error stream with the <i>[FvwmPerl][eval]:</i> header prepended.</p> </dd> 
<dt><b>load</b> file-name</dt> 
<dd>Load a file of perl code. If the file is not fully qualified, it is searched in the user directory $FVWM_USERDIR (usually ~/.fvwm) and the system wide data directory $FVWM_DATADIR. <p>A special function <b>cmd(</b>&quot;command&quot;<b>)</b> may be used in perl code to send commands back to fvwm.</p> <p>If perl code contains an error, it is printed to the standard error stream with the <i>[FvwmPerl][load]:</i> header prepended.</p> </dd> 
<dt><b>preprocess</b> [-q|--quote char] [-c|--cmd] [<i>line</i> | <i>file</i>]</dt> 
<dd>Preprocess fvwm config <i>file</i> or (if --cmd is given) <i>line</i>. This file contains lines that are not touched (usually fvwm commands) and specially preformatted perl code that is processed and replaced. Text enclosed in <b>%{</b> ... <b>}%</b> delimiters, that may start anywhere on the line and end anywhere on the same or another line, is perl code. <p>The <i>quote</i> parameter changes perl code delimiters.  If a single char is given, like '@', the delimiters are <b>@{</b> ... <b>}@</b>. If the given quote is 2 chars, like <b>&lt;&gt;</b>, the quotes are <b>&lt;{</b> ... <b>}&gt;</b></p> <p>The perl code is substituted for the result of its evaluation. I.e. %{$a = &quot;c&quot;; ++$a}% is replaced with &quot;d&quot;.</p> <p>The evaluation is unlike <b>eval</b> and <b>load</b> is done under the package PreprocessNamespace and without <i>use strict</i>, so you are free to use any variable names without fear of conflicts. Just don't use uninitialized variables to mean undef or empty list (they may be in fact initialized by the previous preprocess action), and do a clean-up if needed. The variables and function in the <i>main</i> package are still available, like ::<i>cmd()</i> or ::<i>skip()</i>, but it is just not a good idea to access them while preprocessing.</p> <p>There is a special function <b>include</b>(<i>file</i>) that loads a file, preprocesses it and returns the preprocessed result. Avoid recursion.</p> <p>If any embedded perl code contains an error, it is printed to the standard error stream and prepended with the <i>[FvwmPerl][preprocess]:</i> header. The result of substitution is empty in this case.</p> <p>The following variables may be used in the perl code:</p> <p>$USER, $DISPLAY, $WIDTH, $HEIGHT, $FVWM_VERSION, $FVWM_MODULEDIR, $FVWM_DATADIR, $FVWM_USERDIR</p> <p>The following line based directives are recognized when preprocessing. They are processed after the perl code (if any) is substituted.</p> </dd>
</dl> <dl> 
<dt>%<b>Repeat</b> <i>count</i></dt> 
<dd>Causes the following lines to be repeated <i>count</i> times.</dd> 
<dt>%<b>ModuleConfig</b> <i>module-name</i> [ destroy ]</dt> 
<dd>Causes the following lines to be interpreted as the given module configuration. If &quot;destroy&quot; is specified the previous module configuration is destroyed first.</dd> 
<dt>%<b>Prefix</b> <i>prefix</i></dt> 
<dd>Prefixes the following lines with the quoted <i>prefix</i>.</dd> 
<dt>%<b>End</b> any-optional-comment</dt> 
<dd>Ends any of the directives described above, may be nested.</dd>
</dl> <p>Examples:</p>

<pre>    %Prefix &quot;AddToFunc SwitchToWindow I&quot;
        Iconify off
        WindowShade off
        Raise
        WarpToWindow 50 50
    %End
    %ModuleConfig FvwmPager destroy
        Colorset 0
        Font lucidasans-10
        DeskTopScale 28
        MiniIcons
    %End ModuleConfig FvwmPager
    %Prefix &quot;All (MyWindowToAnimate) ResizeMove &quot;
    100 100 %{($WIDTH - 100) / 2}% %{($HEIGHT - 100) / 2}%
    %Repeat %{$count}%
    br w+2c w+2c w-1c w-1c
    %End
    %Repeat %{$count}%
    br w-2c w-2c w+1c w+1c
    %End
    %End Prefix
</pre>
<p>Additional preprocess parameters --nosend and --noremove may be given too. See their description at the top.</p> <dl> 
<dt><b>export</b> [<i>func-names</i>]</dt> 
<dd>Send to <i>fvwm</i> the definition of shortcut functions that help to activate different actions of the module (i.e. <b>eval</b>, <b>load</b> and <b>preprocess</b>). <p>Function names (<i>func-names</i>) may be separated by commas or/and whitespace. By default, two functions &quot;Eval&quot; and &quot;.&quot; are assumed.</p> <p>The actual action defined in a function is guessed from the function name if possible, where function name &quot;.&quot; is reserved for <b>preprocess</b> action.</p> <p>For example, any of these two fvwm commands</p>  <pre>   SendToModule MyPerl export PerlEval,PP
   FvwmPerl --export PerlEval,PP MyPerl
    </pre> <p>define the following two shortcut functions:</p>  <pre>  DestroyFunc PerlEval
  AddToFunc I SendToModule MyPerl eval $*
  DestroyFunc PP
  AddToFunc I SendToModule MyPerl preprocess -c -- $*
    </pre> </dd>
</dl>
<p>These 4 actions may be requested in one of 3 ways: 1) in the command line when FvwmPerl is invoked (in this case FvwmPerl is short-lived unless <b>--stay</b> or <b>--export</b> is also given), 2) by sending the corresponding message in fvwm config using SendToModule, 3) by calling the corresponding perl function in perl code.</p> <h2>FUNCTIONS</h2>
<p>There are several functions that perl code may call:</p>
<dl> 
<dt><b>cmd(</b><i></i><i>$fvwm_command</i><i></i><b>)</b></dt> 
<dd>In case of <b>eval</b> or <b>load</b> - send back to fvwm a string <i></i><i>$fvwm_command</i><i></i>. In case of <b>preprocess</b> - append a string <i></i><i>$fvwm_command</i><i></i> to the output of the embedded perl code.</dd> 
<dt><b>do_eval(</b><i></i><i>$perl_code</i><i></i><b>)</b></dt> 
<dd>This function is equivalent to the <b>eval</b> functionality on the string <i></i><i>$perl_code</i><i></i>, described above.</dd> 
<dt><b>load(</b><i></i><i>$filename</i><i></i><b>)</b></dt> 
<dd>This function is equivalent to the <b>load</b> functionality on the file $filename, described above.</dd> 
<dt><b>preprocess(</b><i></i><i>@params</i><i>, [&quot;-c </i><i>$command</i><i>&quot;] [$filename]</i><b>)</b></dt> 
<dd>This function is equivalent to the <b>preprocess</b> functionality with the given parameters and the file $filename described above.</dd> 
<dt><b>export(</b><i></i><i>$func_names</i><i>, [$do_unexport]</i><b>)</b></dt> 
<dd>This function is equivalent to the <b>export</b> functionality with the given $func_names, described above. May also <b>unexport</b> the function names if the second parameter is true. <p>Function names should be separated by commas or/and whitespace. If <i></i><i>$func_names</i><i></i> is empty then functions &quot;Eval&quot; and &quot;.&quot; are assumed.</p> </dd> 
<dt><b></b><b><i>stop()</i></b><b></b></dt> 
<dd>Terminates the module.</dd> 
<dt><b></b><b><i>skip()</i></b><b></b></dt> 
<dd>Skips the rest of the event callback code, i.e. the module returns to listen to new module events.</dd> 
<dt><b></b><b><i>unlock()</i></b><b></b></dt> 
<dd>Unsynchronizes the event callback from fvwm. This may be useful to prevent deadlocks, i.e. usually fvwm kills the non-responding module if the event callback is not finished in <i>ModuleTimeout</i> seconds. This prevents it. <p>This example causes FvwmPerl to suspend its execution for one minute:</p>  <pre>    SendModule FvwmPerl eval unlock(); sleep(60);
    </pre> <p>However, verify that there is no way a new message is sent by fvwm while the module is busy, and fvwm stays locked on this new message for too long. See also the <b>detach</b> solution if you need long lasting operations.</p> </dd> 
<dt><b></b><b><i>detach()</i></b><b></b></dt> 
<dd>Forks and detaches the rest of the event callback code from the main process. This may be useful to prevent killing the module if its event callback should take a long time to complete and it may be done in the detached child. The detached child may still send commands to fvwm (don't rely on this), but not receive the events of course, it exits immediately after the callback execution is finished. <p>If you use <i>detach()</i>, better only send commands to fvwm in one process (the main one or the detached one), doing otherwise may often cause conflicts.</p> </dd> 
<dt><b>show_message(</b>$msg, $title[, $use_stderr_too=1]<b>)</b></dt> 
<dd>Shows a dialog window with the given message, using whichever X tool is found in the system. <p>See <b>FVWM::Module::Toolkit</b>::<b>show_message</b> for more information.</p> </dd>
</dl> <h2>VARIABLES</h2>
<p>There are several global variables in the <i>main</i> namespace that may be used in the perl code:</p>

<pre>    $a, $b, ... $h
    @a, @b, ... @h
    %a, %b, ... %h
</pre>
<p>They all are initialized to the empty value and may be used to store a state between different calls to FvwmPerl actions (<b>eval</b> and <b>load</b>).</p>
<p>If you need more readable variable names, either write &quot;no strict 'vars';&quot; at the start of every perl code or use a hash for this, like:</p>

<pre>    $h{id} = $h{first_name} . &quot; &quot; . $h{second_name}
</pre>
<p>or use a package name, like:</p>

<pre>    @MyMenu::terminals = qw( xterm rxvt );
    $MyMenu::item_num = @MyMenu::terminals;
</pre>
<p>There may be a configuration option to turn strictness on and off.</p> <h2>MESSAGES</h2>
<p>FvwmPerl may receive messages using the fvwm command SendToModule. The names, meanings and parameters of the messages are the same as the corresponding actions, described above.</p>
<p>Additionally, a message <b>stop</b> causes a module to quit.</p>
<p>A message <b>unexport</b> [<i>func-names</i>] undoes the effect of <b>export</b>, described in the ACTIONS section.</p>
<p>A message <b>dump</b> dumps the contents of the changed variables (not yet).</p> <h2>EXAMPLES</h2>
<p>A simple test:</p>

<pre>    SendToModule FvwmPerl eval $h{dir} = $ENV{HOME}
    SendToModule FvwmPerl eval load($h{dir} . &quot;/test.fpl&quot;)
    SendToModule FvwmPerl load $[HOME]/test.fpl
    SendToModule FvwmPerl preprocess config.ppp
    SendToModule FvwmPerl export Eval,PerlEval,PerlLoad,PerlPP
    SendToModule FvwmPerl unexport PerlEval,PerlLoad,PerlPP
    SendToModule FvwmPerl stop
</pre>
<p>The following example handles root backgrounds in fvwmrc. All these commands may be added to StartFunction.</p>

<pre>    Module FvwmPerl --export PerlEval
    # find all background pixmaps for a later use
    PerlEval $a = $ENV{HOME} . &quot;/bg&quot;; \
      opendir DIR, $a; @b = grep { /xpm$/ } readdir(DIR); closedir DIR
    # build a menu of background pixmaps
    AddToMenu MyBackgrounds &quot;My Backgrounds&quot; Title
    PerlEval foreach $b (@b) \
      { cmd(&quot;AddToMenu MyBackgrounds '$b' Exec fvwm-root $a/$b&quot;) }
    # choose a random background to load on start-up
    PerlEval cmd(&quot;AddToFunc \
      InitFunction + I Exec exec fvwm-root $a/&quot; . $b[int(random(@b))])
</pre> <h2>ESCAPING</h2>
<p><b>SendToModule</b> just like any other fvwm commands expands several dollar prefixed variables.  This may clash with the dollars perl uses. You may avoid this by prefixing SendToModule with a leading dash. The following 2 lines in each pair are equivalent:</p>

<pre>    SendToModule FvwmPerl eval $$d = &quot;$[DISPLAY]&quot;
    -SendToModule FvwmPerl eval $d = &quot;$ENV{DISPLAY}&quot;
    SendToModule FvwmPerl eval \
        cmd(&quot;Echo desk=$d, display=$$d&quot;)
    SendToModule FvwmPerl preprocess -c \
        Echo desk=%(&quot;$d&quot;)%, display=%{$$d}%
</pre>
<p>Another solution to avoid escaping of special symbols like dollars and backslashes is to create a perl file in ~/.fvwm and then load it:</p>

<pre>    SendToModule FvwmPerl load build-menus.fpl
</pre>
<p>If you need to preprocess one command starting with a dash, you should precede it using &quot;--&quot;.</p>

<pre>    # this prints the current desk, i.e. &quot;0&quot;
    SendToModule FvwmPerl preprocess -c Echo &quot;$%{$a = &quot;c&quot;; ++$a}%&quot;
    # this prints &quot;$d&quot;
    SendToModule FvwmPerl preprocess -c -- -Echo &quot;$%{&quot;d&quot;}%&quot;
    # this prints &quot;$d&quot; (SendToModule expands $$ to $)
    SendToModule FvwmPerl preprocess -c -- -Echo &quot;$$%{&quot;d&quot;}%&quot;
    # this prints &quot;$$d&quot;
    -SendToModule FvwmPerl preprocess -c -- -Echo &quot;$$%{&quot;d&quot;}%&quot;
</pre>
<p>Again, it is suggested to put your command(s) into file and preprocess the file instead.</p> <h2>CAVEATS</h2>
<p>FvwmPerl being written in perl and dealing with perl, follows the famous perl motto: &quot;There's more than one way to do it&quot;, so the choice is yours.</p>
<p>Here are more pairs of equivalent lines:</p>

<pre>    Module FvwmPerl --load &quot;my.fpl&quot; --stay
    Module FvwmPerl -e 'load(&quot;my.fpl&quot;)' -s
    SendToModule FvwmPerl preprocess --quote '@' my.ppp
    SendToModule FvwmPerl eval preprocess({quote =&gt; '@'}, &quot;my.ppp&quot;);
</pre>
<p>Warning, you may affect the way FvwmPerl works by evaluating appropriate perl code, this is considered a feature not a bug.  But please don't do this, write your own fvwm module in perl instead.</p> <h2>SEE ALSO</h2>
<p>The <i><a href="/docs/linux/man/1-fvwm/">fvwm</a></i>(1) man page describes all available commands.</p>
<p>Basically, in your perl code you may use any function or class method from the perl library installed with fvwm, see the man pages of perl packages <b>General::FileSystem</b>, <b>General::Parse</b> and <b>FVWM::Module</b>.</p> <h2>AUTHOR</h2>
<p>Mikhael Goikhman &lt;migo@homemail.com&gt;.</p>
