---
title: "notcurses_multiselector(3)"
name: "notcurses_multiselector"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_multiselector/"
description: "notcurses_multiselector – high level widget for selecting from a set"
---

<p>notcurses_multiselector – high level widget for selecting from a set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>struct ncplane;
struct notcurses;
struct ncmultiselector;
struct ncmselector_item {
  const char* option;
  const char* desc;
};
typedef struct ncmultiselector_options {
  const char* title; // title may be NULL, inhibiting riser
  const char* secondary; // secondary may be NULL
  const char* footer; // footer may be NULL
  struct ncmselector_item* items; // initial items, statuses
  // default item (selected at start)
  unsigned defidx;
  // maximum number of options to display at once
  unsigned maxdisplay;
  // exhaustive styling options
  uint64_t opchannels;   // option channels
  uint64_t descchannels; // description channels
  uint64_t titlechannels;// title channels
  uint64_t footchannels; // secondary and footer channels
  uint64_t boxchannels;  // border channels
  uint64_t flags;        // bitfield over NCMULTISELECTOR_OPTION_*
} ncmultiselector_options;
    </pre> </dd>
</dl><pre><code>struct ncmultiselector* ncmultiselector_create(struct ncplane* n, const ncmultiselector_options* opts);
int ncmultiselector_selected(bool* selected, unsigned n);
struct ncplane* ncmultiselector_plane(struct ncmultiselector* n);
bool ncmultiselector_offer_input(struct ncmultiselector* n, const ncinput* nc);
void ncmultiselector_destroy(struct ncmultiselector* n);</code></pre><h2>DESCRIPTION</h2>
<p>A multiselector widget presents a list of items (possibly more than can be displayed at once). It facilitates a choice of zero, one, or multiple items from the list. Items can be selected and deselected before a final choice is made.</p> <h2>NOTES</h2>
<p>The <b>ncplane</b> <b>n</b> provided to <b>ncmultiselector_create</b> must not be <b>NULL</b>. It will be freely resized by the new <b>ncmultiselector</b>.</p>
<p><b>ncmultiselector_selected</b> returns the index of the option currently highlighted. It stores to the <b>n</b>-ary bitmap pointed to by <b>selected</b> based on the currently-selected options.</p>
<p><b>ncmultiselector_plane</b> will return the <b>ncplane</b> on which the widget is drawn.</p>
<p>Input should be run through <b>ncmultiselector_offer_input</b> to take advantage of common controls. It will handle the up and down arrows, along with PageUp and PageDown. If the mouse is enabled, the mouse scrollwheel and mouse clicks on the scroll arrows will be handled.</p>
<p><b>ncmultiselector_destroy</b> destroys the backing <b>ncplane</b>, as does <b>ncmultiselector_create</b> in the event of any error.</p>
<p>As no flags exist, the <b>flags</b> option ought always be 0.</p> <h2>RETURN VALUES</h2>
<p><b>ncmultiselector_create</b> returns <b>NULL</b> on an error, in which case the passed <b>ncplane</b> is destroyed.</p>
<p><b>ncmultiselector_selected</b> returns -1 if there are no items, or if <b>n</b> is not equal to the number of items. It otherwise returns the index of the currently highlighted option, and writes a bitmap to <b>selected</b> based off the selected items.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_input(3)</b>, <b>notcurses_plane(3)</b> <b>notcurses_selector(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
