---
title: "screenheight(3)"
name: "screenheight"
section: "3"
letter: "s"
url: "/docs/linux/man/3-screenheight/"
description: "conio – libcaca DOS conio.h compatibility layer"
---

<p>conio – libcaca DOS conio.h compatibility layer</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>__extern char * caca_conio_cgets (char *str)
DOS conio.h cgets() equivalent. __extern void caca_conio_clreol (void)
DOS conio.h clreol() equivalent. __extern void caca_conio_clrscr (void)
DOS conio.h clrscr() equivalent. __extern int caca_conio_cprintf (const char *format,...)
DOS conio.h cprintf() equivalent. __extern int caca_conio_cputs (const char *str)
DOS conio.h cputs() equivalent. __extern int caca_conio_cscanf (char *format,...)
DOS stdio.h cscanf() equivalent. __extern void caca_conio_delay (unsigned int)
DOS dos.h delay() equivalent. __extern void caca_conio_delline (void)
DOS conio.h delline() equivalent. __extern int caca_conio_getch (void)
DOS conio.h getch() equivalent. __extern int caca_conio_getche (void)
DOS conio.h getche() equivalent. __extern char * caca_conio_getpass (const char *prompt)
DOS conio.h getpass() equivalent. __extern int caca_conio_gettext (int left, int top, int right, int bottom, void *destin)
DOS conio.h gettext() equivalent. __extern void caca_conio_gettextinfo (struct caca_conio_text_info *r)
DOS conio.h gettextinfo() equivalent. __extern void caca_conio_gotoxy (int x, int y)
DOS conio.h gotoxy() equivalent. __extern void caca_conio_highvideo (void)
DOS conio.h highvideo() equivalent. __extern void caca_conio_insline (void)
DOS conio.h insline() equivalent. __extern int caca_conio_kbhit (void)
DOS conio.h kbhit() equivalent. __extern void caca_conio_lowvideo (void)
DOS conio.h lowvideo() equivalent. __extern int caca_conio_movetext (int left, int top, int right, int bottom, int destleft, int desttop)
DOS conio.h movetext() equivalent. __extern void caca_conio_normvideo (void)
DOS conio.h normvideo() equivalent. __extern void caca_conio_nosound (void)
DOS dos.h nosound() equivalent. __extern int caca_conio_printf (const char *format,...)
DOS stdio.h printf() equivalent. __extern int caca_conio_putch (int ch)
DOS conio.h putch() equivalent. __extern int caca_conio_puttext (int left, int top, int right, int bottom, void *destin)
DOS conio.h puttext() equivalent. __extern void caca_conio__setcursortype (int cur_t)
DOS conio.h _setcursortype() equivalent. __extern void caca_conio_sleep (unsigned int)
DOS dos.h sleep() equivalent. __extern void caca_conio_sound (unsigned int)
DOS dos.h sound() equivalent. __extern void caca_conio_textattr (int newattr)
DOS conio.h textattr() equivalent. __extern void caca_conio_textbackground (int newcolor)
DOS conio.h textbackground() equivalent. __extern void caca_conio_textcolor (int newcolor)
DOS conio.h textcolor() equivalent. __extern void caca_conio_textmode (int newmode)
DOS conio.h textmode() equivalent. __extern int caca_conio_ungetch (int ch)
DOS conio.h ungetch() equivalent. __extern int caca_conio_wherex (void)
DOS conio.h wherex() equivalent. __extern int caca_conio_wherey (void)
DOS conio.h wherey() equivalent. __extern void caca_conio_window (int left, int top, int right, int bottom)
DOS conio.h window() equivalent.</code></pre><h3>Variables</h3><p>enum caca_event_type caca_event::type int caca_event::x int caca_event::y int caca_event::button struct { int x int y int button } caca_event::mouse int caca_event::w int caca_event::h struct { int w int h } caca_event::resize int caca_event::ch uint32_t caca_event::utf32 char caca_event::utf8 [8] struct { int ch uint32_t utf32 char utf8 [8] } caca_event::key union { struct { int x int y int button } mouse struct { int w int h } resize struct { int ch uint32_t utf32 char utf8 [8] } key } caca_event::data char const * caca_option::name int caca_option::has_arg int * caca_option::flag int caca_option::val unsigned char caca_conio_text_info::winleft unsigned char caca_conio_text_info::wintop unsigned char caca_conio_text_info::winright unsigned char caca_conio_text_info::winbottom unsigned char caca_conio_text_info::attribute unsigned char caca_conio_text_info::normattr unsigned char caca_conio_text_info::currmode unsigned char caca_conio_text_info::screenheight unsigned char caca_conio_text_info::screenwidth unsigned char caca_conio_text_info::curx unsigned char caca_conio_text_info::cury</p><h2>Detailed Description</h2>
<p>These functions implement DOS-like functions for high-level text operations.</p> <h2>Variable Documentation</h2> <h3>enum <b>caca_event_type</b> caca_event::type</h3>
<p>The event type.</p> <h3>union { ... } caca_event::data</h3>
<p>The event information data</p> <h3>unsigned char caca_conio_text_info::winleft</h3>
<p>left window coordinate</p> <h3>unsigned char caca_conio_text_info::wintop</h3>
<p>top window coordinate</p> <h3>unsigned char caca_conio_text_info::winright</h3>
<p>right window coordinate</p> <h3>unsigned char caca_conio_text_info::winbottom</h3>
<p>bottom window coordinate</p> <h3>unsigned char caca_conio_text_info::attribute</h3>
<p>text attribute</p> <h3>unsigned char caca_conio_text_info::normattr</h3>
<p>normal attribute</p> <h3>unsigned char caca_conio_text_info::currmode</h3>
<p>current video mode: BW40, BW80, C40, C80, or C4350</p> <h3>unsigned char caca_conio_text_info::screenheight</h3>
<p>text screen's height</p> <h3>unsigned char caca_conio_text_info::screenwidth</h3>
<p>text screen's width</p> <h3>unsigned char caca_conio_text_info::curx</h3>
<p>x-coordinate in current window</p> <h3>unsigned char caca_conio_text_info::cury</h3>
<p>y-coordinate in current window</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
