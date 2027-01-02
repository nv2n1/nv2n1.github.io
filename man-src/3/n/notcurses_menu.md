---
title: "notcurses_menu(3)"
name: "notcurses_menu"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_menu/"
description: "notcurses_menu – operations on ncmenu objects"
---

<p>notcurses_menu – operations on ncmenu objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>struct ncmenu;
struct ncplane;
struct notcurses;
struct ncmenu_section {
  const char* name;   // utf-8 c string
  struct ncmenu_item {
    const char* desc; // utf-8 menu item, NULL for horizontal separator
    ncinput shortcut; // shortcut, all should be distinct
  }* items;
  int itemcount;
};
#define NCMENU_OPTION_BOTTOM 0x0001 // bottom row (as opposed to top row)
#define NCMENU_OPTION_HIDING 0x0002 // hide the menu when not unrolled
typedef struct ncmenu_options {
  struct ncmenu_section* sections; // 'sectioncount' menu_sections
  int sectioncount;         // must be positive
  uint64_t headerchannels;  // styling for header
  uint64_t sectionchannels; // styling for sections
  uint64_t flags;           // bitfield on NCMENU_OPTION_*
} ncmenu_options;
    </pre> </dd>
</dl><pre><code>struct ncmenu* ncmenu_create(struct notcurses* nc, const menu_options* opts);
int ncmenu_unroll(struct ncmenu* n, int sectionidx);
int ncmenu_rollup(struct ncmenu* n);
int ncmenu_nextsection(struct ncmenu* n);
int ncmenu_prevsection(struct ncmenu* n);
int ncmenu_nextitem(struct ncmenu* n);
int ncmenu_previtem(struct ncmenu* n);
int ncmenu_item_set_status(struct ncmenu* n, const char* section, const char* item, bool enabled);
const char* ncmenu_selected(const struct ncmenu* n, ncinput* ni);
const char* ncmenu_mouse_selected(const struct ncmenu* n, const ncinput* click, ncinput* ni);
struct ncplane* ncmenu_plane(struct ncmenu* n);
bool ncmenu_offer_input(struct ncmenu* n, const ncinput* nc);
void ncmenu_destroy(struct ncmenu* n);</code></pre><h2>DESCRIPTION</h2>
<p>A notcurses instance supports menu bars on the top or bottom row of a plane. A menu is composed of sections, which are in turn composed of items. Either no sections are visible, and the menu is <i>rolled up</i>, or exactly one section is <i>unrolled</i>. <b>ncmenu_rollup</b> places an ncmenu in the rolled up state. <b>ncmenu_unroll</b> rolls up any unrolled section, and unrolls the specified one. <b>ncmenu_destroy</b> removes a menu bar, and frees all associated resources.</p>
<p><b>ncmenu_selected</b> return the selected item description, or NULL if no section is unrolled, or no valid item is selected. <b>ncmenu_mouse_selected</b> returns the item selected by a mouse click (described in <b>click</b>), which must be on the actively unrolled section. In either case, if there is a shortcut for the item and <b>ni</b> is not <b>NULL</b>, <b>ni</b> will be filled in with the shortcut.</p>
<p>The menu can be driven either entirely by the application, via direct calls to <b>ncmenu_previtem</b>, <b>ncmenu_prevsection</b>, and the like, or <b>ncinput</b> objects can be handed to <b>ncmenu_offer_input</b>. In the latter case, the menu will largely manage itself. The application must handle item selection (usually via the Enter key and/or mouse click) itself, since the menu cannot arbitrarily call into the application. <b>ncmenu_offer_input</b> will handle clicks to unroll menu sections, clicks to dismiss the menu, Escape to dismiss the menu, left and right to change menu sections, and up and down to change menu items (these latter are only consumed if there is an actively unrolled section).</p>
<p>Items can be disabled with <b>ncmenu_item_set_status</b>. Pass <b>false</b> to disable the item, or <b>true</b> to enable it. All items are enabled by default. A disabled item will not be returned with <b>ncmenu_mouse_selected</b>, nor reached with <b>ncmenu_nextsection</b> nor <b>ncmenu_prevsection</b>.</p> <h2>RETURN VALUES</h2>
<p><b>ncmenu_create</b> returns <b>NULL</b> on error, or a pointer to a valid new ncmenu. Other functions return non-zero on error, or zero on success. Almost all errors are due to invalid parameters.</p>
<p><b>ncmenu_offer_input</b> returns <b>true</b> if the menu &quot;consumed&quot; the input, i.e. found it relevant and took an action. Otherwise, <b>false</b> is returned, and the <b>ncinput</b> should be considered irrelevant to the menu.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_input(3)</b>, <b>notcurses_plane(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
