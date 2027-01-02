---
title: "termkey_waitkey(3)"
name: "termkey_waitkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_waitkey/"
description: "termkey_waitkey – wait for and retrieve the next key event"
---

<p>termkey_waitkey – wait for and retrieve the next key event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
TermKeyResult termkey_waitkey(TermKey *tk, TermKeyKey *key);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_waitkey</b>() attempts to retrieve a single keypress event from the <b>termkey</b>(7) instance buffer, and put it in the structure referred to by <i>key</i>. If successful it will return <b>TERMKEY_RES_KEY</b> to indicate that the structure now contains a new keypress event. If nothing is in the buffer it will block until one is available. If no events are ready and the input stream is now closed, will return <b>TERMKEY_RES_EOF</b>. If no filehandle is associated with this instance, <b>TERMKEY_RES_ERROR</b> is returned with <i>errno</i> set to <b>EBADF</b>.</p>
<p>Before returning, this function canonicalises the <i>key</i> structure according to the rules given for <b>termkey_canonicalise</b>(3).</p>
<p>Some keypresses generate multiple bytes from the terminal. Because there may be network or other delays between the terminal and an application using <b>termkey</b>, <b>termkey_waitkey</b>() will attempt to wait for the remaining bytes to arrive if it detects the start of a multibyte sequence. If no more bytes arrive within a certain time, then the bytes will be reported as they stand, even if this results in interpreting a partially-complete Escape sequence as a literal Escape key followed by some normal letters or other symbols. The amount of time to wait can be set by <b>termkey_set_waittime</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>termkey_waitkey</b>() returns one of the following constants:</p>
<dl> 
<dt><b>TERMKEY_RES_KEY</b></dt> 
<dd>A key event as been provided.</dd> 
<dt><b>TERMKEY_RES_EOF</b></dt> 
<dd>No key events are ready and the terminal has been closed, so no more will arrive.</dd> 
<dt><b>TERMKEY_RES_ERROR</b></dt> 
<dd>An IO error occurred. <i>errno</i> will be preserved. If the error is <b>EINTR</b> then this will only be returned if <b>TERMKEY_FLAG_EINTR</b> flag is not set; if it is then the IO operation will be retried instead. If this is called with terminal IO stopped, due to <b>termkey_stop</b>(3) then <i>errno</i> will be set to <b>EINVAL</b>.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following example program prints details of every keypress until the user presses <i>Ctrl-C</i>.</p>

<pre>// we want optarg
#define _XOPEN_SOURCE 600
#include &lt;stdio.h&gt;
#include &lt;unistd.h&gt;
#include &lt;errno.h&gt;
#include &quot;termkey.h&quot;
int main(int argc, char *argv[])
{
  TERMKEY_CHECK_VERSION;
  int mouse = 0;
  int mouse_proto = 0;
  TermKeyFormat format = TERMKEY_FORMAT_VIM;
  char buffer[50];
  TermKey *tk;
  int opt;
  while((opt = getopt(argc, argv, &quot;m::p:&quot;)) != -1) {
    switch(opt) {
    case 'm':
      if(optarg)
        mouse = atoi(optarg);
      else
        mouse = 1000;
      break;
    case 'p':
      mouse_proto = atoi(optarg);
      break;
    default:
      fprintf(stderr, &quot;Usage: %s [-m]\n&quot;, argv[0]);
      return 1;
    }
  }
  tk = termkey_new(0, TERMKEY_FLAG_SPACESYMBOL|TERMKEY_FLAG_CTRLC);
  if(!tk) {
    fprintf(stderr, &quot;Cannot allocate termkey instance\n&quot;);
    exit(1);
  }
  if(termkey_get_flags(tk) &amp; TERMKEY_FLAG_UTF8)
    printf(&quot;Termkey in UTF-8 mode\n&quot;);
  else if(termkey_get_flags(tk) &amp; TERMKEY_FLAG_RAW)
    printf(&quot;Termkey in RAW mode\n&quot;);
  TermKeyResult ret;
  TermKeyKey key;
  if(mouse) {
    printf(&quot;\033[?%dhMouse mode active\n&quot;, mouse);
    if(mouse_proto)
      printf(&quot;\033[?%dh&quot;, mouse_proto);
  }
  while((ret = termkey_waitkey(tk, &amp;key)) != TERMKEY_RES_EOF) {
    if(ret == TERMKEY_RES_KEY) {
      termkey_strfkey(tk, buffer, sizeof buffer, &amp;key, format);
      if(key.type == TERMKEY_TYPE_MOUSE) {
        int line, col;
        termkey_interpret_mouse(tk, &amp;key, NULL, NULL, &amp;line, &amp;col);
        printf(&quot;%s at line=%d, col=%d\n&quot;, buffer, line, col);
      }
      else if(key.type == TERMKEY_TYPE_POSITION) {
        int line, col;
        termkey_interpret_position(tk, &amp;key, &amp;line, &amp;col);
        printf(&quot;Cursor position report at line=%d, col=%d\n&quot;, line, col);
      }
      else if(key.type == TERMKEY_TYPE_MODEREPORT) {
        int initial, mode, value;
        termkey_interpret_modereport(tk, &amp;key, &amp;initial, &amp;mode, &amp;value);
        printf(&quot;Mode report %s mode %d = %d\n&quot;, initial ? &quot;DEC&quot; : &quot;ANSI&quot;, mode, value);
      }
      else if(key.type == TERMKEY_TYPE_UNKNOWN_CSI) {
        long args[16];
        size_t nargs = 16;
        unsigned long command;
        termkey_interpret_csi(tk, &amp;key, args, &amp;nargs, &amp;command);
        printf(&quot;Unrecognised CSI %c %ld;%ld %c%c\n&quot;, (char)(command &gt;&gt; 8), args[0], args[1], (char)(command &gt;&gt; 16), (char)command);
      }
      else {
        printf(&quot;Key %s\n&quot;, buffer);
      }
      if(key.type == TERMKEY_TYPE_UNICODE &amp;&amp;
         key.modifiers &amp; TERMKEY_KEYMOD_CTRL &amp;&amp;
         (key.code.codepoint == 'C' || key.code.codepoint == 'c'))
        break;
      if(key.type == TERMKEY_TYPE_UNICODE &amp;&amp;
         key.modifiers == 0 &amp;&amp;
         key.code.codepoint == '?') {
        // printf(&quot;\033[?6n&quot;); // DECDSR 6 == request cursor position
        printf(&quot;\033[?1$p&quot;); // DECRQM == request mode, DEC origin mode
        fflush(stdout);
      }
    }
    else if(ret == TERMKEY_RES_ERROR) {
      if(errno != EINTR) {
        perror(&quot;termkey_waitkey&quot;);
        break;
      }
      printf(&quot;Interrupted by signal\n&quot;);
    }
  }
  if(mouse)
    printf(&quot;\033[?%dlMouse mode deactivated\n&quot;, mouse);
  termkey_destroy(tk);
}
</pre> <h2>COMPATIBILITY</h2>
<p>This function is not available on Windows.</p> <h2>SEE ALSO</h2>
<p><b>termkey_getkey</b>(3), <b>termkey_set_waittime</b>(3), <b>termkey</b>(7)</p>
