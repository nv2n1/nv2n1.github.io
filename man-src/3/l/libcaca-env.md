---
title: "libcaca-env(3)"
name: "libcaca-env"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcaca-env/"
description: "libcaca-env – Libcaca environment variables"
---

<p>libcaca-env – Libcaca environment variables</p>
<p>Some environment variables can be used to change the behaviour of <i>libcaca</i> without having to modify the program which uses it. These variables are:</p>

<dl> 
<dt>•</dt> 
<dd><b>CACA_DRIVER:</b> set the backend video driver. In order of preference:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>conio uses the DOS conio.h interface.</dd> 
<dt> •</dt> 
<dd>ncurses uses the ncurses library.</dd> 
<dt> •</dt> 
<dd>slang uses the S-Lang library.</dd> 
<dt> •</dt> 
<dd>x11 uses the native X11 driver.</dd> 
<dt> •</dt> 
<dd>gl uses freeglut and opengl libraries.</dd> 
<dt> •</dt> 
<dd>raw outputs to the standard output instead of rendering the canvas. This is can be used together with cacaserver.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>CACA_GEOMETRY:</b> set the video display size. The format of this variable must be XxY, with X and Y being integer values. This option currently works with the raw, X11 and GL drivers.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>CACA_FONT:</b> set the rendered font. The format of this variable is implementation dependent, but since it currently only works with the X11 driver, an X11 font name such as fixed or 5x7 is expected.</dd>
</dl>
