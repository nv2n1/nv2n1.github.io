---
title: "RlwrapFilter(3)"
name: "rlwrapfilter"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rlwrapfilter/"
description: "RlwrapFilter – Perl class for rlwrap filters"
---

<p>RlwrapFilter – Perl class for rlwrap filters</p> <h2>SYNOPSIS</h2>
<pre><code>  use lib $ENV{RLWRAP_FILTERDIR};
  use RlwrapFilter;
  $filter = new RlwrapFilter;
  $filter -&gt; output_handler(sub {s/apple/orange/; $_}); # re-write output
  $filter -&gt; prompt_handler(\&amp;pimp_the_prompt); # change prompt
  $filter -&gt; history_handler(sub {s/with password \w+/with password ****/; $_}); # keep passwords out of history
  $filter -&gt; run;</code></pre><h2>DESCRIPTION</h2>
<p><b>rlwrap</b> (1) (&lt;https://github.com/hanslub42/rlwrap&gt;) is a tiny utility that sits between the user and any console command, in order to bestow readline capabilities (line editing, history recall) to commands that don't have them.</p>
<p>Since version 0.32, rlwrap can use filters to script almost every aspect of rlwrap's interaction with the user: changing the history, re-writing output and input, calling a pager or computing completion word lists from the current input.</p>
<p>Filters can be combined in a pipeline using the special <b>pipeline</b> filter.</p>
<p><b>RlwrapFilter</b> makes it very simple to write rlwrap filters in perl. A filter only needs to instantiate a RlwrapFilter object, change a few of its default handlers and then call its 'run' method.</p>
<p>There is also a Python 3 module <b>rlwrapfilter.py</b>, distributed together with <b>rlwrap</b>, that provides more or less the same API as its <b>perl</b> counterpart.</p> <h2>PUBLIC METHODS</h2> <h3>CONSTRUCTOR</h3>
<dl> 
<dt>$f = new RlwrapFilter</dt> 
 
<dt>$f = RlwrapFilter -&gt; new(prompt_handler =&gt; sub {&quot;Hi! &gt; &quot;}, minimal_rlwrap_version =&gt; &quot;0.35&quot;, ...)</dt> 
<dd>Return a new RlwrapFilter object.</dd>
</dl> <h3>SETTING/GETTING HANDLERS</h3>
<p>Handlers are user-defined callbacks that specify one or more of an RlwrapFilter object's handler methods (handle_input, handle_prompt) They get called from the 'run' method in response to a message sent from <b>rlwrap</b>. Messages consist of a tag indicating which handler should be called (e.g. TAG_INPUT, TAG_HISTORY) and the message text. Usually, a filter overrides only one or at most two methods.</p> <h3>CALLING CONVENTIONS</h3>
<p>In many cases (e.g. TAG_INPUT, TAG_OUTPUT, TAG_PROMPT) the message text is a simple string. Their handlers are called with the message text (i.e. the un-filtered input, output, prompt) as their only argument. For convenience, $_ is set to the same value. They should return the re-written message text.</p>
<p>Some handlers (those for TAG_COMPLETION and TAG_HOTKEY) are a little more complex: their message text (accessible via $_) is a tab-separated list of fields; they get called with multiple arguments and are evaluated in list context.</p>
<p>The message handlers are called in a fixed cyclic order: prompt, completion, history, input, echo, output, prompt, ... etc ad infinitum. Rlwrap may always skip a handler when in direct mode; on the other hand, completion and output handlers may get called more than once in succession. If a handler is left undefined, the result is as if the message text were returned unaltered (in fact, <b>rlwrap</b> knows when this is the case and won't even bother to send the message)</p>
<p>It is important to note that the filter, and hence all its handlers, are bypassed when <i>command</i> is in direct mode, i.e. when it asks for single keystrokes (and also, for security reasons, when it doesn't echo, e.g. when asking for a password). If you don't want this to happen, use <b>rlwrap -a</b> to force <b>rlwrap</b> to remain in readline mode and to apply the filter to <i>all</i> of <i>command</i>'s in- and output. This will make editors and pagers (which respond to single keystrokes) unusable, unless you use rlwrap's <b>-N</b> option (linux only)</p>
<p>The getters/setters for the respective handlers are listed below:</p>
<dl> 
<dt>$handler = $f -&gt; prompt_handler, $f -&gt; prompt_handler(\&amp;handler)</dt> 
<dd>The prompt handler re-writes prompts and gets called when rlwrap decides it is time to &quot;cook&quot; the prompt, by default some 40 ms after the last output has arrived. Of course, <b>rlwrap</b> cannot read the mind of <i>command</i>, so what looks like a prompt to <b>rlwrap</b> may actually be the beginning of an output line that took <i>command</i> a little longer to formulate. If this is a problem, specify a longer &quot;cooking&quot; time with rlwrap's <b>-w</b> option, use the <b>prompts_are_never_empty</b> method or &quot;reject&quot; the prompt (cf. the <b>prompt_rejected</b> method)</dd> 
<dt>$handler = $f -&gt; completion_handler, $f -&gt; completion_handler(\&amp;handler)</dt> 
<dd>The completion handler gets called with three arguments: the entire input line, the prefix (partial word to complete), and rlwrap's own completion list. It should return a (possibly revised) list of completions. As an example, suppose the user has typed &quot;She played for A&lt;TAB&gt;&quot;. The handler will be called like this:  <pre>     myhandler(&quot;She played for A&quot;, &quot;A&quot;, &quot;Arsenal&quot;, &quot;Arendal&quot;, &quot;Anderlecht&quot;)
    </pre> <p>it could then return a list of stronger clubs: (&quot;Ajax&quot;, &quot;AZ67&quot;, &quot;Arnhem&quot;)</p> </dd> 
<dt>$handler = $f -&gt; history_handler, $f -&gt; history_handler(\&amp;handler)</dt> 
<dd>Every input line is submitted to this handler, the return value is put in rlwrap's history. Returning an empty or undefined value will keep the input line out of the history.</dd> 
<dt>$handler = $f -&gt; hotkey_handler, $f -&gt; hotkey_handler(\&amp;handler)</dt> 
<dd>If, while editing an input line, the user presses a key that is bound to &quot;rlwrap_hotkey&quot; in <b>.inputrc</b>, the handler is called with five arguments: the hotkey, the prefix (i.e. the part of the current input line before the cursor), the remaining part of the input line (postfix), the history as one string (&quot;line 1\nline 2\n...line N&quot;, and the history position. It has to return a similar list, except that the first element will be printed in the &quot;echo area&quot; if it is changed from its original value. <p><b>Example:</b> if the current input line is &quot;pea soup&quot; (with the cursor on the space), and the user presses CTRL+P, which happens to be bound to &quot;rlwrap-hotkey&quot; in <b>.inputrc</b>, the handler is called like this:</p>  <pre>    my_handler(&quot;\0x10&quot;, &quot;pea&quot;, &quot; soup&quot;, &quot;tomato soup\nasparagus..&quot;, 12) # 16 = CTRL-P
    </pre> <p>If you prefer peanut soup, the handler should return</p>  <pre>    (&quot;Mmmm!&quot;, &quot;peanut&quot;, &quot; soup&quot;, &quot;asparagus..&quot;, 11)
    </pre> <p>after which the input line will be &quot;peanut soup&quot; (with the cursor again on the space), the echo area will display &quot;Mmmm!&quot;, and any reference to inferior soups will have been purged from the history.</p> <p>If the returned input line ends with a newline <b>rlwrap</b> will immediately accept the result.</p> </dd> 
<dt>$handler = $f -&gt; input_handler, $f -&gt; input_handler(\&amp;handler)</dt> 
<dd>Every input line (which may consist of multiple \n-separated lines, when using bracketed paste) is submitted to this handler, The handler's return value is written to <i>command</i>'s pty (pseudo-terminal).</dd> 
<dt>$handler = $f -&gt; echo_handler, $f -&gt; echo_handler(\&amp;handler)</dt> 
<dd>The first line of output that is read back from <i>command</i>'s pty is the echo'ed input line. If your input handler alters the input line, it is the altered input that will be echo'ed back. If you don't want to confuse the user, use an echo handler that returns your original input. <p>If you use rlwrap in --multi-line mode, additional echo lines will have to be handled by the output handler</p> </dd> 
<dt>$handler = $f -&gt; output_handler, $f -&gt; output_handler(\&amp;handler)</dt> 
<dd>All <i>command</i> output after the echo line is submitted to the output handler (including newlines). This handler may get called many times in succession, dependent on the size of <i>command</i>'s <b>write()</b> calls, and the whims of your system's scheduler. Therefore your handler should be prepared to rewrite your output in &quot;chunks&quot;, where you even don't have the guarantee that the chunks contain entire unbroken lines. <p>If you want to handle <i>command</i>'s entire output in one go, you can specify an output handler that returns an empty string, and then use $filter -&gt; cumulative_output in your prompt handler to send the re-written output &quot;out-of-band&quot; just before the prompt:</p>  <pre>    $filter -&gt; output_handler(sub {&quot;&quot;});
    $filter -&gt; prompt_handler(
                  sub{ $filter -&gt; send_output_oob(mysub($filter -&gt; cumulative_output));
                       &quot;Hi there &gt; &quot;
                     });
    </pre> <p>Note that when rlwrap is run in --multi-line mode the echo handler will still only handle the first echo line. The remainder will generally be echoed back preceded by a continuation prompt; it is up to the output handler what to do with it.</p> </dd> 
<dt>$handler = $f -&gt; signal_handler, $f -&gt; signal_handler(\&amp;handler)</dt> 
<dd>As <b>rlwrap</b> is transparent to signals, signals get passed on to <i>command</i>. This handler gets called (as handler($signo)) for signals SIGHUP, SIGINT, SIGQUIT, SIGTERM, SIGCONT, SIGUSR1, SIGUSR2, and SIGWINCH, before the signal is delivered. It receives (and should return) $signo as a string. The returned signal is delivered to <i>command</i>; return &quot;0&quot; to ignore the signal altogether. Output can be written out-of-band (to <b>rlwrap</b>) or cloak_and_dagger (to <i>command</i>, see below)</dd> 
<dt>$handler = $f -&gt; message_handler, $f -&gt; message_handler(\&amp;handler)</dt> 
<dd>This handler gets called (as handler($message, $tag)) for every incoming message, and every tag (including out-of-band tags), before all other handlers. Its return value is ignored, but it may be useful for logging and debugging purposes. The $tag is an integer that can be converted to a tag name by the 'tag2name' method</dd>
</dl> <h3>OTHER METHODS</h3>
<dl> 
<dt>$f -&gt; help_text(&quot;Usage...&quot;)</dt> 
<dd>Set the help text for this filter. It will be displayed by rlwrap -z &lt;filter&gt;. The second line of the help text is used by &quot;rlwrap -z listing&quot;; it should be a short description of what the filter does.</dd> 
<dt>$f -&gt; minimal_rlwrap_version(&quot;x.yy&quot;)</dt> 
<dd>Die unless rlwrap is version x.yy or newer</dd> 
<dt>$dir = $f -&gt; cwd</dt> 
<dd>return the name of <i>command</i>'s current working directory. This uses the /proc filesystem, and may only work on newer linux systems (on older linux and on Solaris, it will return something like &quot;/proc/12345/cwd&quot;, useful to find the contents of <i>command</i>'s working directory, but not its name)</dd> 
<dt>$text = $f -&gt; cumulative_output</dt> 
<dd>return the current cumulative output. All (untreated) output gets appended to the cumulative output after the output_handler has been called. The cumulative output starts with a fresh slate with every OUTPUT message that directly follows an INPUT message (ignoring out-of-band messages and rejected prompts) <p>When necessary (i.e. when <b>rlwrap</b> is in &quot;impatient mode&quot;) the prompt is removed from $filter-&gt;cumulative_output by the time the prompt handler is called.</p> </dd> 
<dt>$tag = $f -&gt; previous_tag</dt> 
<dd>The tag of the last preceding in-band message. A tag is an integer between 0 and 255, its name can be found with the following method:</dd> 
<dt>$name = $f -&gt; tag2name($tag)</dt> 
<dd>Convert the tag (an integer) to its name (e.g. &quot;TAG_PROMPT&quot;)</dd> 
<dt>$name = $f -&gt; name2tag($tag)</dt> 
<dd>Convert a valid tag name like &quot;TAG_PROMPT&quot; to a tag (an integer)</dd> 
<dt>$f -&gt; send_output_oob($text)</dt> 
<dd>Make rlwrap display $text. $text is sent &quot;out-of-band&quot; : <b>rlwrap</b> will not see it until just after it has sent the next message to the filter</dd> 
<dt>$f -&gt; send_ignore_oob($text)</dt> 
<dd>Send an out-of-band TAG_IGNORE message to rlwrap. <b>rlwrap</b> will silently discard it, but it can be useful when debugging filters</dd> 
<dt>$f -&gt; tweak_readline_oob($readline_function, @parameters)</dt> 
<dd>Send a specially formatted out-of-band message in order to tweak readline (i.e. to make <b>rlwrap</b> call a <b>readline</b> function or set a <b>readline</b> variable). See the GNU <b>Readline</b> documentation for details. <p>At this moment, the following tweaks are recognised:</p>  <pre>    $filter -&gt; tweak_readline_oob(&quot;rl_variable_bind&quot;, $rl_variable_name, $value);
    # ... only for bindable readline variables like those in .inputrc
    $filter -&gt; tweak_readline_oob(&quot;rl_completer_word_break_characters&quot;, $chars);
    $filter -&gt; tweak_readline_oob(&quot;rl_completer_quote_characters&quot;, $chars);
    $filter -&gt; tweak_readline_oob(&quot;rl_filename_completion_desired&quot;, &quot;0&quot; or &quot;1&quot;);
    </pre> <p>The parameters should not contain &quot;::&quot; (two consecutive colons). This method can be called at any moment, even before $filter -&gt; run</p> </dd> 
<dt>$f -&gt; add_to_completion_list(@words)</dt> 
 
<dt>$f -&gt; remove_from_completion_list(@words)</dt> 
<dd>Permanently add or remove the words in @words to/from rlwrap's completion list.</dd> 
<dt>$f -&gt; cloak_and_dagger($question, $prompt, $timeout);</dt> 
<dd>Send $question to <i>command</i>'s input and read back everything that comes back until $prompt is seen at &quot;end-of-chunk&quot;, or no new chunks arrive for $timeout seconds, whichever comes first. Return the response (without the final $prompt). <b>rlwrap</b> remains completely unaware of this conversation.</dd> 
<dt>$f -&gt; cloak_and_dagger_verbose($verbosity)</dt> 
<dd>If $verbosity evaluates to a true value, make rlwrap print all questions sent to <i>command</i> by the &quot;cloak_and_dagger&quot; method, and <i>command</i>'s responses. By default, $verbosity = 0; setting it to 1 will mess up the screen but greatly facilitate the (otherwise rather tricky) use of &quot;cloak_and_dagger&quot;</dd> 
<dt>$self -&gt; prompt_rejected</dt> 
<dd>A special text (&quot;_THIS_CANNOT_BE_A_PROMPT_&quot;) to be returned by a prompt handler to &quot;reject&quot; the prompt. This will make rlwrap skip cooking the prompt. $self-&gt;previous_tag and $self-&gt;cumulative_output will not be touched.</dd> 
<dt>$text = $f -&gt; prompts_are_never_empty($val)</dt> 
<dd>If $val evaluates to a true value, automatically reject empty prompts.</dd> 
<dt>$f -&gt; command_line</dt> 
<dd>In scalar context: the rlwrapped command and its arguments as a string (&quot;command -v blah&quot;) in list context: the same as a list (&quot;command&quot;, &quot;-v&quot;, &quot;blah&quot;)</dd> 
<dt>$f -&gt; running_under_rlwrap</dt> 
<dd>Whether the filter is run by <b>rlwrap</b>, or directly from the command line</dd> 
<dt>$f -&gt; run</dt> 
<dd>Start an event loop that reads rlwrap's messages from the input pipe, calls the appropriate handlers and writes the result to the output pipe. This method never returns.</dd>
</dl> <h2>LOW LEVEL PROTOCOL</h2>
<p><b>rlwrap</b> communicates with a filter through messages consisting of a tag byte (TAG_OUTPUT, TAG_PROMPT etc. - to inform the filter of what is being sent), an unsigned 32-bit integer containing the length of the message, the message text and an extra newline. For every message sent, rlwrap expects, and waits for an answer message with the same tag. Sending back a different (in-band) tag is an error and instantly kills rlwrap, though filters may precede their answer message with &quot;out-of-band&quot; messages to output text (TAG_OUTPUT_OUT_OF_BAND), report errors (TAG_ERROR), and to manipulate the completion word list (TAG_ADD_TO_COMPLETION_LIST and TAG_REMOVE_FROM_COMPLETION_LIST) Out-of-band messages are not serviced by <b>rlwrap</b> until right after it has sent the next in-band message - the communication with the filter is synchronous and driven by rlwrap.</p>
<p>Messages are received and sent via two pipes. STDIN, STDOUT and STDERR are still connected to the user's terminal, and you can read and write them directly, though this may mess up the screen and confuse the user unless you are careful. A filter can even communicate with the rlwrapped command behind rlwrap's back (cf the <b>cloak_and_dagger()</b> method)</p>
<p>The protocol uses the following tags (tags &gt; 128 are out-of-band)</p>

<pre> TAG_INPUT       0
 TAG_OUTPUT      1
 TAG_HISTORY     2
 TAG_COMPLETION  3
 TAG_PROMPT      4
 TAG_HOTKEY      5
 TAG_SIGNAL      6
 TAG_WHAT_ARE_YOUR_INTERESTS     127
 TAG_IGNORE                      251
 TAG_ADD_TO_COMPLETION_LIST      252
 TAG_REMOVE_FROM_COMPLETION_LIST 253
 TAG_OUTPUT_OUT_OF_BAND          254
 TAG_ERROR                       255
</pre>
<p>To see how this works, you can eavesdrop on the protocol using the <b>logger</b> filter.</p>
<p>The constants TAG_INPUT, ... are exported by the RlwrapFilter.pm module.</p>
<p>TAG_WHAT_ARE_YOUR_INTERESTS is only ever used internally, to prevent the exchange of messages that won't be handled by the filter anyway. It will be seen by the general message handler, and therefore show up (exactly once, at program start) in the output of e.g. the <b>logger</b> filter.</p> <h2>SIGNALS</h2>
<p>As STDIN is still connected to the users teminal, one might expect the filter to receive SIGINT, SIGTERM, SIGTSTP directly from the terminal driver if the user presses CTRL-C, CTRL-Z etc Normally, we don't want this - it would confuse rlwrap, and the user (who thinks she is talking straight to the rlwapped command) probably meant those signals to be sent to the command itself. For this reason the filter starts with all signals blocked.</p>
<p>Filters that interact with the users terminal (e.g. to run a pager) should unblock signals like SIGTERM, SIGWINCH.</p> <h2>FILTER LIFETIME</h2>
<p>The filter is started by <b>rlwrap</b> after <i>command</i>, and stays alive as long as <b>rlwrap</b> runs. Filter methods are immediately usable. When <i>command</i> exits, the filter stays around for a little longer in order to process <i>command</i>'s last words. As calling the cwd and cloak_and_dagger methods at that time will make the filter die with an error, it may be advisable to wrap those calls in eval{}</p>
<p>If a filter calls <b>die()</b> it will send an (out-of-band) TAG_ERROR message to rlwrap before exiting. rlwrap will then report the message and exit (just after its next in-band message - out-of-band messages are not always processed immediately)</p>
<p><b>die()</b> within an <b>eval()</b> sets $@ as usual.</p> <h2>ENVIRONMENT</h2>
<p>Before calling a filter, <b>rlwrap</b> sets the following environment variables:</p>

<pre>    RLWRAP_FILTERDIR      directory where RlwrapFilter.pm and most filters live (set by rlwrap, can be
                          overridden by the user before calling rlwrap)
    PATH                  rlwrap automatically adds $RLWRAP_FILTERDIR to the front of filter's PATH
    RLWRAP_VERSION        rlwrap version (e.g. &quot;0.35&quot;)
    RLWRAP_COMMAND_PID    process ID of the rlwrapped command
    RLWRAP_COMMAND_LINE   command line of the rlwrapped command
    RLWRAP_IMPATIENT      whether rlwrap is in &quot;impatient mode&quot; (cf rlwrap (1)). In impatient mode,
                          the candidate prompt is filtered through the output handler (and displayed before
                          being overwritten by the cooked prompt).
    RLWRAP_INPUT_PIPE_FD  File descriptor of input pipe. For internal use only
    RLWRAP_OUTPUT_PIPE_FD File descriptor of output pipe. For internal use only
    RLWRAP_MASTER_PTY_FD  File descriptor of command's pty.
    RLWRAP_BREAK_CHARS    The characters rlwrap considers word-breaking (cf. the --break-chars option in rlwrap (1))
    RLWRAP_DEBUG          The value of the --debug (-d) option given to rlwrap
</pre> <h2>DEBUGGING FILTERS</h2>
<p>While RlwrapFilter.pm makes it easy to write simple filters, debugging them can be a problem. A couple of useful tricks:</p> <h3>LOGGING</h3>
<p>When running a filter, the in- and outgoing messages can be logged by the <b>logger</b> filter, using a pipeline:</p>

<pre>  rlwrap -z 'pipeline logger incoming : my_filter : logger outgoing' command
</pre> <h3>RUNNING WITHOUT <b>rlwrap</b></h3>
<p>When called by rlwrap, filters get their input from $RLWRAP_INPUT_PIPE_FD and write their output to $RLWRAP_OUTPUT_PIPE_FD, and expect and write messages consisting of a tag byte, a 32-bit length and the message proper. This is not terribly useful when running a filter directly from the command line (outside rlwrap), even if we set the RLWRAP_*_FD ourselves.</p>
<p>Therefore, when run directly from the command line, a filter expects input messages on its standard input of the form</p>

<pre>  TAG_PROMPT myprompt &gt;
</pre>
<p>(i.a. a tag name, one space and a message followed by a newline. The message will not contain the final newline) and it will respond in the same way on its standard output. Of course, <b>rlwrap</b> can help with the tedious typing of tag names:</p>

<pre>  rlwrap -f tagnames filter_to_be_debugged
</pre>
<p>Because <b>rlwrap</b> cannot put TABs and newlines in input lines, filters will convert '\t' and '\n' into TAB and newline when run directly from the command line.</p> <h2>SEE ALSO</h2>
<p><b>rlwrap</b> (1), <b>readline</b> (3)</p>
