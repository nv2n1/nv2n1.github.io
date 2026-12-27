---
title: "extended_color_content_sp(3)"
name: "extended_color_content_sp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extended_color_content_sp/"
description: "curs_sp_funcs – curses screen-pointer extension"
---

<p><b>curs_sp_funcs</b> - <i>curses</i> screen-pointer extension</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int alloc_pair_sp(SCREEN * sp, int fg, int bg);
int assume_default_colors_sp(SCREEN * sp, int fg, int bg);
int baudrate_sp(SCREEN * sp);
int beep_sp(SCREEN * sp);
bool can_change_color_sp(SCREEN * sp);
int cbreak_sp(SCREEN * sp);
int color_content_sp(SCREEN * sp, short color, short * r, short * g, short * b);
int curs_set_sp(SCREEN * sp, int visibility);
int def_prog_mode_sp(SCREEN * sp);
int def_shell_mode_sp(SCREEN * sp);
int define_key_sp(SCREEN * sp, const char * definition, int keycode);
int delay_output_sp(SCREEN * sp, int ms);
int doupdate_sp(SCREEN * sp);
int echo_sp(SCREEN * sp);
int endwin_sp(SCREEN * sp);
char erasechar_sp(SCREEN * sp);
int erasewchar_sp(SCREEN * sp, wchar_t *wc);
int extended_color_content_sp(SCREEN * sp, int color, int * r, int * g, int * b);
int extended_pair_content_sp(SCREEN * sp, int pair, int * fg, int * bg);
int extended_slk_color_sp(SCREEN * sp, int pair);
void filter_sp(SCREEN * sp);
int find_pair_sp(SCREEN * sp, int fg, int bg);
int flash_sp(SCREEN * sp);
int flushinp_sp(SCREEN * sp);
int free_pair_sp(SCREEN * sp, int pair);
int get_escdelay_sp(SCREEN * sp);
int getmouse_sp(SCREEN * sp, MEVENT * event);
WINDOW * getwin_sp(SCREEN * sp, FILE * filep);
int halfdelay_sp(SCREEN * sp, int tenths);
bool has_colors_sp(SCREEN * sp);
bool has_ic_sp(SCREEN * sp);
bool has_il_sp(SCREEN * sp);
int has_key_sp(SCREEN * sp, int c);
bool has_mouse_sp(SCREEN * sp);
int init_color_sp(SCREEN * sp, short color, short r, short g, short b);
int init_extended_color_sp(SCREEN * sp, int color, int r, int g, int b);
int init_extended_pair_sp(SCREEN * sp, int pair, int fg, int bg);
int init_pair_sp(SCREEN * sp, short pair, short fg, short bg);
int intrflush_sp(SCREEN * sp, WINDOW * win, bool bf);
int is_cbreak_sp(SCREEN * sp);
int is_echo_sp(SCREEN * sp);
int is_nl_sp(SCREEN * sp);
int is_raw_sp(SCREEN * sp);
bool is_term_resized_sp(SCREEN * sp, int lines, int columns);
bool isendwin_sp(SCREEN * sp);
int key_defined_sp(SCREEN * sp, const char *definition);
char * keybound_sp(SCREEN * sp, int keycode, int count);
NCURSES_CONST char * keyname_sp(SCREEN * sp, int c);
int keyok_sp(SCREEN * sp, int keycode, bool enable);
char killchar_sp(SCREEN * sp);
int killwchar_sp(SCREEN * sp, wchar_t *wc);
char * longname_sp(SCREEN * sp);
int mcprint_sp(SCREEN * sp, char *data, int len);
int mouseinterval_sp(SCREEN * sp, int erval);
mmask_t mousemask_sp(SCREEN * sp, mmask_t newmask, mmask_t *oldmask);
int mvcur_sp(SCREEN * sp, int oldrow, int oldcol, int newrow, int newcol);
int napms_sp(SCREEN * sp, int ms);
WINDOW * newpad_sp(SCREEN * sp, int nrows, int ncols);
SCREEN * new_prescr(void);
SCREEN * newterm_sp(SCREEN * sp, const char *type, FILE *outf, FILE *inf);
WINDOW * newwin_sp(SCREEN * sp, int nlines, int ncols, int begin_y, int begin_x);
int nl_sp(SCREEN * sp);
int nocbreak_sp(SCREEN * sp);
int noecho_sp(SCREEN * sp);
void nofilter_sp(SCREEN * sp);
int nonl_sp(SCREEN * sp);
void noqiflush_sp(SCREEN * sp);
int noraw_sp(SCREEN * sp);
int pair_content_sp(SCREEN * sp, short pair, short * fg, short * bg);
void qiflush_sp(SCREEN * sp);
int raw_sp(SCREEN * sp);
void reset_color_pairs_sp(SCREEN * sp);
int reset_prog_mode_sp(SCREEN * sp);
int reset_shell_mode_sp(SCREEN * sp);
int resetty_sp(SCREEN * sp);
int resize_term_sp(SCREEN * sp, int lines, int columns);
int resizeterm_sp(SCREEN * sp, int lines, int columns);
int ripoffline_sp(SCREEN * sp, int line, int (*init)(WINDOW * win, int fmt));
int savetty_sp(SCREEN * sp);
int scr_init_sp(SCREEN * sp, const char *filename);
int scr_restore_sp(SCREEN * sp, const char *filename);
int scr_set_sp(SCREEN * sp, const char *filename);
int set_escdelay_sp(SCREEN * sp, int ms);
int set_tabsize_sp(SCREEN * sp, int cols);
int slk_attrset_sp(SCREEN * sp, const chtype a);
int slk_attr_set_sp(SCREEN * sp, const attr_t attrs, short pair, void *opts);
int slk_attroff_sp(SCREEN * sp, const chtype a);
int slk_attron_sp(SCREEN * sp, const chtype a);
attr_t slk_attr_sp(SCREEN * sp);
int slk_clear_sp(SCREEN * sp);
int slk_color_sp(SCREEN * sp, short pair);
int slk_init_sp(SCREEN * sp, int fmt);
char * slk_label_sp(SCREEN * sp, int labnum);
int slk_noutrefresh_sp(SCREEN * sp);
int slk_refresh_sp(SCREEN * sp);
int slk_restore_sp(SCREEN * sp);
int slk_set_sp(SCREEN * sp, int labnum, const char * label, int fmt);
int slk_touch_sp(SCREEN * sp);
int start_color_sp(SCREEN * sp);
attr_t term_attrs_sp(SCREEN * sp);
chtype termattrs_sp(SCREEN * sp);
char * termname_sp(SCREEN * sp);
int typeahead_sp(SCREEN * sp, int fd);
int unget_wch_sp(SCREEN * sp, const wchar_t wc);
int ungetch_sp(SCREEN * sp, int c);
int ungetmouse_sp(SCREEN * sp, MEVENT * event);
int use_default_colors_sp(SCREEN * sp);
void use_env_sp(SCREEN * sp, bool bf);
int use_legacy_coding_sp(SCREEN * sp, int level);
void use_tioctl_sp(SCREEN *sp, bool bf);
int vid_attr_sp(SCREEN * sp, attr_t attrs, short pair, void * opts);
int vid_puts_sp(SCREEN * sp, attr_t attrs, short pair, void * opts, NCURSES_SP_OUTC putc);
int vidattr_sp(SCREEN * sp, chtype attrs);
int vidputs_sp(SCREEN * sp, chtype attrs, NCURSES_SP_OUTC putc);
wchar_t * wunctrl_sp(SCREEN * sp, cchar_t *wch);
#include &lt;form.h&gt;
FORM * new_form_sp(SCREEN * sp, FIELD **fields);
#include &lt;menu.h&gt;
MENU * new_menu_sp(SCREEN * sp, ITEM **items);
#include &lt;panel.h&gt;
PANEL * ceiling_panel(SCREEN * sp);
PANEL * ground_panel(SCREEN * sp);
void update_panels_sp(SCREEN * sp);
#include &lt;term.h&gt;
int del_curterm_sp(SCREEN * sp, TERMINAL *oterm);
int putp_sp(SCREEN * sp, const char *str);
int restartterm_sp(SCREEN * sp, NCURSES_CONST char *term, int filedes, int *errret);
TERMINAL * set_curterm_sp(SCREEN * sp, TERMINAL *nterm);
int tgetent_sp(SCREEN * sp, char *bp, const char *name);
int tgetflag_sp(SCREEN * sp, const char *capname);
int tgetnum_sp(SCREEN * sp, const char *capname);
char * tgetstr_sp(SCREEN * sp, const char *capname, char **area);
char * tgoto_sp(SCREEN * sp, const char *capname, int col, int row);
int tigetflag_sp(SCREEN * sp, const char *capname);
int tigetnum_sp(SCREEN * sp, const char *capname);
char * tigetstr_sp(SCREEN * sp, const char *capname);
/* tparm_sp may use 9 long parameters rather than being variadic */
char * tparm_sp(SCREEN * sp, const char *str, ...);
int tputs_sp(SCREEN * sp, const char *str, int affcnt, NCURSES_SP_OUTC putc);
#include &lt;unctrl.h&gt;
NCURSES_CONST char * unctrl_sp(SCREEN * sp, chtype ch);</code></pre><h2>DESCRIPTION</h2>
<p>This implementation can be configured to provide a set of functions which improve the ability to manage multiple screens. This feature can be added to any of the configurations supported by <i>ncurses</i>; it adds new symbols without changing the meaning of any of the existing ones.</p> <h3>Improved Functions</h3>
<p>Most of the functions are new versions of existing functions. A parameter is added at the front of the parameter list. It is a <i>SCREEN</i> pointer.</p>
<p>The existing functions all use the current screen, which is a static variable. The extended functions use the specified screen, thereby reducing the number of variables which must be modified to update multiple screens.</p> <h3>New Functions</h3>
<p>Here are the new functions:</p>
<dl> 
<dt>ceiling_panel</dt> 
<dd>this returns a pointer to the topmost panel in the given screen.</dd> 
<dt>ground_panel</dt> 
<dd>this returns a pointer to the lowest panel in the given screen.</dd> 
<dt>new_prescr</dt> 
<dd>when creating a new screen, the library uses static variables which have been preset, e.g., by <b>use_env</b>(3NCURSES), <b>filter</b>(3NCURSES), etc. With the screen-pointer extension, there are situations where it must create a current screen before the unextended library does. The <b>new_prescr</b> function is used internally to handle these cases. It is also provided to allow applications to customize library initialization.</dd>
</dl> <h2>NOTES</h2>
<p>This extension introduces some new names:</p>
<dl> 
<dt>NCURSES_SP_FUNCS</dt> 
<dd>This is set to the library patch-level number. In the unextended library, this is zero (0), to make it useful for checking if the extension is provided.</dd> 
<dt>NCURSES_SP_NAME</dt> 
<dd>The new functions are named using the macro <i>NCURSES_SP_NAME</i>, which hides the actual implementation. Currently this adds a “_sp” suffix to the name of the unextended function. This manual page indexes the extensions showing the full name. However the proper usage of these functions uses the macro, to provide for the possibility of changing the naming convention for specific library configurations.</dd> 
<dt>NCURSES_SP_OUTC</dt> 
<dd>This is a new function-pointer type to use in the screen-pointer functions where an <i>NCURSES_OUTC</i> is used in the unextended library.</dd> 
<dt>NCURSES_OUTC</dt> 
<dd>This is a function-pointer type used for the cases where a function passes characters to the output stream, e.g., <b>vidputs</b>(3NCURSES).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines are specific to <i>ncurses</i>. They were not supported on Version 7, BSD or System V implementations. It is recommended that any code depending on <i>ncurses</i> extensions be conditioned using <i>NCURSES_SP_FUNCS</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>opaque</b>(3NCURSES), <b>threads</b>(3NCURSES)</p>
