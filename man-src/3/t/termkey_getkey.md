---
title: "termkey_getkey(3)"
name: "termkey_getkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_getkey/"
description: "termkey_getkey, termkey_getkey_force – retrieve the next key event"
---

<p>termkey_getkey, termkey_getkey_force – retrieve the next key event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
TermKeyResult termkey_getkey(TermKey *tk, TermKeyKey *key);
TermKeyResult termkey_getkey_force(TermKey *tk, TermKeyKey *key);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_getkey</b>() attempts to retrieve a single keypress event from the <b>termkey</b>(7) instance buffer, and put it in the structure referred to by <i>key</i>. It returns one of the following values: <br/>
</p>
<dl> 
<dt><b>TERMKEY_RES_KEY</b></dt> 
<dd>a complete keypress was removed from the buffer, and has been placed in the <i>key</i> structure.</dd> 
<dt><b>TERMKEY_RES_AGAIN</b></dt> 
<dd>a partial keypress event was found in the buffer, but it does not yet contain all the bytes required. An indication of what <b>termkey_getkey_force</b>() would return has been placed in the <i>key</i> structure.</dd> 
<dt><b>TERMKEY_RES_NONE</b></dt> 
<dd>no bytes are waiting in the buffer.</dd> 
<dt><b>TERMKEY_RES_EOF</b></dt> 
<dd>no bytes are ready and the input stream is now closed.</dd> 
<dt><b>TERMKEY_RES_ERROR</b></dt> 
<dd>called with terminal IO stopped, due to <b>termkey_stop</b>(3). In this case <i>errno</i> will be set to <b>EINVAL</b>.</dd>
</dl>
<p><b>termkey_getkey_force</b>() is similar to <b>termkey_getkey</b>() but will not return <b>TERMKEY_RES_AGAIN</b> if a partial match is found. Instead, it will force an interpretation of the bytes, even if this means interpreting the start of an Escape-prefixed multi-byte sequence as a literal <i>Escape</i> key followed by normal letters.</p>
<p>Neither of these functions will block or perform any IO operations on the underlying filehandle. To use the instance in an asynchronous program, see <b>termkey_advisereadable</b>(3). For a blocking call suitable for use in a synchronous program, use <b>termkey_waitkey</b>(3) instead of <b>termkey_getkey</b>(). For providing input without a readable filehandle, use <b>termkey_push_bytes</b>(3).</p>
<p>Before returning, this function canonicalises the <i>key</i> structure according to the rules given for <b>termkey_canonicalise</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>termkey_getkey</b>() returns an enumeration of one of <b>TERMKEY_RES_KEY</b>, <b>TEMRKEY_RES_AGAIN</b>, <b>TERMKEY_RES_NONE</b>, <b>TERMKEY_RES_EOF</b> or <b>TERMKEY_RES_ERROR</b>. <b>termkey_getkey_force</b>() returns one of the above, except for <b>TERMKEY_RES_AGAIN</b>.</p> <h2>EXAMPLE</h2>
<p>The following example program prints details of every keypress until the user presses <i>Ctrl-C</i>. It demonstrates how to use the <b>termkey</b> instance in a typical <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2)-driven asynchronous program, which may include mixed IO with other file handles.</p>

<pre>// &lt;poll.h&gt; might need this for sigset_t
#define _XOPEN_SOURCE 600
#include &lt;poll.h&gt;
#include &lt;stdio.h&gt;
#include &quot;termkey.h&quot;
static void on_key(TermKey *tk, TermKeyKey *key)
{
  char buffer[50];
  termkey_strfkey(tk, buffer, sizeof buffer, key, TERMKEY_FORMAT_VIM);
  printf(&quot;%s\n&quot;, buffer);
}
int main(int argc, char *argv[])
{
  TERMKEY_CHECK_VERSION;
  TermKey *tk = termkey_new(0, 0);
  if(!tk) {
    fprintf(stderr, &quot;Cannot allocate termkey instance\n&quot;);
    exit(1);
  }
  struct pollfd fd;
  fd.fd = 0; /* the file descriptor we passed to termkey_new() */
  fd.events = POLLIN;
  TermKeyResult ret;
  TermKeyKey key;
  int running = 1;
  int nextwait = -1;
  while(running) {
    if(poll(&amp;fd, 1, nextwait) == 0) {
      // Timed out
      if(termkey_getkey_force(tk, &amp;key) == TERMKEY_RES_KEY)
        on_key(tk, &amp;key);
    }
    if(fd.revents &amp; (POLLIN|POLLHUP|POLLERR))
      termkey_advisereadable(tk);
    while((ret = termkey_getkey(tk, &amp;key)) == TERMKEY_RES_KEY) {
      on_key(tk, &amp;key);
      if(key.type == TERMKEY_TYPE_UNICODE &amp;&amp;
         key.modifiers &amp; TERMKEY_KEYMOD_CTRL &amp;&amp;
         (key.code.codepoint == 'C' || key.code.codepoint == 'c'))
        running = 0;
    }
    if(ret == TERMKEY_RES_AGAIN)
      nextwait = termkey_get_waittime(tk);
    else
      nextwait = -1;
  }
  termkey_destroy(tk);
}
</pre> <h2>SEE ALSO</h2>
<p><b>termkey_advisereadable</b>(3), <b>termkey_waitkey</b>(3), <b>termkey_get_waittime</b>(3), <b>termkey</b>(7)</p>
