---
title: "tickit_term_build(3)"
name: "tickit_term_build"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_build/"
description: "tickit_term_build – create a new terminal instance with arguments"
---

<p>tickit_term_build – create a new terminal instance with arguments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef void TickitTermOutputFunc(TickitTerm *tt, const char *bytes,
    size_t len, void *user);
struct TickitTermBuilder {
  const char *termtype;
  enum ... open;
  int input_fd, output_fd;
  TickitTermOutputFunc *output_func;
  void *output_func_user;
  size_t output_buffersize;
  ...
};
TickitTerm *tickit_term_build(const struct TickitTermBuilder *builder);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_build</b>() creates a new <b>TickitTerm</b> instance initialised from the various parameters given in the <i>builder</i> struct. Note that the above definition for the struct is incomplete; the actual struct definition contains more fields than shown as some are for internal purposes. User code should only attempt to interact with those fields documented here.</p>
<p>If the <i>termtype</i> field is set, it should give the terminal type. If left blank, the value of the <b>TERM</b> environment variable is used. If that too is blank, a default of xterm<b> will be assumed.</b></p>
<p>The <i>open</i> field controls the selection of input and output file descriptors for the terminal to use. It should take one of the following enumeration values:</p>
<dl> 
<dt><b>TICKIT_NO_OPEN</b></dt> 
<dd>No file descriptors will be used. The terminal will operate entirely by abstract byte-buffered IO.</dd> 
<dt><b>TICKIT_OPEN_FDS</b></dt> 
<dd>The terminal will use the file descriptors given by the <i>input_fd</i> and <i>output_fd</i> fields. Either may be set to -1 to ignore it.</dd> 
<dt><b>TICKIT_OPEN_STDIO</b></dt> 
<dd>The terminal will use the standard input and output streams.</dd> 
<dt><b>TICKIT_OPEN_STDTTY</b></dt> 
<dd>The terminal will use the first file descriptor of standard input, output or error for which <b><a href="/docs/linux/man/3-isatty/">isatty</a></b>(3) returns true.</dd>
</dl>
<p>The <i>output_func</i> and <i>output_func_user</i> fields provide an output function which will be used for writing output data. If provided, this overrides the output file descriptor.</p>
<p>The <i>output_buffersize</i> field sets the initial size of the output buffer. It defaults to zero, meaning no buffer will be allocated.</p>
<p>The input file descriptor will be used by <b>tickit_term_input_readable</b>(3) to read more data from the terminal. The value -1 may be set to indicate an absence of a file descriptor, in which case input data may still be given by calling <b>tickit_term_input_push_bytes</b>(3).</p>
<p>If set to a non-NULL value, output function is used to output bytes of data to the terminal even if a file descriptor is also set. When invoked, it is passed the terminal instance, a byte buffer and size, and the user data pointer that it was configured with. This pointer may be NULL if not required.</p>
<p>The output file descriptor will be used by <b>tickit_term_refresh_size</b>(3) to query the size of the terminal, by issuing the <b>TIOCGWINSZ</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2). It will also be used to write output to the terminal if no function has been set. The value -1 may be set to indicate no file descriptor, in which case the size must be set by <b>tickit_term_set_size</b>(3) and an output function must be set for output to occur.</p>
<p>The reference count of a newly-constructed terminal instance will be one. This can be incremented or decremented using <b>tickit_term_ref</b>(3) and <b>tickit_term_unref</b>(3). When its reference count reaches zero it is destroyed.</p>
<p>After construction it is recommended to call <b>tickit_term_await_started</b>(3) to wait for the terminal to be set up.</p> <h2>RETURN VALUE</h2>
<p>If successful, <b>tickit_term_build</b>() returns a pointer to the new instance. On failure, <b>NULL</b> is returned with <i>errno</i> set to indicate the failure.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_open_stdio</b>(3), <b>tickit_term_set_output_fd</b>(3), <b>tickit_term_set_output_func</b>(3), <b>tickit_term_set_input_fd</b>(3), <b>tickit_term_print</b>(3), <b>tickit_term_bind_event</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
