---
title: "el_history_winit(3)"
name: "el_history_winit"
section: "3"
letter: "e"
url: "/docs/linux/man/3-el_history_winit/"
description: "editline, el_init, el_init_fd, el_end, el_reset, el_gets, el_wgets, el_getc, el_wgetc, el_push, el_wpush, el_parse, el_wparse, el_set, el_wset, el_get, el_wget, el_source, el_resize, el_cursor, el_line, el_wline, el_insertstr, el_winsertstr, el_deletestr, el_wdeletestr, history_init, history_winit, history_end, history_wend, history, history_w, tok_init, tok_winit, tok_end, tok_wend, tok_reset, tok_wreset, tok_line, tok_wline, tok_str, tok_wstr – line editor, history and tokenization functions"
---

<p><code>editline</code>, <code>el_init</code>, <code>el_init_fd</code>, <code>el_end</code>, <code>el_reset</code>, <code>el_gets</code>, <code>el_wgets</code>, <code>el_getc</code>, <code>el_wgetc</code>, <code>el_push</code>, <code>el_wpush</code>, <code>el_parse</code>, <code>el_wparse</code>, <code>el_set</code>, <code>el_wset</code>, <code>el_get</code>, <code>el_wget</code>, <code>el_source</code>, <code>el_resize</code>, <code>el_cursor</code>, <code>el_line</code>, <code>el_wline</code>, <code>el_insertstr</code>, <code>el_winsertstr</code>, <code>el_deletestr</code>, <code>el_wdeletestr</code>, <code>history_init</code>, <code>history_winit</code>, <code>history_end</code>, <code>history_wend</code>, <code>history</code>, <code>history_w</code>, <code>tok_init</code>, <code>tok_winit</code>, <code>tok_end</code>, <code>tok_wend</code>, <code>tok_reset</code>, <code>tok_wreset</code>, <code>tok_line</code>, <code>tok_wline</code>, <code>tok_str</code>, <code>tok_wstr</code> – line editor, history and tokenization functions</p> <h2>LIBRARY</h2>
<p>Command Line Editor Library (libedit, -ledit)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;histedit.h&gt;
EditLine *
el_init(const char *prog, FILE *fin, FILE *fout, FILE *ferr);
EditLine *
el_init_fd(const char *prog, FILE *fin, FILE *fout, FILE *ferr, int fdin, int fdout, int fderr);
void
el_end(EditLine *e);
void
el_reset(EditLine *e);
const char *
el_gets(EditLine *e, int *count);
const wchar_t *
el_wgets(EditLine *e, int *count);
int
el_getc(EditLine *e, char *ch);
int
el_wgetc(EditLine *e, wchar_t *wc);
void
el_push(EditLine *e, const char *mbs);
void
el_wpush(EditLine *e, const wchar_t *wcs);
int
el_parse(EditLine *e, int argc, const char *argv[]);
int
el_wparse(EditLine *e, int argc, const wchar_t *argv[]);
int
el_set(EditLine *e, int op, ...);
int
el_wset(EditLine *e, int op, ...);
int
el_get(EditLine *e, int op, ...);
int
el_wget(EditLine *e, int op, ...);
int
el_source(EditLine *e, const char *file);
void
el_resize(EditLine *e);
int
el_cursor(EditLine *e, int count);
const LineInfo *
el_line(EditLine *e);
const LineInfoW *
el_wline(EditLine *e);
int
el_insertstr(EditLine *e, const char *str);
int
el_winsertstr(EditLine *e, const wchar_t *str);
void
el_deletestr(EditLine *e, int count);
void
el_wdeletestr(EditLine *e, int count);
History *
history_init(void);
HistoryW *
history_winit(void);
void
history_end(History *h);
void
history_wend(HistoryW *h);
int
history(History *h, HistEvent *ev, int op, ...);
int
history_w(HistoryW *h, HistEventW *ev, int op, ...);
Tokenizer *
tok_init(const char *IFS);
TokenizerW *
tok_winit(const wchar_t *IFS);
void
tok_end(Tokenizer *t);
void
tok_wend(TokenizerW *t);
void
tok_reset(Tokenizer *t);
void
tok_wreset(TokenizerW *t);
int
tok_line(Tokenizer *t, const LineInfo *li, int *argc, const char **argv[], int *cursorc, int *cursoro);
int
tok_wline(TokenizerW *t, const LineInfoW *li, int *argc, const wchar_t **argv[], int *cursorc, int *cursoro);
int
tok_str(Tokenizer *t, const char *str, int *argc, const char **argv[]);
int
tok_wstr(TokenizerW *t, const wchar_t *str, int *argc, const wchar_t **argv[]);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>editline</code> library provides generic line editing, history and tokenization functions, similar to those found in <a href="/docs/linux/man/1-sh/">sh</a>(1).</p>
<p>These functions are available in the <code>libedit</code> library (which needs the <code>libtermcap</code> library). Programs should be linked with <code>-ledit</code> <code>-ltermcap</code>.</p>
<p>The <code>editline</code> library respects the <code>LC_CTYPE</code> locale set by the application program and never uses <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3) to change the locale.</p> <h2>LINE EDITING FUNCTIONS</h2>
<p>The line editing functions use a common data structure, <var>EditLine</var>, which is created by <code>el_init</code>() or <code>el_init_fd</code>() and freed by <code>el_end</code>().</p>
<p>The wide-character functions behave the same way as their narrow counterparts.</p>
<p>The following functions are available:</p>
<dl> 
<dt><code>el_init</code>()</dt> 
<dd>Initialize the line editor, and return a data structure to be used by all other line editing functions, or <code>NULL</code> on failure. <var>prog</var> is the name of the invoking program, used when reading the <a href="/docs/linux/man/5-editrc/">editrc</a>(5) file to determine which settings to use. <var>fin</var>, <var>fout</var> and <var>ferr</var> are the input, output, and error streams (respectively) to use. In this documentation, references to “the tty” are actually to this input/output stream combination.</dd> 
<dt><code>el_init_fd</code>()</dt> 
<dd>Like <code>el_init</code>() but allows specifying file descriptors for the <a href="/docs/linux/man/3-stdio/">stdio</a>(3) corresponding streams, in case those were created with <a href="/docs/linux/man/3-funopen/">funopen</a>(3).</dd> 
<dt><code>el_end</code>()</dt> 
<dd>Clean up and finish with <var>e</var>, assumed to have been created with <code>el_init</code>() or <code>el_init_fd</code>().</dd> 
<dt><code>el_reset</code>()</dt> 
<dd>Reset the tty and the parser. This should be called after an error which may have upset the tty's state.</dd> 
<dt><code>el_gets</code>()</dt> 
<dd>Read a line from the tty. <var>count</var> is modified to contain the number of characters read. Returns the line read if successful, or <code>NULL</code> if no characters were read or if an error occurred. If an error occurred, <var>count</var> is set to -1 and <code>errno</code> contains the error code that caused it. The return value may not remain valid across calls to <code>el_gets</code>() and must be copied if the data is to be retained.</dd> 
<dt><code>el_wgetc</code>()</dt> 
<dd>Read a wide character from the tty, respecting the current locale, or from the input queue described in <a href="/docs/linux/man/7-editline/">editline</a>(7) if that is not empty, and store it in <var>wc</var>. If an invalid or incomplete character is found, it is discarded, <var>errno</var> is set to <code>EILSEQ</code>, and the next character is read and stored in <var>wc</var>. Returns 1 if a valid character was read, 0 on end of file, or -1 on <a href="/docs/linux/man/2-read/">read</a>(2) failure. In the latter case, <var>errno</var> is set to indicate the error.</dd> 
<dt><code>el_getc</code>()</dt> 
<dd>Read a wide character as described for <code>el_wgetc</code>() and return 0 on end of file or -1 on failure. If the wide character can be represented as a single-byte character, convert it with <a href="/docs/linux/man/3-wctob/">wctob</a>(3), store the result in <var>ch</var>, and return 1; otherwise, set <var>errno</var> to <code>ERANGE</code> and return -1. In the C or POSIX locale, this simply reads a byte, but for any other locale, including UTF-8, this is rarely useful.</dd> 
<dt><code>el_wpush</code>()</dt> 
<dd>Push the wide character string <var>wcs</var> back onto the input queue described in <a href="/docs/linux/man/7-editline/">editline</a>(7). If the queue overflows, for example due to a recursive macro, or if an error occurs, for example because <var>wcs</var> is <code>NULL</code> or memory allocation fails, the function beeps at the user, but does not report the problem to the caller.</dd> 
<dt><code>el_push</code>()</dt> 
<dd>Use the current locale to convert the multibyte string <var>mbs</var> to a wide character string, and pass the result to <code>el_wpush</code>().</dd> 
<dt><code>el_parse</code>()</dt> 
<dd>Parses the <var>argv</var> array (which is <var>argc</var> elements in size) to execute builtin <code>editline</code> commands. If the command is prefixed with “prog”: then <code>el_parse</code>() will only execute the command if “prog” matches the <var>prog</var> argument supplied to <code>el_init</code>(). The return value is -1 if the command is unknown, 0 if there was no error or “prog” didn't match, or 1 if the command returned an error. Refer to <a href="/docs/linux/man/5-editrc/">editrc</a>(5) for more information.</dd> 
<dt><code>el_set</code>()</dt> 
<dd>Set <code>editline</code> parameters. <var>op</var> determines which parameter to set, and each operation has its own parameter list. Returns 0 on success, -1 on failure. <p>The following values for <var>op</var> are supported, along with the required argument list:</p> <dl> 
<dt><code>EL_PROMPT</code>, <var>char *(*f)(EditLine *)</var></dt> 
<dd>Define prompt printing function as <var>f</var>, which is to return a string that contains the prompt.</dd> 
<dt><code>EL_PROMPT_ESC</code>, <var>char *(*f)(EditLine *)</var>, <var>char c</var></dt> 
<dd>Same as <code>EL_PROMPT</code>, but the <var>c</var> argument indicates the start/stop literal prompt character. <p>If a start/stop literal character is found in the prompt, the character itself is not printed, but characters after it are printed directly to the terminal without affecting the state of the current line. A subsequent second start/stop literal character ends this behavior. This is typically used to embed literal escape sequences that change the color/style of the terminal in the prompt. Note that the literal escape character cannot be the last character in the prompt, as the escape sequence is attached to the next character in the prompt. <code>0</code> unsets it.</p> </dd> 
<dt><code>EL_REFRESH</code></dt> 
<dd>Re-display the current line on the next terminal line.</dd> 
<dt><code>EL_RPROMPT</code>, <var>char *(*f)(EditLine *)</var></dt> 
<dd>Define right side prompt printing function as <var>f</var>, which is to return a string that contains the prompt.</dd> 
<dt><code>EL_RPROMPT_ESC</code>, <var>char *(*f)(EditLine *)</var>, <var>char c</var></dt> 
<dd>Define the right prompt printing function but with a literal escape character.</dd> 
<dt><code>EL_TERMINAL</code>, <var>const char *type</var></dt> 
<dd>Define terminal type of the tty to be <var>type</var>, or to <code>TERM</code> if <var>type</var> is <code>NULL</code>.</dd> 
<dt><code>EL_EDITOR</code>, <var>const char *mode</var></dt> 
<dd>Set editing mode to <var>mode</var>, which must be one of “emacs” or “vi”.</dd> 
<dt><code>EL_SIGNAL</code>, <var>int flag</var></dt> 
<dd>If <var>flag</var> is non-zero, <code>editline</code> will install its own signal handler for the following signals when reading command input: <code>SIGCONT</code>, <code>SIGHUP</code>, <code>SIGINT</code>, <code>SIGQUIT</code>, <code>SIGSTOP</code>, <code>SIGTERM</code>, <code>SIGTSTP</code>, and <code>SIGWINCH</code>. Otherwise, the current signal handlers will be used.</dd> 
<dt><code>EL_BIND</code>, <var>const char *</var>, <var>...</var>, <code>NULL</code></dt> 
<dd>Perform the <code>bind</code> builtin command. Refer to <a href="/docs/linux/man/5-editrc/">editrc</a>(5) for more information.</dd> 
<dt><code>EL_ECHOTC</code>, <var>const char *</var>, <var>...</var>, <code>NULL</code></dt> 
<dd>Perform the <code>echotc</code> builtin command. Refer to <a href="/docs/linux/man/5-editrc/">editrc</a>(5) for more information.</dd> 
<dt><code>EL_SETTC</code>, <var>const char *</var>, <var>...</var>, <code>NULL</code></dt> 
<dd>Perform the <code>settc</code> builtin command. Refer to <a href="/docs/linux/man/5-editrc/">editrc</a>(5) for more information.</dd> 
<dt><code>EL_SETTY</code>, <var>const char *</var>, <var>...</var>, <code>NULL</code></dt> 
<dd>Perform the <code>setty</code> builtin command. Refer to <a href="/docs/linux/man/5-editrc/">editrc</a>(5) for more information.</dd> 
<dt><code>EL_TELLTC</code>, <var>const char *</var>, <var>...</var>, <code>NULL</code></dt> 
<dd>Perform the <code>telltc</code> builtin command. Refer to <a href="/docs/linux/man/5-editrc/">editrc</a>(5) for more information.</dd> 
<dt><code>EL_ADDFN</code>, <var>const char *name</var>, <var>const char *help</var>, <var>unsigned char (*func)(EditLine *e, int ch)</var></dt> 
<dd>Add a user defined function, <code>func</code>(), referred to as <var>name</var> which is invoked when a key which is bound to <var>name</var> is entered. <var>help</var> is a description of <var>name</var>. At invocation time, <var>ch</var> is the key which caused the invocation. The return value of <code>func</code>() should be one of: <dl> 
<dt><code>CC_NORM</code></dt> 
<dd>Add a normal character.</dd> 
<dt><code>CC_NEWLINE</code></dt> 
<dd>End of line was entered.</dd> 
<dt><code>CC_EOF</code></dt> 
<dd>EOF was entered.</dd> 
<dt><code>CC_ARGHACK</code></dt> 
<dd>Expecting further command input as arguments, do nothing visually.</dd> 
<dt><code>CC_REFRESH</code></dt> 
<dd>Refresh display.</dd> 
<dt><code>CC_REFRESH_BEEP</code></dt> 
<dd>Refresh display, and beep.</dd> 
<dt><code>CC_CURSOR</code></dt> 
<dd>Cursor moved, so update and perform <code>CC_REFRESH</code>.</dd> 
<dt><code>CC_REDISPLAY</code></dt> 
<dd>Redisplay entire input line. This is useful if a key binding outputs extra information.</dd> 
<dt><code>CC_ERROR</code></dt> 
<dd>An error occurred. Beep, and flush tty.</dd> 
<dt><code>CC_FATAL</code></dt> 
<dd>Fatal error, reset tty to known state.</dd> </dl> </dd> 
<dt><code>EL_HIST</code>, <var>History *(*func)(History *, int op, ...)</var>, <var>const char *ptr</var></dt> 
<dd>Defines which history function to use, which is usually <code>history</code>(). <var>ptr</var> should be the value returned by <code>history_init</code>().</dd> 
<dt><code>EL_EDITMODE</code>, <var>int flag</var></dt> 
<dd>If <var>flag</var> is non-zero, editing is enabled (the default). Note that this is only an indication, and does not affect the operation of <code>editline</code>. At this time, it is the caller's responsibility to check this (using <code>el_get</code>()) to determine if editing should be enabled or not.</dd> 
<dt><code>EL_UNBUFFERED</code>, <var>int flag</var></dt> 
<dd>If <var>flag</var> is zero, unbuffered mode is disabled (the default). In unbuffered mode, <code>el_gets</code>() will return immediately after processing a single character.</dd> 
<dt><code>EL_SAFEREAD</code>, <var>int flag</var></dt> 
<dd>If the <var>flag</var> argument is non-zero, then <code>editline</code> attempts to recover from read errors, ignoring the first interrupted error, and trying to reset the input file descriptor to reset non-blocking I/O. This is disabled by default, and desirable only when <code>editline</code> is used in shell-like applications.</dd> 
<dt><code>EL_GETCFN</code>, <var>el_rfunc_t f</var></dt> 
<dd>Whenever reading a character, use the function <p><var>int</var> <code>f</code>(<var>EditLine *e</var>, <var>wchar_t *wc</var>);</p> which stores the character in <var>wc</var> and returns 1 on success, 0 on end of file, or -1 on I/O or encoding errors. Functions internally using it include <code>el_wgets</code>(), <code>el_wgetc</code>(), <code>el_gets</code>(), and <code>el_getc</code>(). Initially, a builtin function is installed, and replacing it is discouraged because writing such a function is very error prone. The builtin function can be restored at any time by passing the special value <code>EL_BUILTIN_GETCFN</code> instead of a function pointer.</dd> 
<dt><code>EL_CLIENTDATA</code>, <var>void *data</var></dt> 
<dd>Register <var>data</var> to be associated with this EditLine structure. It can be retrieved with the corresponding <code>el_get</code>() call.</dd> 
<dt><code>EL_SETFP</code>, <var>int fd</var>, <var>FILE *fp</var></dt> 
<dd>Set the current <code>editline</code> file pointer for “input” <var>fd</var> = <code>0</code>, “output” <var>fd</var> = <code>1</code>, or “error” <var>fd</var> = <code>2</code> from <var>fp</var>.</dd> 
<dt><code>EL_GETENV</code>, <var>char * (*funcp)(const char *)</var></dt> 
<dd>Cause the function <code>editline</code> uses to obtain the value of an environment variable to be the one provided as the parameter <var>funcp</var>, a pointer to a function taking a <var>const char *</var> as its parameter, and returning <var>char *</var>. The default is <a href="/docs/linux/man/3-getenv/">getenv</a>(3).</dd> </dl> </dd> 
<dt><code>el_get</code>()</dt> 
<dd>Get <code>editline</code> parameters. <var>op</var> determines which parameter to retrieve into <var>result</var>. Returns 0 if successful, -1 otherwise. <p>The following values for <var>op</var> are supported, along with actual type of <var>result</var>:</p> <dl> 
<dt><code>EL_PROMPT</code>, <var>char *(*f)(EditLine *)</var>, <var>char *c</var></dt> 
<dd>Set <var>f</var> to a pointer to the function that displays the prompt. If <var>c</var> is not <code>NULL</code>, set it to the start/stop literal prompt character.</dd> 
<dt><code>EL_RPROMPT</code>, <var>char *(*f)(EditLine *)</var>, <var>char *c</var></dt> 
<dd>Set <var>f</var> to a pointer to the function that displays the prompt. If <var>c</var> is not <code>NULL</code>, set it to the start/stop literal prompt character.</dd> 
<dt><code>EL_EDITOR</code>, <var>const char **n</var></dt> 
<dd>Set the name of the editor in <var>n</var>, which will be one of “emacs” or “vi”.</dd> 
<dt><code>EL_GETTC</code>, <var>const char *name</var>, <var>void *value</var></dt> 
<dd>If <var>name</var> is a valid <a href="/docs/linux/man/5-termcap/">termcap</a>(5) capability set <var>value</var> to the current value of that capability.</dd> 
<dt><code>EL_SIGNAL</code>, <var>int *s</var></dt> 
<dd>Set <var>s</var> to non-zero if <code>editline</code> has installed private signal handlers (see <code>el_get</code>() above).</dd> 
<dt><code>EL_EDITMODE</code>, <var>int *c</var></dt> 
<dd>Set <var>c</var> to non-zero if editing is enabled.</dd> 
<dt><code>EL_GETCFN</code>, <var>el_rfunc_t *f</var></dt> 
<dd>Set <var>f</var> to a pointer to the function that reads characters, or to <code>EL_BUILTIN_GETCFN</code> if the builtin function is in use.</dd> 
<dt><code>EL_CLIENTDATA</code>, <var>void **data</var></dt> 
<dd>Set <var>data</var> to the previously registered client data set by an <code>el_set</code>() call.</dd> 
<dt><code>EL_UNBUFFERED</code>, <var>int *c</var></dt> 
<dd>Set <var>c</var> to non-zero if unbuffered mode is enabled.</dd> 
<dt><code>EL_SAFEREAD</code>, <var>int *c</var></dt> 
<dd>Set <var>c</var> to non-zero if safe read is set.</dd> 
<dt><code>EL_GETFP</code>, <var>int fd</var>, <var>FILE **fp</var></dt> 
<dd>Set <var>fp</var> to the current <code>editline</code> file pointer for “input” <var>fd</var> = <code>0</code>, “output” <var>fd</var> = <code>1</code>, or “error” <var>fd</var> = <code>2</code>.</dd> 
<dt><code>EL_WORDCHARS</code>, <var>Char *wordchars</var></dt> 
<dd>Define the list of characters that and be part of a word, in addition to alphanumeric characters. This list is “*?_-.[]~=” for <code>emacs</code> mode and “_” for <code>vi</code> mode. Resetting the editor binding to either <code>emacs or</code> <code>vi</code> also resets the wordchars to their default value.</dd> 
<dt><code>EL_GETENV</code>, <var>char * (**funcp)(const char *)</var></dt> 
<dd>Return, via the pointer to a pointer to a function, <var>funcp</var>, the function being used by <code>editline</code> to obtain the values of environment variables.</dd> </dl> </dd> 
<dt><code>el_source</code>()</dt> 
<dd>Initialize <code>editline</code> by reading the contents of <var>file</var>. <code>el_parse</code>() is called for each line in <var>file</var>. If <var>file</var> is <code>NULL</code>, try $EDITRC and if that is not set $HOME/.editrc. Refer to <a href="/docs/linux/man/5-editrc/">editrc</a>(5) for details on the format of <var>file</var>. <code>el_source</code>() returns 0 on success and -1 on error.</dd> 
<dt><code>el_resize</code>()</dt> 
<dd>Must be called if the terminal size changes. If <code>EL_SIGNAL</code> has been set with <code>el_set</code>(), then this is done automatically. Otherwise, it's the responsibility of the application to call <code>el_resize</code>() on the appropriate occasions.</dd> 
<dt><code>el_cursor</code>()</dt> 
<dd>Move the cursor to the right (if positive) or to the left (if negative) <var>count</var> characters. Returns the resulting offset of the cursor from the beginning of the line.</dd> 
<dt><code>el_line</code>()</dt> 
<dd>Return the editing information for the current line in a <var>LineInfo</var> structure, which is defined as follows: <pre>typedef struct lineinfo {
    const char *buffer;    /* address of buffer */
    const char *cursor;    /* address of cursor */
    const char *lastchar;  /* address of last character */
} LineInfo;</pre> <p><var>buffer</var> is not NUL terminated. This function may be called after <code>el_gets</code>() to obtain the <var>LineInfo</var> structure pertaining to line returned by that function, and from within user defined functions added with <code>EL_ADDFN</code>.</p> </dd> 
<dt><code>el_insertstr</code>()</dt> 
<dd>Insert <var>str</var> into the line at the cursor. Returns -1 if <var>str</var> is empty or won't fit, and 0 otherwise.</dd> 
<dt><code>el_deletestr</code>()</dt> 
<dd>Delete <var>count</var> characters before the cursor.</dd>
</dl> <h2>HISTORY LIST FUNCTIONS</h2>
<p>The history functions use a common data structure, <var>History</var>, which is created by <code>history_init</code>() and freed by <code>history_end</code>().</p>
<p>The following functions are available:</p>
<dl> 
<dt><code>history_init</code>()</dt> 
<dd>Initialize the history list, and return a data structure to be used by all other history list functions, or <code>NULL</code> on failure.</dd> 
<dt><code>history_end</code>()</dt> 
<dd>Clean up and finish with <var>h</var>, assumed to have been created with <code>history_init</code>().</dd> 
<dt><code>history</code>()</dt> 
<dd>Perform operation <var>op</var> on the history list, with optional arguments as needed by the operation. <var>ev</var> is changed accordingly to operation. The following values for <var>op</var> are supported, along with the required argument list: <dl> 
<dt><code>H_SETSIZE</code>, <var>int size</var></dt> 
<dd>Set size of history to <var>size</var> elements.</dd> 
<dt><code>H_GETSIZE</code></dt> 
<dd>Get number of events currently in history.</dd> 
<dt><code>H_END</code></dt> 
<dd>Cleans up and finishes with <var>h</var>, assumed to be created with <code>history_init</code>().</dd> 
<dt><code>H_CLEAR</code></dt> 
<dd>Clear the history.</dd> 
<dt><code>H_FUNC</code>, <var>void *ptr</var>, <var>history_gfun_t first</var>, <var>history_gfun_t next</var>, <var>history_gfun_t last</var>, <var>history_gfun_t prev</var>, <var>history_gfun_t curr</var>, <var>history_sfun_t set</var>, <var>history_vfun_t clear</var>, <var>history_efun_t enter</var>, <var>history_efun_t add</var></dt> 
<dd>Define functions to perform various history operations. <var>ptr</var> is the argument given to a function when it's invoked.</dd> 
<dt><code>H_FIRST</code></dt> 
<dd>Return the first element in the history.</dd> 
<dt><code>H_LAST</code></dt> 
<dd>Return the last element in the history.</dd> 
<dt><code>H_PREV</code></dt> 
<dd>Return the previous element in the history. It is newer than the current one.</dd> 
<dt><code>H_NEXT</code></dt> 
<dd>Return the next element in the history. It is older than the current one.</dd> 
<dt><code>H_CURR</code></dt> 
<dd>Return the current element in the history.</dd> 
<dt><code>H_SET</code>, <var>int position</var></dt> 
<dd>Set the cursor to point to the requested element.</dd> 
<dt><code>H_ADD</code>, <var>const char *str</var></dt> 
<dd>Append <var>str</var> to the current element of the history, or perform the <code>H_ENTER</code> operation with argument <var>str</var> if there is no current element.</dd> 
<dt><code>H_APPEND</code>, <var>const char *str</var></dt> 
<dd>Append <var>str</var> to the last new element of the history.</dd> 
<dt><code>H_ENTER</code>, <var>const char *str</var></dt> 
<dd>Add <var>str</var> as a new element to the history and, if necessary, removing the oldest entry to keep the list to the created size. If <code>H_SETUNIQUE</code> has been called with a non-zero argument, the element will not be entered into the history if its contents match the ones of the current history element. If the element is entered <code>history</code>() returns 1; if it is ignored as a duplicate returns 0. Finally <code>history</code>() returns -1 if an error occurred.</dd> 
<dt><code>H_PREV_STR</code>, <var>const char *str</var></dt> 
<dd>Return the closest previous event that starts with <var>str</var>.</dd> 
<dt><code>H_NEXT_STR</code>, <var>const char *str</var></dt> 
<dd>Return the closest next event that starts with <var>str</var>.</dd> 
<dt><code>H_PREV_EVENT</code>, <var>int e</var></dt> 
<dd>Return the previous event numbered <var>e</var>.</dd> 
<dt><code>H_NEXT_EVENT</code>, <var>int e</var></dt> 
<dd>Return the next event numbered <var>e</var>.</dd> 
<dt><code>H_LOAD</code>, <var>const char *file</var></dt> 
<dd>Load the history list stored in <var>file</var>.</dd> 
<dt><code>H_SAVE</code>, <var>const char *file</var></dt> 
<dd>Save the history list to <var>file</var>.</dd> 
<dt><code>H_SAVE_FP</code>, <var>FILE *fp</var></dt> 
<dd>Save the history list to the opened <var>FILE</var> pointer <var>fp</var>.</dd> 
<dt><code>H_NSAVE_FP</code>, <var>size_t n</var>, <var>FILE *fp</var></dt> 
<dd>Save the last <var>n</var> history entries to the opened <var>FILE</var> pointer <var>fp</var>.</dd> 
<dt><code>H_SETUNIQUE</code>, <var>int unique</var></dt> 
<dd>Set flag that adjacent identical event strings should not be entered into the history.</dd> 
<dt><code>H_GETUNIQUE</code></dt> 
<dd>Retrieve the current setting if adjacent identical elements should be entered into the history.</dd> 
<dt><code>H_DEL</code>, <var>int e</var></dt> 
<dd>Delete the event numbered <var>e</var>. This function is only provided for <code>readline</code> compatibility. The caller is responsible for free'ing the string in the returned <var>HistEvent</var>.</dd> </dl> <p><code>history</code>() returns &gt;= 0 if the operation <var>op</var> succeeds. Otherwise, -1 is returned and <var>ev</var> is updated to contain more details about the error.</p> </dd>
</dl> <h2>TOKENIZATION FUNCTIONS</h2>
<p>The tokenization functions use a common data structure, <var>Tokenizer</var>, which is created by <code>tok_init</code>() and freed by <code>tok_end</code>().</p>
<p>The following functions are available:</p>
<dl> 
<dt><code>tok_init</code>()</dt> 
<dd>Initialize the tokenizer, and return a data structure to be used by all other tokenizer functions. <var>IFS</var> contains the Input Field Separators, which defaults to ⟨space⟩, ⟨tab⟩, and ⟨newline⟩ if <code>NULL</code>.</dd> 
<dt><code>tok_end</code>()</dt> 
<dd>Clean up and finish with <var>t</var>, assumed to have been created with <code>tok_init</code>().</dd> 
<dt><code>tok_reset</code>()</dt> 
<dd>Reset the tokenizer state. Use after a line has been successfully tokenized by <code>tok_line</code>() or <code>tok_str</code>() and before a new line is to be tokenized.</dd> 
<dt><code>tok_line</code>()</dt> 
<dd>Tokenize <var>li</var>, If successful, modify: <var>argv</var> to contain the words, <var>argc</var> to contain the number of words, <var>cursorc</var> (if not <code>NULL</code>) to contain the index of the word containing the cursor, and <var>cursoro</var> (if not <code>NULL</code>) to contain the offset within <var>argv[cursorc]</var> of the cursor. <p>Returns 0 if successful, -1 for an internal error, 1 for an unmatched single quote, 2 for an unmatched double quote, and 3 for a backslash quoted ⟨newline⟩. A positive exit code indicates that another line should be read and tokenization attempted again.</p> </dd> 
<dt><code>tok_str</code>()</dt> 
<dd>A simpler form of <code>tok_line</code>(); <var>str</var> is a NUL terminated string to tokenize.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sh/">sh</a>(1), <a href="/docs/linux/man/3-signal/">signal</a>(3), termcap(3), <a href="/docs/linux/man/5-editrc/">editrc</a>(5edit), <a href="/docs/linux/man/5-termcap/">termcap</a>(5), <a href="/docs/linux/man/7-editline/">editline</a>(7edit)</p> <h2>HISTORY</h2>
<p>The <code>editline</code> library first appeared in 4.4BSD. <code>CC_REDISPLAY</code> appeared in NetBSD 1.3. <code>CC_REFRESH_BEEP</code>, <code>EL_EDITMODE</code> and the readline emulation appeared in NetBSD 1.4. <code>EL_RPROMPT</code> appeared in NetBSD 1.5.</p> <h2>AUTHORS</h2>
<p>The <code>editline</code> library was written by Christos Zoulas. Luke Mewburn wrote this manual and implemented <code>CC_REDISPLAY</code>, <code>CC_REFRESH_BEEP</code>, <code>EL_EDITMODE</code>, and <code>EL_RPROMPT</code>. Jaromir Dolecek implemented the readline emulation. Johny Mattsson implemented wide-character support.</p> <h2>BUGS</h2>
<p>At this time, it is the responsibility of the caller to check the result of the <code>EL_EDITMODE</code> operation of <code>el_get</code>() (after an <code>el_source</code>() or <code>el_parse</code>()) to determine if <code>editline</code> should be used for further input. I.e., <code>EL_EDITMODE</code> is purely an indication of the result of the most recent <a href="/docs/linux/man/5-editrc/">editrc</a>(5) <code>edit</code> command.</p>
