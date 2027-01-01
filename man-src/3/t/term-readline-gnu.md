---
title: "Term::ReadLine::Gnu(3)"
name: "term-readline-gnu"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-readline-gnu/"
description: "Term::ReadLine::Gnu – Perl extension for the GNU Readline/History Library"
---

<p>Term::ReadLine::Gnu – Perl extension for the GNU Readline/History Library</p> <h2>SYNOPSIS</h2>
<pre><code>  use Term::ReadLine;   # Do not "use Term::ReadLine::Gnu;"
  $term = new Term::ReadLine 'ProgramName';
  while ( defined ($_ = $term-&gt;readline('prompt&gt;')) ) {
    ...
  }</code></pre><h2>DESCRIPTION</h2> <h3>Overview</h3>
<p>This is an implementation of Term::ReadLine &lt;http://search.cpan.org/dist/Term-ReadLine/&gt; using the GNU Readline/History Library &lt;https://tiswww.cwru.edu/php/chet/readline/rltop.html&gt;.</p>
<p>For basic functions object oriented interface is provided. These are described in the section &quot;Standard Methods&quot; and &quot;&quot;Term::ReadLine::Gnu&quot; Functions&quot;.</p>
<p>This package also has the interface with the almost all functions and variables which are documented in the GNU Readline/History Library Manual. They are documented in the section &quot;&quot;Term::ReadLine::Gnu&quot; Functions&quot; and &quot;&quot;Term::ReadLine::Gnu&quot; Variables&quot; briefly. For further details of the GNU Readline/History Library, see GNU Readline Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/readline.html&gt; and GNU History Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/history.html&gt;.</p>
<p>There are some &quot;Term::ReadLine::Gnu&quot; original features. They are described in the section &quot;&quot;Term::ReadLine::Gnu&quot; Specific Features&quot;</p>
<p>The sample programs under <i>eg/</i> directory and test programs under <i>t/</i> directory in the &quot;Term::ReadLine::Gnu&quot; distribution &lt;http://search.cpan.org/dist/Term-ReadLine-Gnu/&gt; include many examples of this module. See <i>eg/README.md</i> for details on <i>eg/</i> directory.</p> <h3>Standard Methods</h3>
<p>These are standard methods defined by Term::ReadLine &lt;http://search.cpan.org/dist/Term-ReadLine/&gt;.</p>
<dl> 
<dt>&quot;ReadLine&quot;</dt> 
<dd>returns the actual package that executes the commands. If this package is being used, &quot;Term::ReadLine::Gnu&quot; is returned.</dd> 
<dt>&quot;new(NAME,[IN,OUT])&quot;</dt> 
<dd>returns the handle for subsequent calls to following functions. Argument is the name of the application. Optionally can be followed by two arguments for &quot;IN&quot; and &quot;OUT&quot; file handles. These arguments should be globs.</dd> 
<dt>&quot;readline(PROMPT[,PREPUT])&quot;</dt> 
<dd>gets an input line, with actual &quot;GNU Readline&quot; support. Trailing newline is removed. Returns &quot;undef&quot; on &quot;EOF&quot;. &quot;PREPUT&quot; is an optional argument meaning the initial value of input. <p>The optional argument &quot;PREPUT&quot; is granted only if the value &quot;preput&quot; is in &quot;Features&quot;.</p> <p>&quot;PROMPT&quot; may include some escape sequences. Use &quot;RL_PROMPT_START_IGNORE&quot; to begin a sequence of non-printing characters, and &quot;RL_PROMPT_END_IGNORE&quot; to end the sequence.</p> </dd> 
<dt>&quot;AddHistory(LINE1, LINE2, ...)&quot;</dt> 
<dd>adds the lines to the history of input, from where it can be used if the actual &quot;readline&quot; is present.</dd> 
<dt>&quot;IN&quot;, &quot;OUT&quot;</dt> 
<dd>return the file handles for input and output or &quot;undef&quot; if &quot;readline&quot; input and output cannot be used for Perl.</dd> 
<dt>MinLine([MAX])</dt> 
<dd>If argument &quot;MAX&quot; is specified, it is an advice on minimal size of line to be included into history. &quot;undef&quot; means do not include anything into history. Returns the old value.</dd> 
<dt>&quot;findConsole&quot;</dt> 
<dd>returns an array with two strings that give most appropriate names for files for input and output using conventions &quot;&lt;$in&quot;, &quot;&gt;$out&quot;.</dd> 
<dt>&quot;Attribs&quot;</dt> 
<dd>returns a reference to a hash which describes internal configuration (variables) of the package. Names of keys in this hash conform to standard conventions with the leading &quot;rl_&quot; stripped. <p>See section &quot;&quot;Term::ReadLine::Gnu&quot; Variables&quot; for supported variables.</p> </dd> 
<dt>&quot;Features&quot;</dt> 
<dd>Returns a reference to a hash with keys being features present in current implementation. Several optional features are used in the minimal interface: &quot;appname&quot; should be present if the first argument to &quot;new&quot; is recognized, and &quot;minline&quot; should be present if &quot;MinLine&quot; method is not dummy. &quot;autohistory&quot; should be present if lines are put into history automatically (maybe subject to &quot;MinLine&quot;), and &quot;addHistory&quot; if &quot;AddHistory&quot; method is not dummy. &quot;preput&quot; means the second argument to &quot;readline&quot; method is processed. &quot;getHistory&quot; and &quot;setHistory&quot; denote that the corresponding methods are present. &quot;tkRunning&quot; denotes that a Tk application may run while ReadLine is getting input.</dd> 
<dt>&quot;tkRunning&quot;</dt> 
<dd>makes Tk event loop run when waiting for user input (i.e., during &quot;readline&quot; method).</dd> 
<dt>&quot;event_loop&quot;</dt> 
<dd>See the description of &quot;event_loop&quot; on Term::ReadLine &lt;http://search.cpan.org/dist/Term-ReadLine/&gt;.</dd> 
<dt>&quot;ornaments&quot;</dt> 
<dd>makes the command line stand out by using termcap data. The argument to &quot;ornaments&quot; should be 0, 1, or a string of a form &quot;aa,bb,cc,dd&quot;. Four components of this string should be names of <i>terminal capacities</i>, first two will be issued to make the prompt standout, last two to make the input line standout.</dd> 
<dt>&quot;newTTY&quot;</dt> 
<dd>takes two arguments which are input filehandle and output filehandle. Switches to use these filehandles.</dd> 
<dt>&quot;enableUTF8&quot;</dt> 
<dd>Enables UTF-8 support. <p>If STDIN is in UTF-8 by the &quot;-C&quot; command-line switch or &quot;PERL_UNICODE&quot; environment variable, or &quot;IN&quot; file handle has &quot;utf8&quot; IO layer, then UTF-8 support is also enabled. In other cases you need this &quot;enableUTF8&quot; method.</p> <p>This is an original method of &quot;Term::ReadLine:Gnu&quot;.</p> </dd>
</dl> <h3>&quot;Term::ReadLine::Gnu&quot; Functions</h3>
<p>All these GNU Readline/History Library functions supported are callable via method interface and have names which conform to standard conventions with the leading &quot;rl_&quot; stripped. For example rl_foo() function is called as &quot;$term-&gt;foo()&quot;.</p>
<p>The titles of the following sections are same as the titles of the corresponding sections in the &quot;Programming with GNU Readline&quot; section in the GNU Readline Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/readline.html&gt;. Refer them for further details.</p>
<p>Although it is preferred to use method interface, most methods have lower level functions in &quot;Term::ReadLine::Gnu::XS&quot; package. To use them a full qualified name is required.</p>
<p><i>Basic Behavior</i></p>
<p>The function readline() prints a prompt and then reads and returns a single line of text from the user.</p>

<pre>        $_ = $term-&gt;readline('Enter a line: ');
</pre>
<p>You can change key-bindings using &quot;bind_key(KEY, FUNCTION [,MAP])&quot; function. The first argument, &quot;KEY&quot;, is the character that you want bind. The second argument, &quot;FUNCTION&quot;, is the function to call when &quot;KEY&quot; is pressed. The &quot;FUNCTION&quot; can be a reference to a Perl function (see &quot;Custom Functions&quot;) or a &quot;named function&quot; named by add_defun() function or commands described in the &quot;Bindable Readline Commands&quot; section in the GNU Readline Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/readline.html&gt;.</p>

<pre>        $term-&gt;bind_key(ord &quot;\ci, 'tab-insert');
</pre>
<p>The above example binds Control-I to the 'tab-insert' command.</p>
<p><i>Custom Functions</i></p>
<p>You can write new functions using Perl. The calling sequence for a command foo looks like</p>

<pre>        sub foo ($count, $key) { ... }
</pre>
<p>where $count is the numeric argument (or 1 if defaulted) and $key is the key that invoked this function.</p>
<p>Here is an example;</p>

<pre>        sub reverse_line {              # reverse a whole line
            my($count, $key) = @_;      # ignored in this sample function
            $t-&gt;modifying(0, $a-&gt;{end}); # save undo information
            $a-&gt;{line_buffer} = reverse $a-&gt;{line_buffer};
        }
</pre>
<p>See the &quot;Writing a New Function&quot; section in the GNU Readline Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/readline.html&gt; for further details.</p>
<p><i>Readline Convenience Functions</i></p>
<p>Naming a Function</p>
<dl> 
<dt>&quot;add_defun(NAME, FUNCTION [,KEY=-1])&quot;</dt> 
<dd>Add name to a Perl function &quot;FUNCTION&quot;. If optional argument &quot;KEY&quot; is specified, bind it to the &quot;FUNCTION&quot;. Returns reference to &quot;FunctionPtr&quot;.  <pre>  Example:
        # name `reverse-line' to a function reverse_line(),
        # and bind it to &quot;\C-t&quot;
        $term-&gt;add_defun('reverse-line', \&amp;reverse_line, ord &quot;\ct&quot;);
    </pre> </dd>
</dl>
<p>Selecting a Keymap</p>
<dl> 
<dt>&quot;make_bare_keymap&quot;</dt> 
<dd> <pre>        Keymap  rl_make_bare_keymap()
    </pre> </dd> 
<dt>copy_keymap(MAP)</dt> 
<dd> <pre>        Keymap  rl_copy_keymap(Keymap|str map)
    </pre> </dd> 
<dt>&quot;make_keymap&quot;</dt> 
<dd> <pre>        Keymap  rl_make_keymap()
    </pre> </dd> 
<dt>discard_keymap(MAP)</dt> 
<dd> <pre>        Keymap  rl_discard_keymap(Keymap|str map)
    </pre> </dd> 
<dt>free_keymap(MAP)</dt> 
<dd> <pre>        void    rl_free_keymap(Keymap|str map)
    </pre> </dd> 
<dt>empty_keymap(MAP)</dt> 
<dd> <pre>        int     rl_empty_keymap(Keymap|str map)                 # GRL 8.0
    </pre> </dd> 
<dt>&quot;get_keymap&quot;</dt> 
<dd> <pre>        Keymap  rl_get_keymap()
    </pre> </dd> 
<dt>set_keymap(MAP)</dt> 
<dd> <pre>        Keymap  rl_set_keymap(Keymap|str map)
    </pre> </dd> 
<dt>get_keymap_by_name(NAME)</dt> 
<dd> <pre>        Keymap  rl_get_keymap_by_name(str name)
    </pre> </dd> 
<dt>get_keymap_name(MAP)</dt> 
<dd> <pre>        str     rl_get_keymap_name(Keymap map)
    </pre> </dd> 
<dt>&quot;set_keymap_name(NAME, MAP)&quot;</dt> 
<dd> <pre>        int     rl_set_keymap_name(str name, Keymap|str map)    # GRL 8.0
    </pre> </dd>
</dl>
<p>Binding Keys</p>
<dl> 
<dt>&quot;bind_key(KEY, FUNCTION [,MAP])&quot;</dt> 
<dd> <pre>        int     rl_bind_key(int key, FunctionPtr|str function,
                            Keymap|str map = rl_get_keymap())
    </pre> <p>Bind &quot;KEY&quot; to the &quot;FUNCTION&quot;. &quot;FUNCTION&quot; is the name added by the &quot;add_defun&quot; method. If optional argument &quot;MAP&quot; is specified, binds in &quot;MAP&quot;. Returns non-zero in case of error.</p> </dd> 
<dt>&quot;bind_key_if_unbound(KEY, FUNCTION [,MAP])&quot;</dt> 
<dd> <pre>        int     rl_bind_key_if_unbound(int key, FunctionPtr|str function,
                                       Keymap|str map = rl_get_keymap()) # GRL 5.0
    </pre> </dd> 
<dt>&quot;unbind_key(KEY [,MAP])&quot;</dt> 
<dd> <pre>        int     rl_unbind_key(int key, Keymap|str map = rl_get_keymap())
    </pre> <p>Bind &quot;KEY&quot; to the null function. Returns non-zero in case of error.</p> </dd> 
<dt>&quot;unbind_function(FUNCTION [,MAP])&quot;</dt> 
<dd> <pre>        int     rl_unbind_function(FunctionPtr|str function,
                                   Keymap|str map = rl_get_keymap())
    </pre> </dd> 
<dt>&quot;unbind_command(COMMAND [,MAP])&quot;</dt> 
<dd> <pre>        int     rl_unbind_command(str command,
                                  Keymap|str map = rl_get_keymap())
    </pre> </dd> 
<dt>&quot;bind_keyseq(KEYSEQ, FUNCTION [,MAP])&quot;</dt> 
<dd> <pre>        int     rl_bind_keyseq(str keyseq, FunctionPtr|str function,
                               Keymap|str map = rl_get_keymap()) # GRL 5.0
    </pre> </dd> 
<dt>&quot;set_key(KEYSEQ, FUNCTION [,MAP])&quot;</dt> 
<dd> <pre>        int     rl_set_key(str keyseq, FunctionPtr|str function,
                           Keymap|str map = rl_get_keymap())    # GRL 4.2
    </pre> </dd> 
<dt>&quot;bind_keyseq_if_unbound(KEYSEQ, FUNCTION [,MAP])&quot;</dt> 
<dd> <pre>        int     rl_bind_keyseq_if_unbound(str keyseq, FunctionPtr|str function,
                                          Keymap|str map = rl_get_keymap()) # GRL 5.0
    </pre> </dd> 
<dt>&quot;generic_bind(TYPE, KEYSEQ, DATA, [,MAP])&quot;</dt> 
<dd> <pre>        int     rl_generic_bind(int type, str keyseq,
                                FunctionPtr|Keymap|str data,
                                Keymap|str map = rl_get_keymap())
    </pre> </dd> 
<dt>parse_and_bind(LINE)</dt> 
<dd> <pre>        void    rl_parse_and_bind(str line)
    </pre> <p>Parse &quot;LINE&quot; as if it had been read from the <i>~/.inputrc</i> file and perform any key bindings and variable assignments found. For further detail see GNU Readline Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/readline.html&gt;.</p> </dd> 
<dt>read_init_file([FILENAME])</dt> 
<dd> <pre>        int     rl_read_init_file(str filename = '~/.inputrc')
    </pre> </dd>
</dl>
<p>Associating Function Names and Bindings</p>
<dl> 
<dt>named_function(NAME)</dt> 
<dd> <pre>        FunctionPtr rl_named_function(str name)
    </pre> </dd> 
<dt>get_function_name(FUNCTION)</dt> 
<dd> <pre>        str     rl_get_function_name(FunctionPtr function)      # TRG original
    </pre> </dd> 
<dt>&quot;function_of_keyseq(KEYSEQ [,MAP])&quot;</dt> 
<dd> <pre>        (FunctionPtr|Keymap|str data, int type)
                rl_function_of_keyseq(str keyseq,
                                      Keymap|str map = rl_get_keymap())
    </pre> </dd> 
<dt>&quot;trim_arg_from_keyseq(KEYSEQ [,MAP])&quot;</dt> 
<dd> <pre>        int     rl_trim_arg_from_keyseq(str keyseq,
                                        Keymap|str map = rl_get_keymap()) # GRL 8.2
    </pre> </dd> 
<dt>&quot;invoking_keyseqs(FUNCTION [,MAP])&quot;</dt> 
<dd> <pre>        (@str)  rl_invoking_keyseqs(FunctionPtr|str function,
                                    Keymap|str map = rl_get_keymap())
    </pre> </dd> 
<dt>&quot;print_keybinding(NAME [MAP [,READABLE]])&quot;</dt> 
<dd> <pre>        void    rl_print_keybinding(str name,
                                    Keymap|str map = rl_get_keymap(),
                                    int readable = 0)             # GRL 8.3
    </pre> </dd> 
<dt>function_dumper([READABLE])</dt> 
<dd> <pre>        void    rl_function_dumper(int readable = 0)
    </pre> </dd> 
<dt>&quot;list_funmap_names&quot;</dt> 
<dd> <pre>        void    rl_list_funmap_names()
    </pre> </dd> 
<dt>&quot;funmap_names&quot;</dt> 
<dd> <pre>        (@str)  rl_funmap_names()
    </pre> </dd> 
<dt>&quot;add_funmap_entry(NAME, FUNCTION)&quot;</dt> 
<dd> <pre>        int     rl_add_funmap_entry(char *name, FunctionPtr|str function)
    </pre> </dd>
</dl>
<p>Allowing Undoing</p>
<dl> 
<dt>&quot;begin_undo_group&quot;</dt> 
<dd> <pre>        int     rl_begin_undo_group()
    </pre> </dd> 
<dt>&quot;end_undo_group&quot;</dt> 
<dd> <pre>        int     rl_end_undo_group()
    </pre> </dd> 
<dt>&quot;add_undo(WHAT, START, END, TEXT)&quot;</dt> 
<dd> <pre>        int     rl_add_undo(int what, int start, int end, str text)
    </pre> </dd> 
<dt>&quot;free_undo_list&quot;</dt> 
<dd> <pre>        void    rl_free_undo_list()
    </pre> </dd> 
<dt>&quot;do_undo&quot;</dt> 
<dd> <pre>        int     rl_do_undo()
    </pre> </dd> 
<dt>&quot;modifying([START [,END]])&quot;</dt> 
<dd> <pre>        int     rl_modifying(int start = 0, int end = rl_end)
    </pre> </dd>
</dl>
<p>Redisplay</p>
<dl> 
<dt>&quot;redisplay&quot;</dt> 
<dd> <pre>        void    rl_redisplay()
    </pre> </dd> 
<dt>&quot;forced_update_display&quot;</dt> 
<dd> <pre>        int     rl_forced_update_display()
    </pre> </dd> 
<dt>&quot;on_new_line&quot;</dt> 
<dd> <pre>        int     rl_on_new_line()
    </pre> </dd> 
<dt>&quot;on_new_line_with_prompt&quot;</dt> 
<dd> <pre>        int     rl_on_new_line_with_prompt()                    # GRL 4.1
    </pre> </dd> 
<dt>clear_visible_line()</dt> 
<dd> <pre>        int     rl_clear_visible_line()                         # GRL 7.0
    </pre> </dd> 
<dt>&quot;reset_line_state&quot;</dt> 
<dd> <pre>        int     rl_reset_line_state()
    </pre> </dd> 
<dt>&quot;crlf&quot;</dt> 
<dd> <pre>        int     rl_crlf()
    </pre> </dd> 
<dt>show_char(C)</dt> 
<dd> <pre>        int     rl_show_char(int c)
    </pre> </dd> 
<dt>&quot;message(FMT[, ...])&quot;</dt> 
<dd> <pre>        int     rl_message(str fmt, ...)
    </pre> </dd> 
<dt>&quot;clear_message&quot;</dt> 
<dd> <pre>        int     rl_clear_message()
    </pre> </dd> 
<dt>&quot;save_prompt&quot;</dt> 
<dd> <pre>        void    rl_save_prompt()
    </pre> </dd> 
<dt>&quot;restore_prompt&quot;</dt> 
<dd> <pre>        void    rl_restore_prompt()
    </pre> </dd> 
<dt>expand_prompt(PROMPT)</dt> 
<dd> <pre>        int     rl_expand_prompt(str prompt)
    </pre> </dd> 
<dt>set_prompt(PROMPT)</dt> 
<dd> <pre>        int     rl_set_prompt(const str prompt)                 # GRL 4.2
    </pre> </dd>
</dl>
<p>Modifying Text</p>
<dl> 
<dt>insert_text(TEXT)</dt> 
<dd> <pre>        int     rl_insert_text(str text)
    </pre> </dd> 
<dt>&quot;delete_text([START [,END]])&quot;</dt> 
<dd> <pre>        int     rl_delete_text(int start = 0, int end = rl_end)
    </pre> </dd> 
<dt>&quot;copy_text([START [,END]])&quot;</dt> 
<dd> <pre>        str     rl_copy_text(int start = 0, int end = rl_end)
    </pre> </dd> 
<dt>&quot;kill_text([START [,END]])&quot;</dt> 
<dd> <pre>        int     rl_kill_text(int start = 0, int end = rl_end)
    </pre> </dd> 
<dt>&quot;replace_line(TEXT [,CLEAR_UNDO])&quot;</dt> 
<dd> <pre>        int     rl_replace_line(str text, int clear_undo = 0)   # GRL 4.3
    </pre> </dd> 
<dt>push_macro_input(MACRO)</dt> 
<dd> <pre>        int     rl_push_macro_input(str macro)
    </pre> </dd>
</dl>
<p>Character Input</p>
<dl> 
<dt>&quot;read_key&quot;</dt> 
<dd> <pre>        int     rl_read_key()
    </pre> </dd> 
<dt>getc(STREAM)</dt> 
<dd> <pre>        int     rl_getc(FILE *STREAM)
    </pre> </dd> 
<dt>stuff_char(C)</dt> 
<dd> <pre>        int     rl_stuff_char(int c)
    </pre> </dd> 
<dt>execute_next(C)</dt> 
<dd> <pre>        int     rl_execute_next(int c)
    </pre> </dd> 
<dt>clear_pending_input()</dt> 
<dd> <pre>        int     rl_clear_pending_input()                        # GRL 4.2
    </pre> </dd> 
<dt>set_keyboard_input_timeout(uSEC)</dt> 
<dd> <pre>        int     rl_set_keyboard_input_timeout(int usec)         # GRL 4.2
    </pre> </dd> 
<dt>&quot;set_timeout(SECS, USECS)&quot;</dt> 
<dd> <pre>        int     rl_set_timeout(int secs, int usecs)             # GRL 8.2
    </pre> </dd> 
<dt>clear_timeout()</dt> 
<dd> <pre>        int     rl_clear_timeout()                              # GRL 8.2
    </pre> </dd> 
<dt>timeout_remaining()</dt> 
<dd> <pre>        int     rl_timeout_remaining()          # scalar context, GRL 8.2
        (int ret, int secs, int usecs)  rl_timeout_remaining()  # array context
    </pre> </dd>
</dl>
<p>Terminal Management</p>
<dl> 
<dt>prep_terminal(META_FLAG)</dt> 
<dd> <pre>        void    rl_prep_terminal(int META_FLAG)
    </pre> </dd> 
<dt>deprep_terminal()</dt> 
<dd> <pre>        void    rl_deprep_terminal()
    </pre> </dd> 
<dt>tty_set_default_bindings([MAP])</dt> 
<dd> <pre>        void    rl_tty_set_default_bindings([Keymap|str map = rl_get_keymap()]) # GRL 4.0
    </pre> </dd> 
<dt>tty_unset_default_bindings([MAP])</dt> 
<dd> <pre>        void    rl_tty_unset_default_bindings([Keymap|str map = rl_get_keymap()]) # GRL 5.0
    </pre> </dd> 
<dt>tty_set_echoing(VALUE)</dt> 
<dd> <pre>        int     rl_tty_set_echoing(int value)                   # GRL 7.0
    </pre> </dd> 
<dt>reset_terminal([TERMINAL_NAME])</dt> 
<dd> <pre>        int     rl_reset_terminal(str terminal_name = getenv($TERM))
    </pre> </dd>
</dl>
<p>Utility Functions</p>
<dl> 
<dt>SETSTATE(READLINE_STATE)</dt> 
<dd> <pre>        int  RL_SETSTATE(int)                                   # GRL 6.0
    </pre> </dd> 
<dt>UNSETSTATE(READLINE_STATE)</dt> 
<dd> <pre>        int  RL_UNSETSTATE(int)                                 # GRL 6.0
    </pre> </dd> 
<dt>ISSTATE(READLINE_STATE)</dt> 
<dd> <pre>        int  RL_ISSTATE(int)                                    # GRL 6.0
    </pre> </dd> 
<dt>save_state(READLINE_STATE)</dt> 
<dd> <pre>        READLINE_STATE  rl_save_state()                         # GRL 6.0
    </pre> </dd> 
<dt>restore_state(READLINE_STATE)</dt> 
<dd> <pre>        int     rl_restore_state(READLINE_STATE)                # GRL 6.0
    </pre> </dd> 
<dt>free(MEM)</dt> 
<dd> <pre>        Not implemented since not required for Perl.
        int     rl_free(void *mem)                              # GRL 6.0
    </pre> </dd> 
<dt>extend_line_buffer(LEN)</dt> 
<dd> <pre>        Not implemented since not required for Perl.
        int     rl_extend_line_buffer(int len)
    </pre> </dd> 
<dt>&quot;initialize&quot;</dt> 
<dd> <pre>        int     rl_initialize()
    </pre> </dd> 
<dt>&quot;ding&quot;</dt> 
<dd> <pre>        int     rl_ding()
    </pre> </dd> 
<dt>alphabetic(C)</dt> 
<dd> <pre>        int     rl_alphabetic(int C)                            # GRL 4.2
    </pre> </dd> 
<dt>&quot;display_match_list(MATCHES [,LEN [,MAX]])&quot;</dt> 
<dd> <pre>        void    rl_display_match_list(\@matches, len = $#maches, max) # GRL 4.0
    </pre> <p>Since the first element of an array @matches as treated as a possible completion, it is not displayed. See the descriptions of completion_matches(). When &quot;MAX&quot; is omitted, the max length of an item in @matches is used.</p> </dd>
</dl>
<p>Miscellaneous Functions</p>
<dl> 
<dt>&quot;macro_bind(KEYSEQ, MACRO [,MAP])&quot;</dt> 
<dd> <pre>        int     rl_macro_bind(const str keyseq, const str macro, Keymap map)
    </pre> </dd> 
<dt>macro_dumper(READABLE)</dt> 
<dd> <pre>        int     rl_macro_dumper(int readline)
    </pre> </dd> 
<dt>&quot;variable_bind(VARIABLE, VALUE)&quot;</dt> 
<dd> <pre>        int     rl_variable_bind(const str variable, const str value)
    </pre> </dd> 
<dt>variable_value(VARIABLE)</dt> 
<dd> <pre>        str     rl_variable_value(const str variable)           # GRL 5.1
    </pre> </dd> 
<dt>variable_dumper(READABLE)</dt> 
<dd> <pre>        int     rl_variable_dumper(int readline)
    </pre> </dd> 
<dt>set_paren_blink_timeout(uSEC)</dt> 
<dd> <pre>        int     rl_set_paren_blink_timeout(usec)                # GRL 4.2
    </pre> </dd> 
<dt>get_termcap(cap)</dt> 
<dd> <pre>        str     rl_get_termcap(cap)
    </pre> </dd> 
<dt>&quot;reparse_colors&quot;</dt> 
<dd> <pre>        void    rl_reparse_colors()                             # GRL 8.3
    </pre> </dd> 
<dt>&quot;clear_history&quot;</dt> 
<dd> <pre>        void    rl_clear_history()                              # GRL 6.3
    </pre> </dd> 
<dt>&quot;activate_mark&quot;</dt> 
<dd> <pre>        void    rl_activate_mark()                              # GRL 8.1
    </pre> </dd> 
<dt>&quot;deactivate_mark&quot;</dt> 
<dd> <pre>        void    rl_deactivate_mark()                            # GRL 8.1
    </pre> </dd> 
<dt>&quot;keep_mark_active&quot;</dt> 
<dd> <pre>        void    rl_keep_mark_active()                           # GRL 8.1
    </pre> </dd> 
<dt>&quot;mark_active_p&quot;</dt> 
<dd> <pre>        int     rl_mark_active_p()                              # GRL 8.1
    </pre> </dd>
</dl>
<p>Alternate Interface</p>
<dl> 
<dt>&quot;callback_handler_install(PROMPT, LHANDLER)&quot;</dt> 
<dd> <pre>        void    rl_callback_handler_install(str prompt, pfunc lhandler)
    </pre> </dd> 
<dt>&quot;callback_read_char&quot;</dt> 
<dd> <pre>        void    rl_callback_read_char()
    </pre> </dd> 
<dt>&quot;callback_sigcleanup&quot;</dt> 
<dd> <pre>        void    rl_callback_sigcleanup()                        # GRL 7.0
    </pre> </dd> 
<dt>&quot;callback_handler_remove&quot;</dt> 
<dd> <pre>        void    rl_callback_handler_remove()
    </pre> </dd>
</dl>
<p><i>Readline Signal Handling</i></p>
<dl> 
<dt>pending_signal()</dt> 
<dd> <pre>        int     rl_pending_signal()                             # GRL 7.0
    </pre> </dd> 
<dt>&quot;cleanup_after_signal&quot;</dt> 
<dd> <pre>        void    rl_cleanup_after_signal()                       # GRL 4.0
    </pre> </dd> 
<dt>&quot;free_line_state&quot;</dt> 
<dd> <pre>        void    rl_free_line_state()                            # GRL 4.0
    </pre> </dd> 
<dt>&quot;reset_after_signal&quot;</dt> 
<dd> <pre>        void    rl_reset_after_signal()                         # GRL 4.0
    </pre> </dd> 
<dt>&quot;check_signals&quot;</dt> 
<dd> <pre>        void    rl_check_signals()                              # GRL 8.0
    </pre> </dd> 
<dt>&quot;echo_signal_char&quot;</dt> 
<dd> <pre>        void    rl_echo_signal_char(int sig)                    # GRL 6.0
    </pre> </dd> 
<dt>&quot;resize_terminal&quot;</dt> 
<dd> <pre>        void    rl_resize_terminal()                            # GRL 4.0
    </pre> </dd> 
<dt>&quot;set_screen_size(ROWS, COLS)&quot;</dt> 
<dd> <pre>        void    rl_set_screen_size(int ROWS, int COLS)          # GRL 4.2
    </pre> </dd> 
<dt>get_screen_size()</dt> 
<dd> <pre>        (int rows, int cols)    rl_get_screen_size()            # GRL 4.2
    </pre> </dd> 
<dt>reset_screen_size()</dt> 
<dd> <pre>        void    rl_reset_screen_size()                          # GRL 5.1
    </pre> </dd> 
<dt>&quot;set_signals&quot;</dt> 
<dd> <pre>        int     rl_set_signals()                                # GRL 4.0
    </pre> </dd> 
<dt>&quot;clear_signals&quot;</dt> 
<dd> <pre>        int     rl_clear_signals()                              # GRL 4.0
    </pre> </dd>
</dl>
<p><i>Completion Functions</i></p>
<dl> 
<dt>complete_internal([WHAT_TO_DO])</dt> 
<dd> <pre>        int     rl_complete_internal(int what_to_do = TAB)
    </pre> </dd> 
<dt>completion_mode(FUNCTION)</dt> 
<dd> <pre>        int     rl_completion_mode(FunctionPtr|str function)    # GRL 4.3
    </pre> </dd> 
<dt>&quot;completion_matches(TEXT [,FUNC])&quot;</dt> 
<dd> <pre>        (@str)  rl_completion_matches(str text,
                                      pfunc func = filename_completion_function)
    </pre> </dd> 
<dt>&quot;filename_completion_function(TEXT, STATE)&quot;</dt> 
<dd> <pre>        str     rl_filename_completion_function(str text, int state)
    </pre> </dd> 
<dt>&quot;username_completion_function(TEXT, STATE)&quot;</dt> 
<dd> <pre>        str     rl_username_completion_function(str text, int state)
    </pre> </dd> 
<dt>&quot;list_completion_function(TEXT, STATE)&quot;</dt> 
<dd> <pre>        str     list_completion_function(str text, int state)   # TRG original
    </pre> </dd>
</dl>
<p><i>History Functions</i></p>
<p>Initializing History and State Management</p>
<dl> 
<dt>&quot;using_history&quot;</dt> 
<dd> <pre>        void    using_history()
    </pre> </dd> 
<dt>&quot;history_get_history_state&quot;</dt> 
<dd> <pre>        HISTORY_STATE   history_get_hitory_state()              # GRL 6.3
    </pre> </dd> 
<dt>&quot;history_set_history_state&quot;</dt> 
<dd> <pre>        void    history_set_hitory_state(HISTORY_STATE)         # GRL 6.3
    </pre> </dd>
</dl>
<p>History List Management</p>
<dl> 
<dt>add_history(STRING)</dt> 
<dd> <pre>        void    add_history(str string)
    </pre> </dd> 
<dt>add_history_time(STRING)</dt> 
<dd> <pre>        void    add_history_time(str string)                    # GRL 5.0
    </pre> </dd> 
<dt>remove_history(WHICH)</dt> 
<dd> <pre>        str     remove_history(int which)
    </pre> </dd> 
<dt>free_history(HISTENT)</dt> 
<dd> <pre>        Not implemented since Term::ReadLine::Gnu does not support the
        member 'data' of HIST_ENTRY structure. remove_history() frees
        the memory.
        histdata_t      free_history_entry(HIST_ENTRY *histent) # GRL 5.0
    </pre> </dd> 
<dt>&quot;replace_history_entry(WHICH, STRING)&quot;</dt> 
<dd> <pre>        str     replace_history_entry(int which, str string)
    </pre> </dd> 
<dt>&quot;clear_history&quot;</dt> 
<dd> <pre>        void    clear_history()
    </pre> </dd> 
<dt>StifleHistory(MAX)</dt> 
<dd> <pre>        int     stifle_history(int max|undef)
    </pre> <p>stifles the history list, remembering only the last &quot;MAX&quot; entries. If &quot;MAX&quot; is undef, remembers all entries. This is a replacement of unstifle_history().</p> </dd> 
<dt>&quot;unstifle_history&quot;</dt> 
<dd> <pre>        int     unstifle_history()
    </pre> <p>This is equivalent with stifle_history(undef).</p> </dd> 
<dt>&quot;history_is_stifled&quot;</dt> 
<dd> <pre>        int     history_is_stifled()
    </pre> </dd> 
<dt>&quot;SetHistory(LINE1 [, LINE2, ...])&quot;</dt> 
<dd>sets the history of input, from where it can be used if the actual &quot;readline&quot; is present.</dd>
</dl>
<p>Information About the History List</p>
<dl> 
<dt>&quot;history_list&quot;</dt> 
<dd> <pre>        Not implemented since not required for Perl.
        HIST_ENTRY **history_list()
    </pre> </dd> 
<dt>&quot;where_history&quot;</dt> 
<dd> <pre>        int     where_history()
    </pre> </dd> 
<dt>&quot;current_history&quot;</dt> 
<dd> <pre>        str     current_history()
    </pre> </dd> 
<dt>history_get(OFFSET)</dt> 
<dd> <pre>        str     history_get(offset)
    </pre> </dd> 
<dt>history_get_time(OFFSET)</dt> 
<dd> <pre>        time_t  history_get_time(offset)                        # GRL 5.0
    </pre> </dd> 
<dt>&quot;history_total_bytes&quot;</dt> 
<dd> <pre>        int     history_total_bytes()
    </pre> </dd> 
<dt>&quot;GetHistory&quot;</dt> 
<dd>returns the history of input as a list, if actual &quot;readline&quot; is present.</dd>
</dl>
<p>Moving Around the History List</p>
<dl> 
<dt>history_set_pos(POS)</dt> 
<dd> <pre>        int     history_set_pos(int pos)
    </pre> </dd> 
<dt>&quot;previous_history&quot;</dt> 
<dd> <pre>        str     previous_history()
    </pre> </dd> 
<dt>&quot;next_history&quot;</dt> 
<dd> <pre>        str     next_history()
    </pre> </dd>
</dl>
<p>Searching the History List</p>
<dl> 
<dt>&quot;history_search(STRING [,DIRECTION])&quot;</dt> 
<dd> <pre>        int     history_search(str string, int direction = -1)
    </pre> </dd> 
<dt>&quot;history_search_prefix(STRING [,DIRECTION])&quot;</dt> 
<dd> <pre>        int     history_search_prefix(str string, int direction = -1)
    </pre> </dd> 
<dt>&quot;history_search_pos(STRING [,DIRECTION [,POS]])&quot;</dt> 
<dd> <pre>        int     history_search_pos(str string,
                                   int direction = -1,
                                   int pos = where_history())
    </pre> </dd>
</dl>
<p>Managing the History File</p>
<dl> 
<dt>&quot;ReadHistory([FILENAME [,FROM [,TO]]])&quot;</dt> 
<dd> <pre>        int     read_history(str filename = '~/.history',
                             int from = 0, int to = -1)
        int     read_history_range(str filename = '~/.history',
                                   int from = 0, int to = -1)
    </pre> <p>adds the contents of &quot;FILENAME&quot; to the history list, a line at a time. If &quot;FILENAME&quot; is false, then read from <i>~/.history</i>. Start reading at line &quot;FROM&quot; and end at &quot;TO&quot;. If &quot;FROM&quot; is omitted or zero, start at the beginning. If &quot;TO&quot; is omitted or less than &quot;FROM&quot;, then read until the end of the file. Returns true if successful, or false if not. read_history() is an alias of read_history_range().</p> </dd> 
<dt>WriteHistory([FILENAME])</dt> 
<dd> <pre>        int     write_history(str filename = '~/.history')
    </pre> <p>writes the current history to &quot;FILENAME&quot;, overwriting &quot;FILENAME&quot; if necessary. If &quot;FILENAME&quot; is false, then write the history list to <i>~/.history</i>. Returns true if successful, or false if not.</p> </dd> 
<dt>&quot;append_history(NELEMENTS [,FILENAME])&quot;</dt> 
<dd> <pre>        int     append_history(int nelements, str filename = '~/.history')
    </pre> </dd> 
<dt>&quot;history_truncate_file([FILENAME [,NLINES]])&quot;</dt> 
<dd> <pre>        int     history_truncate_file(str filename = '~/.history',
                                      int nlines = 0)
    </pre> </dd>
</dl>
<p>History Expansion</p>
<dl> 
<dt>history_expand(STRING)</dt> 
<dd> <pre>        (int result, str expansion) history_expand(str string)
    </pre> <p>Note that this function returns &quot;expansion&quot; in the scalar context.</p> </dd> 
<dt>&quot;get_history_event(STRING, CINDEX [,QCHAR])&quot;</dt> 
<dd> <pre>        (str text, int cindex) = get_history_event(str  string,
                                                   int  cindex,
                                                   char qchar = '\0')
    </pre> </dd> 
<dt>history_tokenize(STRING)</dt> 
<dd> <pre>        (@str)  history_tokenize(str string)
    </pre> </dd> 
<dt>&quot;history_arg_extract(STRING, [FIRST [,LAST]])&quot;</dt> 
<dd> <pre>        str history_arg_extract(str string, int first = 0, int last = '$')
    </pre> </dd>
</dl> <h3>&quot;Term::ReadLine::Gnu&quot; Variables</h3>
<p>Following GNU Readline/History Library variables can be accessed by a Perl program. See GNU Readline Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/readline.html&gt; and GNU History Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/history.html&gt; for details of each variable. You can access them by using &quot;Attribs&quot; methods. Names of keys in this hash conform to standard conventions with the leading &quot;rl_&quot; stripped.</p>
<p>Examples:</p>

<pre>    $attribs = $term-&gt;Attribs;
    $v = $attribs-&gt;{library_version};   # rl_library_version
    $v = $attribs-&gt;{history_base};      # history_base
</pre>
<p><i>Readline Variables</i></p>

<pre>        str rl_line_buffer
        int rl_point
        int rl_end
        int rl_mark
        int rl_done
        int rl_eof_found (GRL 8.2)
        int rl_num_chars_to_read (GRL 4.1)
        int rl_pending_input
        int rl_dispatching
        int rl_erase_empty_line (GRL 4.0)
        str rl_prompt (read only)
        str rl_display_prompt
        int rl_already_prompted (GRL 4.1)
        str rl_library_version (read only)
        int rl_readline_version (read only)
        int rl_gnu_readline_p (GRL 4.1, read only)
        str rl_terminal_name
        str rl_readline_name
        filehandle rl_instream
        filehandle rl_outstream
        int rl_prefer_env_winsize (GRL 5.1)
        pfunc rl_last_func (GRL 4.2, read only)
        pfunc rl_startup_hook
        pfunc rl_pre_input_hook (GRL 4.0)
        pfunc rl_event_hook
        pfunc rl_getc_function
        pfunc rl_signal_event_hook (GRL 6.3)
        pfunc rl_timeout_event_hook (GRL 8.2)
        pfunc rl_input_available_hook (GRL 6.3)
        pfunc rl_redisplay_function
        pfunc rl_prep_term_function (GRL 2.1)
        pfunc rl_deprep_term_function (GRL 2.1)
        pfunc rl_macro_display_hook (GRL 8.3)
        Keymap rl_executing_keymap (read only)
        Keymap rl_binding_keymap (read only)
        str rl_executing_macro (GRL 4.2, read only)
        int rl_executing_key (GRL 6.3, read only)
        str rl_executing_keyseq (GRL 6.3, read only)
        int rl_key_sequence_length (read only)
        int rl_readline_state (GRL 4.2)
        int rl_explicit_arg (read only)
        int rl_numeric_arg (read only)
        int rl_editing_mode (read only)
</pre>
<p><i>Signal Handling Variables</i></p>

<pre>        int rl_catch_signals (GRL 4.0)
        int rl_catch_sigwinch (GRL 4.0)
        int rl_persistent_signal_handlers (GRL 7.0)
        int rl_change_environment (GRL 6.3)
</pre>
<p><i>Completion Variables</i></p>

<pre>        pfunc rl_completion_entry_function
        pfunc rl_attempted_completion_function
        pfunc rl_filename_quoting_function
        pfunc rl_filename_dequoting_function
        pfunc rl_char_is_quoted_p
        pfunc rl_ignore_some_completions_function
        pfunc rl_directory_completion_hook
        pfunc rl_directory_rewrite_hook (GRL 4.2)
        pfunc rl_filename_stat_hook (GRL 6.3)
        pfunc rl_filename_rewrite_hook (GRL 6.1)
        pfunc rl_completion_rewrite_hook (GRL 8.3)
        pfunc rl_completion_display_matches_hook (GRL 4.0)
        str rl_basic_word_break_characters
        str rl_basic_quote_characters
        str rl_completer_word_break_characters
        pfunc rl_completion_word_break_hook (GRL 5.0)
        str rl_completer_quote_characters
        str rl_filename_quote_characters
        str rl_special_prefixes
        int rl_completion_query_items
        int rl_completion_append_character
        int rl_completion_suppress_append (GRL 4.3)
        int rl_completion_suppress_quote (GRL 5.0)
        int rl_completion_found_quote (GRL 5.0, read only)
        int rl_completion_quote_character (GRL 5.0, read only)
        int rl_completion_mark_symlink_dirs (GRL 4.3)
        int rl_ignore_completion_duplicates
        int rl_filename_completion_desired
        int rl_filename_quoting_desired
        int rl_full_quoting_desired (GRL 8.3)
        int rl_attempted_completion_over
        int rl_sort_completion_matches (GRL 6.0)
        int rl_completion_type (read only)
        int rl_completion_invoking_key (GRL 6.0, read only)
        int rl_inhibit_completion
</pre>
<p><i>History Variables</i></p>

<pre>        int history_base
        int history_length
        int history_max_entries (called `max_input_history', read only)
        int history_write_timestamps (GRL 5.0)
        char history_expansion_char
        char history_subst_char
        char history_comment_char
        str history_word_delimiters (GRL 4.2)
        str history_search_delimiter_chars
        str history_no_expand_chars
        int history_quotes_inhibit_expansion
        int history_quoting_state
        pfunc history_inhibit_expansion_function
</pre>
<p><i>Function References</i></p>

<pre>        rl_getc
        rl_redisplay
        rl_callback_read_char
        rl_display_match_list
        rl_filename_completion_function
        rl_username_completion_function
        list_completion_function
        shadow_redisplay
        Tk_getc
</pre> <h3>Custom Completion</h3>
<p>In this section variables and functions for custom completion are described along with examples.</p>
<p>Most of descriptions in this section came from GNU Readline Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/readline.html&gt;.</p>
<dl> 
<dt>&quot;completion_entry_function&quot;</dt> 
<dd>This variable holds reference refers to a generator function for completion_matches(). <p>A generator function is called repeatedly from completion_matches(), returning a string each time. The arguments to the generator function are &quot;TEXT&quot; and &quot;STATE&quot;. &quot;TEXT&quot; is the partial word to be completed. &quot;STATE&quot; is zero the first time the function is called, allowing the generator to perform any necessary initialization, and a positive non-zero integer for each subsequent call. When the generator function returns &quot;undef&quot; this signals completion_matches() that there are no more possibilities left.</p> <p>If this variable set to undef, built-in &quot;filename_completion_function&quot; is used.</p> <p>A sample generator function, &quot;list_completion_function&quot;, is defined in Gnu.pm. You can use it as follows;</p>  <pre>    use Term::ReadLine;
    ...
    my $term = new Term::ReadLine 'sample';
    my $attribs = $term-&gt;Attribs;
    ...
    $attribs-&gt;{completion_entry_function} =
        $attribs-&gt;{list_completion_function};
    ...
    $attribs-&gt;{completion_word} =
        [qw(reference to a list of words which you want to use for completion)];
    $term-&gt;readline(&quot;custom completion&gt;&quot;);
    </pre> <p>See also &quot;completion_matches&quot;.</p> </dd> 
<dt>&quot;attempted_completion_function&quot;</dt> 
<dd>A reference to an alternative function to create matches. <p>The function is called with &quot;TEXT&quot;, &quot;LINE_BUFFER&quot;, &quot;START&quot;, and &quot;END&quot;. &quot;LINE_BUFFER&quot; is a current input buffer string. &quot;START&quot; and &quot;END&quot; are indices in &quot;LINE_BUFFER&quot; saying what the boundaries of &quot;TEXT&quot; are.</p> <p>If this function exists and returns null list or &quot;undef&quot;, or if this variable is set to &quot;undef&quot;, then an internal function rl_complete() will call the value of &quot;completion_entry_function&quot; to generate matches, otherwise the array of strings returned will be used.</p> <p>The default value of this variable is &quot;undef&quot;. You can use it as follows;</p>  <pre>    use Term::ReadLine;
    ...
    my $term = new Term::ReadLine 'sample';
    my $attribs = $term-&gt;Attribs;
    ...
    sub sample_completion {
        my ($text, $line, $start, $end) = @_;
        # If first word then username completion, else filename completion
        if (substr($line, 0, $start) =~ /^\s*$/) {
            return $term-&gt;completion_matches($text,
                                             $attribs-&gt;{'username_completion_function'});
        } else {
            return ();
        }
    }
    ...
    $attribs-&gt;{attempted_completion_function} = \&amp;sample_completion;
    </pre> </dd> 
<dt>&quot;completion_matches(TEXT, ENTRY_FUNC)&quot;</dt> 
<dd>Returns an array of strings which is a list of completions for &quot;TEXT&quot;. If there are no completions, returns &quot;undef&quot;. The first entry in the returned array is the substitution for &quot;TEXT&quot;. The remaining entries are the possible completions. <p>&quot;ENTRY_FUNC&quot; is a generator function which has two arguments, and returns a string. The first argument is &quot;TEXT&quot;. The second is a state argument; it is zero on the first call, and non-zero on subsequent calls. &quot;ENTRY_FUNC&quot; returns &quot;undef&quot; to the caller when there are no more matches.</p> <p>If the value of &quot;ENTRY_FUNC&quot; is undef, built-in &quot;filename_completion_function&quot; is used.</p> <p>&quot;completion_matches&quot; is a Perl wrapper function of an internal function completion_matches(). See also &quot;completion_entry_function&quot;.</p> </dd> 
<dt>&quot;completion_function&quot;</dt> 
<dd>A variable whose content is a reference to a function which returns a list of candidates to complete. <p>This variable is compatible with Term::ReadLine::Perl &lt;http://search.cpan.org/dist/Term-ReadLine-Perl/&gt; and very easy to use.</p>  <pre>    use Term::ReadLine;
    ...
    my $term = new Term::ReadLine 'sample';
    my $attribs = $term-&gt;Attribs;
    ...
    $attribs-&gt;{completion_function} = sub {
        my ($text, $line, $start) = @_;
        return qw(a list of candidates to complete);
    };
    </pre> </dd> 
<dt>&quot;list_completion_function(TEXT, STATE)&quot;</dt> 
<dd>A sample generator function defined by &quot;Term::ReadLine::Gnu&quot;. Example code at &quot;completion_entry_function&quot; shows how to use this function.</dd>
</dl> <h3>&quot;Term::ReadLine::Gnu&quot; Specific Features</h3>
<p><i>&quot;Term::ReadLine::Gnu&quot;</i><i> Specific Functions</i></p>
<dl> 
<dt>&quot;CallbackHandlerInstall(PROMPT, LHANDLER)&quot;</dt> 
<dd>This method provides the function rl_callback_handler_install() with the following additional feature compatible with &quot;readline&quot; method; ornament feature, Term::ReadLine::Perl &lt;http://search.cpan.org/dist/Term-ReadLine-Perl/&gt; compatible completion function, history expansion, and addition to history buffer.</dd> 
<dt>&quot;call_function(FUNCTION, [COUNT [,KEY]])&quot;</dt> 
<dd> <pre>        int     rl_call_function(FunctionPtr|str function, count = 1, key = -1)
    </pre> </dd> 
<dt>&quot;get_all_function_names&quot;</dt> 
<dd>Returns a list of all function names.</dd> 
<dt>&quot;shadow_redisplay&quot;</dt> 
<dd>A redisplay function for password input. You can use it as follows;  <pre>        $attribs-&gt;{redisplay_function} = $attribs-&gt;{shadow_redisplay};
        $line = $term-&gt;readline(&quot;password&gt; &quot;);
    </pre> </dd> 
<dt>&quot;filename_list&quot;</dt> 
<dd>Returns candidates of filenames to complete. This function can be used with &quot;completion_function&quot; and is implemented for the compatibility with Term::ReadLine::Perl &lt;http://search.cpan.org/dist/Term-ReadLine-Perl/&gt;.</dd> 
<dt>&quot;list_completion_function&quot;</dt> 
<dd>See the description of section &quot;Custom Completion&quot;.</dd>
</dl>
<p><i>&quot;Term::ReadLine::Gnu&quot;</i><i> Specific Variables</i></p>
<dl> 
<dt>&quot;do_expand&quot;</dt> 
<dd>When true, the history expansion is enabled. By default false.</dd> 
<dt>&quot;completion_function&quot;</dt> 
<dd>See the description of section &quot;Custom Completion&quot;.</dd> 
<dt>&quot;completion_word&quot;</dt> 
<dd>A reference to a list of candidates to complete for &quot;list_completion_function&quot;.</dd>
</dl>
<p><i>&quot;Term::ReadLine::Gnu&quot;</i><i> Specific Commands</i></p>
<dl> 
<dt>&quot;history-expand-line&quot;</dt> 
<dd>The equivalent of the Bash &quot;history-expand-line&quot; editing command.</dd> 
<dt>&quot;operate-and-get-next&quot;</dt> 
<dd>The equivalent of the Korn shell &quot;operate-and-get-next-history-line&quot; editing command and the Bash &quot;operate-and-get-next&quot;. <p>This command is bound to &quot;\C-o&quot; by default for the compatibility with the Bash and Term::ReadLine::Perl &lt;http://search.cpan.org/dist/Term-ReadLine-Perl/&gt;.</p> </dd> 
<dt>&quot;display-readline-version&quot;</dt> 
<dd>Shows the version of &quot;Term::ReadLine::Gnu&quot; and the one of the GNU Readline Library.</dd> 
<dt>&quot;change-ornaments&quot;</dt> 
<dd>Change ornaments interactively.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.inputrc</i></dt> 
<dd>Readline init file. Using this file it is possible that you would like to use a different set of key bindings. When a program which uses the GNU Readline library starts up, the init file is read, and the key bindings are set. <p>The conditional init constructs is supported. The program name which is specified by the first argument of &quot;new&quot; method is used as the application construct.</p> <p>For example, when your program calls &quot;new&quot; method as follows;</p>  <pre>        ...
        $term = new Term::ReadLine 'PerlSh';
        ...
    </pre> <p>your <i>~/.inputrc</i> can define key bindings only for the program as follows;</p>  <pre>        ...
        $if PerlSh
        Meta-Rubout: backward-kill-word
        &quot;\C-x\C-r&quot;: re-read-init-file
        &quot;\e[11~&quot;: &quot;Function Key 1&quot;
        $endif
        ...
    </pre> <p>For further details, see the section &quot;Readline Init File&quot; in the GNU Readline Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/readline.html&gt;</p> </dd>
</dl> <h2>EXPORTS</h2>
<p>No symbols are exported by default. The following tags are defined and their symbols can be exported.</p>
<dl> 
<dt>readerr</dt> 
<dd>READERR</dd> 
<dt>prompt</dt> 
<dd>RL_PROMPT_START_IGNORE RL_PROMPT_END_IGNORE</dd> 
<dt>match_type</dt> 
<dd>NO_MATCH SINGLE_MATCH MULT_MATCH</dd> 
<dt>keymap_type</dt> 
<dd>ISFUNC ISKMAP ISMACR</dd> 
<dt>undo_code</dt> 
<dd>UNDO_DELETE UNDO_INSERT UNDO_BEGIN UNDO_END</dd> 
<dt>rl_state</dt> 
<dd>RL_STATE_NONE RL_STATE_INITIALIZING RL_STATE_INITIALIZED RL_STATE_TERMPREPPED RL_STATE_READCMD RL_STATE_METANEXT RL_STATE_DISPATCHING RL_STATE_MOREINPUT RL_STATE_ISEARCH RL_STATE_NSEARCH RL_STATE_SEARCH RL_STATE_NUMERICARG RL_STATE_MACROINPUT RL_STATE_MACRODEF RL_STATE_OVERWRITE RL_STATE_COMPLETING RL_STATE_SIGHANDLER RL_STATE_UNDOING RL_STATE_INPUTPENDING RL_STATE_TTYCSAVED RL_STATE_CALLBACK RL_STATE_VIMOTION RL_STATE_MULTIKEY RL_STATE_VICMDONCE RL_STATE_CHARSEARCH RL_STATE_REDISPLAYING RL_STATE_DONE RL_STATE_TIMEOUT RL_STATE_EOF</dd>
</dl>
<p>They can be exported as follows;</p>

<pre>        use Term::ReadLine;
        BEGIN {
            import Term::ReadLine::Gnu qw(:keymap_type RL_STATE_INITIALIZED);
        }
</pre> <h2>ENVIRONMENT</h2>
<p>The environment variable &quot;PERL_RL&quot; governs which ReadLine clone is loaded. See the ENVIRONMENT section on Term::ReadLine &lt;http://search.cpan.org/dist/Term-ReadLine/&gt; for further details.</p>
<p>If the environment variable &quot;TERM&quot; is set to &quot;emacs&quot; or the environment variable &quot;INSIDE_EMACS&quot; or &quot;EMACS&quot; is defined, &quot;Term::ReadLine::Stub&quot; is used instead of &lt;Term::ReadLine:Gnu&gt;.</p> <h2>SEE ALSO</h2>
<ul> <li>Term::ReadLine::Gnu Project Home Page &lt;https://github.com/hirooih/perl-trg&gt;</li> <li>GNU Readline Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/readline.html&gt;</li> <li>GNU History Library Manual &lt;https://tiswww.cwru.edu/php/chet/readline/history.html&gt;</li> <li>Sample and test programs (<i>eg/*</i> and <i>t/*</i>) in the &quot;Term::ReadLine::Gnu&quot; distribution &lt;http://search.cpan.org/dist/Term-ReadLine-Gnu/&gt;</li> <li>Term::ReadLine &lt;http://search.cpan.org/dist/Term-ReadLine/&gt;</li> <li>Works which use Term::ReadLine::Gnu</li>
</ul> <dl> 
<dt>Distributions which depend on Term::ReadLine::Gnu on CPAN &lt;http://www.cpan.org/&gt;</dt> 
<dd>&lt;https://metacpan.org/requires/distribution/Term-ReadLine-Gnu&gt;</dd> 
<dt>Perl Debugger &lt;http://perldoc.perl.org/perldebug.html&gt;</dt> 
<dd> <pre>        perl -d
    </pre> </dd> 
<dt>Perl Shell (psh) &lt;http://gnp.github.io/psh/&gt;</dt> 
<dd>The Perl Shell is a shell that combines the interactive nature of a Unix shell with the power of Perl. <p>A programmable completion feature compatible with bash is implemented.</p> </dd> 
<dt>SPP (Synopsys Plus Perl) &lt;http://vlsiweb.stanford.edu/~jsolomon/SPP/&gt;</dt> 
<dd>SPP (Synopsys Plus Perl) is a Perl module that wraps around Synopsys' shell programs. SPP is inspired by the original dc_perl written by Steve Golson, but it's an entirely new implementation. Why is it called SPP and not dc_perl? Well, SPP was written to wrap around any of Synopsys' shells.</dd> 
<dt>PFM (Personal File Manager for Unix/Linux) &lt;http://p-f-m.sourceforge.net/&gt;</dt> 
<dd>Pfm is a terminal-based file manager written in Perl, based on PFM.COM for MS-DOS (originally by Paul Culley and Henk de Heer).</dd> 
<dt>The soundgrab &lt;https://sourceforge.net/projects/soundgrab/&gt;</dt> 
<dd>soundgrab is designed to help you slice up a big long raw audio file (by default 44.1 kHz 2 channel signed sixteen bit little endian) and save your favorite sections to other files. It does this by providing you with a cassette player like command line interface.</dd> 
<dt>PDL (The Perl Data Language) &lt;http://pdl.perl.org/&gt;</dt> 
<dd>PDL (``Perl Data Language'') gives standard Perl the ability to compactly store and speedily manipulate the large N-dimensional data arrays which are the bread and butter of scientific computing.</dd> 
<dt>PIQT (Perl Interactive DBI Query Tool) &lt;http://piqt.sourceforge.net/&gt;</dt> 
<dd>PIQT is an interactive query tool using the Perl DBI database interface. It supports ReadLine, provides a built in scripting language with a Lisp like syntax, an online help system, and uses wrappers to interface to the DBD modules.</dd> 
<dt>vshnu (the New Visual Shell) &lt;http://www.cs.indiana.edu/~kinzler/vshnu/&gt;</dt> 
<dd>A visual shell and CLI shell supplement.</dd>
</dl> <p>If you know any other works you recommend, please let me know.</p> <h2>AUTHOR</h2>
<p>Hiroo Hayashi &quot;&lt;hiroo.hayashi@computer.org&gt;&quot;</p>
<p>&lt;http://search.cpan.org/~hayashi/&gt;</p> <h2>TODO</h2>
<p>GTK+ support in addition to Tk.</p> <h2>BUGS</h2>
<ul> <li>Submit a bug report to the bug tracker on GitHub &lt;https://github.com/hirooih/perl-trg/issues&gt;.</li> <li>add_defun() can define up to 16 functions including predefined functions. See #23 &lt;https://github.com/hirooih/perl-trg/issues/23&gt; for details.</li> <li>Some functions and variables do not have test code yet. Your contribution is welcome. See <i>t/readline.t</i> for details.</li> <li>If the pager command (| or ||) in Perl debugger causes segmentation fault, you need to fix <i>perl5db.pl</i>. See &lt;https://rt.perl.org/Public/Bug/Display.html?id=121456&gt; for details.</li>
</ul> <h2>LICENSE</h2>
<p>Copyright (c) 1996-2024 Hiroo Hayashi. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
