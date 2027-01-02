---
title: "xpaoom(7)"
name: "xpaoom"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xpaoom/"
description: "Xpaoom – What happens when XPA runs out of memory?"
---

<p><b>Xpaoom - What happens when XPA runs out of memory?</b></p> <h2>SYNOPSIS</h2>
<p>When XPA can't allocate memory, it exits. You can arrange to have it call longjmp() instead.</p><h2>DESCRIPTION</h2>
<p>When an XPA server or client cannot allocate memory, it will attempt to output an error message and then exit. If this is not satisfactory (e.g., perhaps your program is interactive and can recover from OOM errors), you can tell XPA to call <i>longjmp()</i> to go to a recovery branch. To pass the requisite jmp_buf variable to XPA, make the following call:</p>

<pre>  XPASaveJmp(void *env);
</pre>
<p>The value of env is the address of a jmp_buf variable that was previously passed to <i>setjmp()</i>. For example:</p>

<pre>  jmp_buf env;
  ...
  if( setjmp(jmp_buf) != 0 ){
    /* out of memory -- take corrective action, if possible */
  } else {
    /* save env for XPA */
    XPASaveJmp((void *)&amp;jmp_buf);
  }
  // enter main loop ...
</pre> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
